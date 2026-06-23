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

User = get_user_model()


@api_view(["POST"])
@permission_classes([AllowAny])
def RegisterUser(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        print("validated serializer data: ", serializer.validated_data)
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
            data={"message": "User Successfully Registered"},
            status=status.HTTP_201_CREATED,
        )
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["POST"])
@permission_classes([AllowAny])
def AuthenticateUser(request):
    serializer = LoungeGetTokenObtainPairSerializer(data=request.data)
    if serializer.is_valid():
        response = Response()
        profile_data = get_object_or_404(Profile, user__email=request.data["email"])
        serialized_profile = ProfileSerializer(profile_data)
        response.data = {"message": "Login Successful", "data": serialized_profile.data}
        response.status_code = status.HTTP_200_OK
        response.set_cookie(
            "access_token",
            serializer.validated_data["access"],
            secure=not settings.DEBUG,
            httponly=True,
            samesite="Lax" if settings.DEBUG else "None",
            expires=settings.SIMPLE_JWT["ACCESS_TOKEN_LIFETIME"],
        )
        response.set_cookie(
            "refresh_token",
            serializer.validated_data["refresh"],
            secure=not settings.DEBUG,
            httponly=True,
            samesite="Lax" if settings.DEBUG else "None",
            expires=settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"],
        )
        return response
    else:
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def GetProfileData(request):
    print("Profile data API")
    pass


@api_view(["POST"])
def AuthenticateAdmin(request):
    print("Profile data API")
    pass


@api_view(["POST"])
def LogOut(request):
    response = Response()
    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")
    response.delete_cookie("user_profile")
    response.data = {"message": "logged Out Successfully"}
    response.status_code = status.HTTP_303_SEE_OTHER
    return response
