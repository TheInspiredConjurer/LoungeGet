from rest_framework import serializers
from django.contrib.auth import get_user_model, authenticate
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth.hashers import check_password
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken
from .models import Profile
from django.contrib.auth.models import Group
from django.contrib.auth.password_validation import validate_password
from rest_framework.validators import UniqueValidator

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "user_id",
            "email",
            "is_email_verified",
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


class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = [
            "id",
            "name",
        ]


class AdminSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    user = UserSerializer(read_only=True)
    role = GroupSerializer(read_only=True, many=True, source="user.groups")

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
            "role",
        ]


class ProfileSerializer(serializers.ModelSerializer):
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


class ProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = [
            "first_name",
            "middle_name",
            "last_name",
            "about",
            "user_profile_picture",
        ]


class UserCreationSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(
        source="user.email",
        validators=[
            UniqueValidator(
                queryset=User.objects.all(),
                message="An account with this email already exists.",
            )
        ],
    )
    password = serializers.CharField(source='user.password', write_only=True)
    class Meta:
        model = Profile
        fields = [
            "first_name",
            "middle_name",
            "last_name",
            "email",
            "password",
        ]

    def validate_password(self, value):
        print("Inside password validator")
        print("password value to validate: ", value)
        print(validate_password(value))
        if validate_password(value) is None:
            return value
        else:
            raise serializers.ValidationError("Invalid Password Format")
