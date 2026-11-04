from rest_framework.serializers import (
    ModelSerializer,
    ValidationError,
    SerializerMethodField,
)
from rest_framework import serializers
from django.contrib.auth import get_user_model, authenticate
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth.hashers import check_password
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken
from .models import Profile
from django.contrib.auth.models import Group

User = get_user_model()


class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = [
            "user_id",
            "email",
            "is_email_verified",
        ]


class PasswordResetRequestSerializer(ModelSerializer):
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
            raise ValidationError({"message": "Invalid email or password."})

        return super().validate(attrs)

class GroupSerializer(ModelSerializer):
    class Meta:
        model = Group
        fields = [
            "id",
            "name",
        ]


class AdminSerializer(ModelSerializer):
    password = serializers.CharField(write_only=True)
    user = UserSerializer(read_only=True)
    role = GroupSerializer(read_only=True, many=True, source='user.groups')
    class Meta:
        model = Profile
        fields = [
            "profile_id",
            "password",
            "first_name",
            "middle_name",
            "last_name",
            "about",
            "profile_picture",
            "user",
            "role"
        ]


class ProfileSerializer(ModelSerializer):
    role = GroupSerializer(read_only=True, many=True, source="user.groups")
    user = UserSerializer(read_only=True)
    class Meta:
        model = Profile
        fields = [
            "profile_id",
            "profile_picture",
            "first_name",
            "middle_name",
            "last_name",
            "about",
            "about",
            "role",
            "user",
        ]


class ProfileUpdateSerializer(ModelSerializer):
    class Meta:
        model = Profile
        fields = [
            "first_name",
            "middle_name",
            "last_name",
            "about",
            "user_profile_picture",
        ]
