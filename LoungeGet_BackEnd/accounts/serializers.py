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
        fields="__all__"
        read_only_fields = ["id", "created_at", "updated_at"]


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
    write_only_fields = ["password", "role_id","code"]

    class Meta:
        model = Profile
        fields = "__all__"

    # def update(self, instance, validated_data):
    #     print("self: ", self.__dict__)
    #     print("Inside update method of Profile Serializer")
    #     print("instance: ", instance)
    #     print("validated_data: ", validated_data)
    #     return instance
