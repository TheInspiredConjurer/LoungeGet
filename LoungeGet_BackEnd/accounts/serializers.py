from rest_framework.serializers import ModelSerializer, ValidationError
from django.contrib.auth import get_user_model, authenticate
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth.hashers import check_password
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken
from .models import Profile, Role

User = get_user_model()


class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        exclude = ["password"]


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


class RoleSerializer(ModelSerializer):
    class Meta:
        model = Role
        fields = "__all__"


class ProfileSerializer(ModelSerializer):
    role = RoleSerializer()
    user = UserSerializer()

    class Meta:
        model = Profile
        fields = "__all__"
