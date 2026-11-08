from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    PermissionsMixin,
    BaseUserManager,
)
import uuid

# Create your models here.


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email is required")

        email = self.normalize_email(email)

        user = self.model(email=email, **extra_fields)
        user.set_password(password)

        user.save(using=self._db)

        return user


class User(AbstractBaseUser, PermissionsMixin):
    user_id = models.UUIDField(
        primary_key=True, default=uuid.uuid7, editable=False, verbose_name="User ID"
    )
    email = models.EmailField(unique=True, verbose_name="Email ID")
    is_email_verified = models.BooleanField(
        default=False, verbose_name="Verified Email?"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Last Updated")
    is_active = models.BooleanField(default=True, verbose_name="Active?")
    is_staff = models.BooleanField(default=False, verbose_name="Staff?")

    objects = UserManager()

    class Meta:
        db_table = "users"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"User with Email: {self.email}"

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

def profile_picture_path(instance, filename):
    # file will be uploaded to MEDIA_ROOT / user_<id>/profile_picture/<filename>
    return f"{instance.user.user_id}/profile_picture/{filename}"


class Profile(models.Model):
    profile_id = models.UUIDField(
        primary_key=True, default=uuid.uuid7, editable=False, verbose_name="Profile ID"
    )
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="profile", verbose_name="User ID"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Updated")
    first_name = models.CharField(
        max_length=255, verbose_name="First Name", null=False, blank=False
    )
    middle_name = models.CharField(
        max_length=255, verbose_name="Middle Name", null=True, blank=True, default=None
    )
    last_name = models.CharField(
        max_length=255, verbose_name="Last Name", null=False, blank=False
    )
    profile_picture = models.ImageField(
        upload_to=profile_picture_path,
        verbose_name="Profile Picture",
        null=True,
        blank=True,
        default=None
    )
    about = models.TextField(verbose_name="About", null=True, blank=True)

    class Meta:
        db_table = "profiles"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Profile of user: {self.first_name} {self.last_name}"


class PasswordResetToken(models.Model):
    password_reset_token_id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid7,
        editable=False,
        verbose_name="Password Reset Token ID",
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="password_reset_tokens",
        verbose_name="User",
    )
    token_hash = models.CharField(max_length=255, unique=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    used_at = models.DateTimeField(null=True, blank=True)
    expires_at = models.DateTimeField(db_index=True)
    revoked_at = models.DateTimeField(null=True, blank=True)
    request_ip_address = models.GenericIPAddressField(
        max_length=255, null=True, blank=True
    )
    user_agent = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "passwordresettokens"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Reset Token - {self.token_hash[11]} for user {self.user.email}"
