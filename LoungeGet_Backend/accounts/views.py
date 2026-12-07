# Create your views here.
import datetime
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.password_validation import validate_password
from rest_framework.permissions import AllowAny
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import check_password
from rest_framework.response import Response
from rest_framework.serializers import ValidationError
from rest_framework import status
from .serializers import (
    UserSerializer,
    LoungeGetTokenObtainPairSerializer,
    ProfileSerializer,
    AdminSerializer,
    ProfileUpdateSerializer,
    PasswordResetRequestSerializer,
    UserCreationSerializer,
)
from .models import PasswordResetToken, Profile
from django.conf import settings
from django.utils.decorators import method_decorator
from django.shortcuts import get_object_or_404
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from django.core.cache import cache
from django.core.mail import send_mail
from django.db import transaction
from functools import partial
import hashlib
import secrets
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.throttling import ScopedRateThrottle
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import AuthenticationFailed
from django.contrib.auth.models import Group
from django.utils import timezone
from utils.auditlogger import createLog

User = get_user_model()


@api_view(["POST"])
@permission_classes([AllowAny])
def RegisterUser(request):
    serializer = UserSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    try:
        with transaction.atomic():
            u = User.objects.create_user(
                email=serializer.validated_data["user"]["email"],
                password=serializer.validated_data["user"]["password"],
            )
            p = Profile.objects.create(
                user=u,
                first_name="John",
                last_name="Doe",
                profile_picture=None,
                about=None,
            )
    except ValidationError as e:
        return Response({"password": e.messages}, status=status.HTTP_400_BAD_REQUEST)

    return Response(
        data={"message": "User Registered Successfully!"},
        status=status.HTTP_201_CREATED,
    )


@api_view(["POST"])
@permission_classes([AllowAny])
def RequestPasswordReset(request):
    serializer = PasswordResetRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    user = User.objects.filter(
        email__iexact=serializer.validated_data["email"],
        is_active=True,
    ).first()

    if user:
        raw_token = secrets.token_urlsafe(32)
        now = timezone.now()
        expires_at = now + settings.PASSWORD_RESET_TOKEN_LIFETIME

        old_tokens = PasswordResetToken.objects.filter(
            user=user,
            used_at__isnull=True,
            revoked_at__isnull=True,
        )

        for old_token in old_tokens:
            old_token.revoked_at = now
            old_token.save(update_fields=["revoked_at"])
            createLog(
                {
                    "entity_type": "TOKEN",
                    "entity_id": str(old_token.pk),
                    "actor": "USER",
                    "action_type": "REVOKED",
                    "actor_email": user.email,
                    "changes": {
                        "revoked_at": {
                            "old": None,
                            "new": now.isoformat(),
                        }
                    },
                }
            )

        newToken = PasswordResetToken.objects.create(
            user=user,
            token_hash=hashlib.sha256(raw_token.encode("utf-8")).hexdigest(),
            expires_at=expires_at,
            request_ip_address=request.META.get("REMOTE_ADDR"),
            user_agent=request.META.get("HTTP_USER_AGENT"),
        )

        createLog(
            {
                "entity_type": "TOKEN",
                "entity_id": str(newToken.pk),
                "actor": "USER",
                "action_type": "CREATED",
                "actor_email": user.email,
                "changes": {"token": {"old": None, "new": str(newToken.pk)}},
            }
        )

        reset_url = (
            f"{settings.FRONTEND_URL.rstrip('/')}/password-reset" f"?token={raw_token}"
        )
        send_mail(
            subject="Reset your LoungeGet password",
            message=(
                "We received a request to reset your LoungeGet password.\n\n"
                f"Reset your password using this link:\n{reset_url}\n\n"
                "This link expires in one hour. If you did not request this, "
                "you can safely ignore this email."
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )

    return Response(
        {
            "message": (
                "If an account exists for that email, a password reset link "
                "has been sent."
            )
        },
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
@permission_classes([AllowAny])
def AuthenticateUser(request):
    serializer = LoungeGetTokenObtainPairSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    profile_data = get_object_or_404(
        Profile.objects.select_related("user").prefetch_related("user__groups"),
        user__email=request.data["email"],
    )

    new_login_time = timezone.now()
    old_login_time = profile_data.user.last_login
    profile_data.user.last_login = new_login_time
    profile_data.user.save(update_fields=["last_login"])

    createLog(
        {
            "entity_type": "USER",
            "entity_id": str(profile_data.user.pk),
            "actor": "USER",
            "action_type": "LOGGED IN",
            "actor_email": profile_data.user.email,
            "changes": {
                "login": {
                    "old": old_login_time.isoformat() if old_login_time else None,
                    "new": new_login_time.isoformat(),
                },
                "token_type": "access"
            },
        }
    )

    profilesrlzr = ProfileSerializer(profile_data)
    response = Response()
    response.data = {
        "message": "Login Successful",
        "info": profilesrlzr.data,
        "access": serializer.validated_data["access"],
    }

    response.set_cookie(
        "refresh_token",
        serializer.validated_data["refresh"],
        secure=not settings.DEBUG,
        httponly=True,
        samesite="Lax" if settings.DEBUG else "None",
        max_age=int(settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds()),
    )
    response.status_code = status.HTTP_200_OK
    return response


@api_view(["PATCH"])
def EditProfileData(request, uuid):
    print("requst.data from view: ", request.data)
    editProfileUser = get_object_or_404(Profile, profile_id=uuid, user=request.user)
    update_serializer = ProfileUpdateSerializer(
        instance=editProfileUser,
        data=request.data,
        partial=True,
        context={"request": request},
    )
    update_serializer.is_valid(raise_exception=True)
    update_serializer.save()

    updated_profile = ProfileSerializer(
        editProfileUser,
        context={"request": request},
    )

    profile_cache_key = f"profile-{uuid}"
    cache.set(
        profile_cache_key,
        updated_profile.data,
        settings.CACHE_TTL,
    )
    return Response(
        data={
            "message": "Profile Updated Successfully!",
            "data": updated_profile.data,
        },
        status=status.HTTP_200_OK,
    )


@api_view(["GET"])
def GetProfileData(request):
    print("Profile Refresh View executed!")
    profile_cache_key = f"profile-{request.user.profile.profile_id}"
    cached_data = cache.get(profile_cache_key)
    if cached_data is not None:
        
        return Response(
            data={
                "message": "Profile data fetched successfully",
                "info": cached_data,
            },
            status=status.HTTP_200_OK,
        )
    else:
        user_profile = Profile.objects.filter(user=request.user).first()
        profiledataserializer = ProfileSerializer(user_profile)
        cache.set(
            profile_cache_key, profiledataserializer.data, settings.PROFILE_CACHE_TTL
        )
        return Response(
            data={
                "message": "Profile data fetched successfully",
                "data": profiledataserializer.data,
            },
            status=status.HTTP_200_OK,
        )


@api_view(["POST"])
@permission_classes([AllowAny])
def AuthenticateAdmin(request):
    profile_data = get_object_or_404(
        Profile.objects.select_related("user").prefetch_related("user__groups"),
        user__email=request.data["adminEmail"],
    )
    new_login_time = timezone.now()
    old_login_time = profile_data.user.last_login   
    profile_data.user.last_login = new_login_time
    profile_data.user.save(update_fields=["last_login"])

    if not profile_data.user.is_active:
        raise AuthenticationFailed("User is not active", code=403)

    if not profile_data.user.is_staff:
        raise AuthenticationFailed("Sorry! You are not admin!", code=403)

    passwordCheck = check_password(
        request.data["adminPassword"], profile_data.user.password
    )

    if not passwordCheck:
        raise AuthenticationFailed("Invalid Password! Please try again")

    refresh_token = RefreshToken.for_user(profile_data.user)
    access_token = refresh_token.access_token
    
    createLog(
        {
            "entity_type": "USER",
            "entity_id": str(profile_data.user.pk),
            "actor": "USER",
            "action_type": "LOGGED IN",
            "actor_email": profile_data.user.email,
            "changes": {
                "login": {
                    "old": old_login_time.isoformat() if old_login_time else None,
                    "new": new_login_time.isoformat(),
                }
            },
        }
    )

    serialized_profile = AdminSerializer(profile_data)

    response = Response()
    response.data = {
        "message": "Login Successful",
        "info": serialized_profile.data,
        "access": str(access_token),
    }

    response.set_cookie(
        "refresh_token",
        refresh_token,
        secure=not settings.DEBUG,
        httponly=True,
        samesite="Lax" if settings.DEBUG else "None",
        max_age=int(settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds()),
    )
    response.status_code = status.HTTP_200_OK
    return response


@api_view(["POST"])
@permission_classes([AllowAny])
def TokenRefresh(request):
    refresh_token = request.COOKIES.get("refresh_token")

    if not refresh_token:
        return Response(
            {"message": "No refresh token provided"},
            status=status.HTTP_401_UNAUTHORIZED,
        )
    else:

        serializer = TokenRefreshSerializer(data={"refresh": refresh_token})

        try:
            serializer.is_valid(raise_exception=True)
        except TokenError:
            return Response(
                {"message": "Invalid or expired refresh token"},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        validated_data = serializer.validated_data
        new_access_token = validated_data["access"]
        createLog(
            {
                "entity_type": "TOKEN",
                "entity_id": "(new access token ID)",
                "actor": "SYSTEM",
                "action_type": "CREATED",
                "actor_email": None,
                "changes": {
                    "token": {
                        "old": "old_token",
                        "new": "new_token",
                    },
                    "token_type": "access",
                },
            }
        )
        response = Response(
            {"access": new_access_token},
            status=status.HTTP_200_OK,
        )

    if "refresh" in validated_data:
        response.set_cookie(
            "refresh_token",
            validated_data["refresh"],
            secure=not settings.DEBUG,
            httponly=True,
            samesite="Lax" if settings.DEBUG else "None",
            max_age=int(settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds()),
        )

    createLog(
        {
            "entity_type": "TOKEN",
            "entity_id": "(new access token ID)",
            "actor": "SYSTEM",
            "action_type": "CREATED",
            "actor_email": None,
            "changes": {
                "token": {
                    "old": "NA",
                    "new": "(new access token ID)",
                },
                "token_type": "access",
            },
        }
    )
    createLog(
        {
            "entity_type": "TOKEN",
            "entity_id": "(new refresh token ID)",
            "actor": "SYSTEM",
            "action_type": "CREATED",
            "actor_email": None,
            "changes": {
                "token": {
                    "old": "NA",
                    "new": "(new refresh token ID)",
                },
                "token_type": "refresh",
            },
        }
    )
    return response


@api_view(["POST"])
def LogOut(request):
    try:
        profile_id = request.user.profile.profile_id

        refresh_token = request.COOKIES.get("refresh_token")

        if refresh_token:
            try:
                token = RefreshToken(refresh_token)
                token.blacklist()
            except TokenError:
                pass  # Token is already invalid or expired

        profile_cache_key = f"profile-{profile_id}"
        cache.delete(profile_cache_key)

        createLog(
            {
                "entity_type": "USER",
                "entity_id": str(request.user.pk),
                "actor": "USER",
                "action_type": "LOGGED OUT",
                "actor_email": str(request.user.email),
                "changes": None,
            }
        )

        createLog(
            {
                "entity_type": "TOKEN",
                "entity_id": "(current user's access token ID)",
                "actor": "SYSTEM",
                "action_type": "DELETED",
                "actor_email": None,
                "changes": {
                    "token": {
                        "old": "(new refresh token ID)",
                        "old": "NA",
                    },
                    "token_type": "refresh",
                },
            }
        )

        # Clear authentication-related cookies
        response = Response(status=status.HTTP_204_NO_CONTENT)
        response.delete_cookie("refresh_token")
        response.delete_cookie("user_profile")

        return response

    except Exception:
        return Response(
            {"detail": "Unable to process logout."}, status=status.HTTP_401_UNAUTHORIZED
        )


@api_view(["POST"])
@permission_classes([AllowAny])
def RequestPasswordReset(request):
    serializer = PasswordResetRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    user = User.objects.filter(
        email__iexact=serializer.validated_data["email"],
        is_active=True,
    ).first()

    if user:
        raw_token = secrets.token_urlsafe(32)
        now = timezone.now()
        expires_at = now + settings.PASSWORD_RESET_TOKEN_LIFETIME

        PasswordResetToken.objects.filter(
            user=user,
            used_at__isnull=True,
            revoked_at__isnull=True,
        ).update(revoked_at=now)

        PasswordResetToken.objects.create(
            user=user,
            token_hash=hashlib.sha256(raw_t("utf-8")).hexdigest(),
            expires_at=expires_at,
            request_ip_address=request.META.get("REMOTE_ADDR"),
            user_agent=request.META.get("HTTP_USER_AGENT"),
        )

        reset_url = (
            f"{settings.FRONTEND_URL.rstrip('/')}/password-reset" f"?token={raw_token}"
        )
        send_mail(
            subject="Reset your LoungeGet password",
            message=(
                "We received a request to reset your LoungeGet password.\n\n"
                f"Reset your password using this link:\n{reset_url}\n\n"
                "This link expires in one hour. If you did not request this, "
                "you can safely ignore this email."
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )

    return Response(
        data={
            "message": "If an account exists for that email, a password reset link has been sent."
        },
        status=status.HTTP_200_OK,
    )


# TODO: Delete Profile
# def DeleteProfile(request, profile_id):
# Set the User model to null, because we want user id to be set to Null when making auditLogs
