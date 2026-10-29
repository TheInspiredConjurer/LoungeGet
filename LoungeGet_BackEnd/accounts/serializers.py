from rest_framework import serializers
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model, authenticate
from django.contrib.auth.models import Group
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth.hashers import check_password
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken
from .models import Profile
import re
from utils.passwordvalidators import UniquePatternValidator
from rest_framework.exceptions import AuthenticationFailed

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "email",
            "is_email_verified",
        ]
        read_only_fields = ["user_id"]


class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = [
            "id",
            "name",
        ]


class PasswordResetRequestSerializer(serializers.ModelSerializer):
    email = serializers.EmailField()

    class Meta:
        model = User
        fields = ["email"]


class LoungeGetTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        return token

    def validate(self, attrs):
        authenticate_kwargs = {
            self.username_field: attrs[self.username_field],
            "password": attrs["password"],
        }

        user = authenticate(**authenticate_kwargs)

        if user is None:
            raise serializers.ValidationError({"message": "Invalid email or password."})

        return super().validate(attrs)


class RegisterReadSerializer(serializers.ModelSerializer):
    fullName = serializers.CharField(max_length=200)
    confirmPassword = serializers.CharField(max_length=200)
    termsOfService = serializers.BooleanField()

    class Meta:
        model = User
        fields = ["fullName", "email", "password", "confirmPassword", "termsOfService"]
        extra_kwargs = {"password": {"write_only": True}}

    def validate(self, data):
        if not re.fullmatch(r"[A-Za-z]+(?:[ '-_][A-Za-z]+)*", data["fullName"].strip()):
            raise serializers.ValidationError(
                {
                    "fullName": "Name can contain only letters, spaces, hyphens, and underscores."
                }
            )

        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9!@$_]{7,31}", data["password"].strip()):
            raise serializers.ValidationError(
                {
                    "password": "Password must be between 8-32 characters, must have only letters, numbers and allowed special characters(!, @, $, underscore), and must not begin with a number"
                }
            )

        if data["password"] != data["confirmPassword"]:
            raise serializers.ValidationError(
                {"confirmPassword": "Passwords did not match"}
            )

        if not data["termsOfService"]:
            raise serializers.ValidationError(
                {"termsOfService": "Please accept the terms of service"}
            )
        return data


class LoginReadSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ["email", "password"]
        extra_kwargs = {"email": {"validators": None}}

    def validate(self, data):
        user = get_object_or_404(User, email=data["email"])
        if not check_password(data["password"], user.password):
            raise AuthenticationFailed(detail="Invalid Password")
        return data


class AdminReadSerializer(serializers.ModelSerializer):
    adminEmail = serializers.EmailField(source="user.email", write_only=True)
    adminPassword = serializers.CharField(source="user.password", write_only=True)

    class Meta:
        model = Profile
        fields = [
            "adminEmail",
            "adminPassword",
        ]

    def validate_adminPassword(self, value):

        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9!@$_]{7,31}", value.strip()):
            raise serializers.ValidationError(
                "Password must be between 8-32 characters, must have only letters, numbers and allowed special characters(!, @, $, underscore), and must not begin with a number"
            )
        return value


class ProfileReadSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    role = GroupSerializer(source="user.groups", many=True, read_only=True)

    class Meta:
        model = Profile
        fields = [
            "profile_id",
            "profile_picture",
            "first_name",
            "middle_name",
            "last_name",
            "about",
            "user",
            "role",
        ]


class ProfileUpdateSerializer(serializers.ModelSerializer):
    remove_profile_picture = serializers.BooleanField(
        required=False,
        write_only=True,
    )

    class Meta:
        model = Profile
        fields = [
            "first_name",
            "middle_name",
            "last_name",
            "about",
            "profile_picture",
            "remove_profile_picture",
        ]

    def validate(self, attrs):
        remove_picture = attrs.get("remove_profile_picture", False)

        if remove_picture and attrs.get("profile_picture"):
            raise serializers.ValidationError(
                {
                    "profile_picture": (
                        "Upload a new picture or delete the existing "
                        "picture, but do not do both in one request."
                    )
                }
            )

        return attrs
