from rest_framework.serializers import ModelSerializer, ValidationError
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth.hashers import check_password
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken
from .models import Profile, Role
User = get_user_model()


class RegisterSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ("email", "password")


class LoungeGetTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["email"] = user.email
        token["username"] = f"{user.profile.first_name} {user.profile.middle_name} {user.profile.last_name}"
        if user.profile.user_profile_picture:
            token["profile_picture"] = user_profile_picture
        return token


class RoleSerializer(ModelSerializer):
    class Meta:
        model = Role
        fields = "__all__"



class UserInfoSerializer(ModelSerializer):
    role = RoleSerializer()
    class Meta:
        model = Profile
        fields = '__all__'


