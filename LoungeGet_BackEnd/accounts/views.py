# Create your views here.
import datetime
from django.contrib.auth import authenticate
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.contrib.auth.hashers import check_password
from django.contrib.auth.password_validation import validate_password
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.utils.decorators import method_decorator
from django.shortcuts import get_object_or_404
from django.core.cache import cache
from django.core.mail import send_mail
from django.utils import timezone
from django.http import Http404
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.serializers import ValidationError
from rest_framework import status
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.throttling import ScopedRateThrottle
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import AuthenticationFailed
from rest_framework.exceptions import PermissionDenied
from .serializers import (
    LoungeGetTokenObtainPairSerializer,
    RegisterReadSerializer,
    ProfileReadSerializer,
    LoginReadSerializer,
    AdminReadSerializer,
    ProfileUpdateSerializer,
    PasswordResetRequestSerializer,
)
from .models import PasswordResetToken, Profile
import hashlib
import secrets

User = get_user_model()


@api_view(["POST"])
@permission_classes([AllowAny])
def RegisterUser(request):
    serializer = RegisterReadSerializer(
        data=request.data, context={"somasdad": "13234234234"}
    )
    serializer.is_valid(raise_exception=True)
    u = User.objects.create_user(
        email=serializer.validated_data["email"],
        password=serializer.validated_data["password"],
    )
    p = Profile.objects.create(
        user=u,
        first_name="John",
        last_name="Doe",
        profile_picture=None,
        about=None,
    )
    u.groups.add(Group.objects.filter(name="USER").first())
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

        PasswordResetToken.objects.filter(
            user=user,
            used_at__isnull=True,
            revoked_at__isnull=True,
        ).update(revoked_at=now)

        PasswordResetToken.objects.create(
            user=user,
            token_hash=hashlib.sha256(raw_token.encode("utf-8")).hexdigest(),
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
    loginDetailsSerializer = LoginReadSerializer(data=request.data)

    loginDetailsSerializer.is_valid(raise_exception=True)
    tokenSerializer = LoungeGetTokenObtainPairSerializer(
        data=loginDetailsSerializer.validated_data
    )
    tokenSerializer.is_valid(raise_exception=True)

    profile_data = get_object_or_404(
        Profile, user__email=loginDetailsSerializer.validated_data["email"]
    )
    profile = ProfileReadSerializer(profile_data)
    profile_cache_key = f"profile-{profile_data.pk}"
    cache.set(profile_cache_key, profile.data, settings.CACHE_TTL)
    response = Response()
    response.data = {
        "message": "Login Successful",
        "data": profile.data,
        "access": tokenSerializer.validated_data["access"],
    }

    response.set_cookie(
        "refresh_token",
        tokenSerializer.validated_data["refresh"],
        secure=not settings.DEBUG,
        httponly=True,
        samesite="Lax" if settings.DEBUG else "None",
        max_age=int(settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds()),
    )
    response.status_code = status.HTTP_200_OK
    return response


@api_view(["PATCH"])
def EditProfileData(request, uuid):

    if str(uuid) != str(request.user.profile.profile_id):
        raise PermissionDenied(
            detail="Sorry! you are not authorized to perform this action"
        )

    editProfileUser = get_object_or_404(
        Profile,
        profile_id=uuid,
        user=request.user,
    )

    update_serializer = ProfileUpdateSerializer(
        instance=editProfileUser,
        data=request.data,
        partial=True,
        context={"request": request},
    )

    update_serializer.is_valid(raise_exception=True)

    # Remember the existing picture before making changes.
    old_picture_name = (
        editProfileUser.profile_picture.name
        if editProfileUser.profile_picture
        else None
    )

    # Determine the user's picture-related intentions.
    validated_data = update_serializer.validated_data

    remove_picture = validated_data.pop("remove_profile_picture", False)

    new_picture_uploaded = "profile_picture" in validated_data

    # Explicit deletion: clear the model field.
    if remove_picture:
        editProfileUser.profile_picture = None

    # Save all profile changes.
    update_serializer.save()

    # Delete the old stored file only after the database save succeeds.
    if old_picture_name:
        should_delete_old_picture = remove_picture or (
            new_picture_uploaded
            and editProfileUser.profile_picture.name != old_picture_name
        )

        if should_delete_old_picture:
            editProfileUser.profile_picture.storage.delete(old_picture_name)

    # Serialize the updated profile.
    updated_profile = ProfileReadSerializer(
        editProfileUser,
        context={"request": request},
    )

    # Update the profile cache.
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


@api_view(["DELETE"])
def DeleteProfile(request, uuid):
    if uuid == request.user.profile.profile_id:
        print("both ids are equal")
        editProfileUser = get_object_or_404(Profile, profile_id=uuid, user=request.user)
        update_serializer = ProfileUpdateSerializer(
            instance=editProfileUser,
            data=request.data,
            partial=True,
            context={"request": request},
        )
        update_serializer.is_valid(raise_exception=True)
        update_serializer.save()
        updated_profile = ProfileReadSerializer(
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
    else:
        raise ValidationError(
            detail="Sorry! you are not authorized to perform this action", code=401
        )


@api_view(["GET"])
def GetProfileData(request):
    print("Profile Refresh View executed!")
    profile_cache_key = f"profile-{request.user.profile.pk}"
    cached_data = cache.get(profile_cache_key)
    if cached_data is not None:
        return Response(
            data={
                "message": "Profile data fetched successfully",
                "data": cached_data,
            },
            status=status.HTTP_200_OK,
        )
    else:
        user_profile = Profile.objects.filter(user=request.user).first()
        profiledataserializer = ProfileReadSerializer(user_profile)
        cache.set(profile_cache_key, profiledataserializer.data, settings.CACHE_TTL)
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
    serializer = AdminReadSerializer(data=request.data)
    response = Response()

    if serializer.is_valid():
        try:
            profile_data = get_object_or_404(
                Profile, user__email=serializer.validated_data["user"]["email"]
            )
            serialized_profile = ProfileReadSerializer(profile_data)
        except Http404:
            raise AuthenticationFailed(
                "No Profile exists for those credentials", code=404
            )

        passwordCheck = check_password(
            request.data["adminPassword"], profile_data.user.password
        )
        if not passwordCheck:
            raise AuthenticationFailed("Invalid Password", code=401)
        if not profile_data.user.is_active:
            raise AuthenticationFailed("User is not active", code=403)

        if not profile_data.user.is_staff:
            raise AuthenticationFailed("Sorry! You are not admin!", code=403)

        refresh_token = RefreshToken.for_user(profile_data.user)
        access_token = refresh_token.access_token
        response.data = {
            "message": "Login Successful",
            "data": serialized_profile.data,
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
    else:
        response.data = {
            "message": "Login Failed",
            "error": serializer.errors,
        }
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
        except (TokenError, InvalidToken):
            return Response(
                {"message": "Invalid or expired refresh token"},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        validated_data = serializer.validated_data
        new_access_token = validated_data["access"]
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

    return response


@api_view(["POST"])
@permission_classes([AllowAny])
@csrf_exempt
def LogOut(request):
    # print(request.data)
    # print(cache.get(f"profile-{request.data['profile_id']}"))
    cache.delete(f"profile-{request.data['profile_id']}")
    # print(cache.get(f"profile-{request.data['profile_id']}"))
    refresh_token = request.COOKIES.get("refresh_token")

    if refresh_token:
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
        except TokenError:
            pass  # already invalid/expired — nothing to blacklist

    response = Response(status=status.HTTP_204_NO_CONTENT)
    response.delete_cookie("refresh_token")
    response.delete_cookie("user_profile")
    return response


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
