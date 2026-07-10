# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from rest_framework.permissions import AllowAny
from django.contrib.auth import get_user_model
from rest_framework.response import Response
from rest_framework.serializers import ValidationError
from rest_framework import status
from .serializers import (
    UserSerializer,
    LoungeGetTokenObtainPairSerializer,
    ProfileSerializer,
)
from .models import Profile, Role
from django.conf import settings
import datetime
from django.shortcuts import get_object_or_404
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.serializers import TokenRefreshSerializer

User = get_user_model()


@api_view(["POST"])
@permission_classes([AllowAny])
def RegisterUser(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        try:
            validate_password(serializer.validated_data["password"])
        except ValidationError as e:
            return Response(
                {"password": e.messages}, status=status.HTTP_400_BAD_REQUEST
            )
        u = User.objects.create_user(
            email=serializer.validated_data["email"],
            password=serializer.validated_data["password"],
        )
        p = Profile.objects.create(
            user=u,
            first_name="John",
            last_name="Doe",
            user_profile_picture=None,
            about=None,
            role=Role.objects.filter(role_id=2).first(),
        )
        return Response(
            data={"message": "User Registered Successfully!"},
            status=status.HTTP_201_CREATED,
        )
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["POST"])
@permission_classes([AllowAny])
def AuthenticateUser(request):
    serializer = LoungeGetTokenObtainPairSerializer(data=request.data)
    if serializer.is_valid():
        profile_data = get_object_or_404(Profile, user__email=request.data["email"])
        profileserializer = ProfileSerializer(profile_data)
        response = Response()
        response.data = {
            "message": "Login Successful",
            "data": profileserializer.data,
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
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PATCH"])
def EditProfileData(request, uuid):
    editProfileUser = get_object_or_404(Profile, user_profile_id=uuid)
    serializer = ProfileSerializer(
        instance=editProfileUser, data=request.data, partial=True
    )
    if serializer.is_valid():
        serializer.save()
        return Response(
            data={
                "message": "Profile Updated Successfully!",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )
    else:
        return Response(
            data={
                "message": f"Error!: {serializer.errors}",
                "data": serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )


@api_view(["GET"])
def GetProfileData(request):
    print("Profile data API")
    pass


@api_view(["POST"])
def AuthenticateAdmin(request):
    print("Profile data API")
    pass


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

        response = Response({"access": new_access_token}, status=status.HTTP_200_OK)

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

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError



@api_view(["POST"])
@permission_classes([AllowAny])
def LogOut(request):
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
