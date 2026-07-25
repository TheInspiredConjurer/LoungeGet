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

        if extra_fields.get("admin_code") is not None:
            user.admin_code = extra_fields["admin_code"]
        else:
            user.admin_code = None

        user.save(using=self._db)

        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_email_verified", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")

        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        # if extra_fields.get("admin_code") is not None:
        # 	extra_fields["admin_code"] = extra_fields.get("admin_code")
        # else:
        # 	extra_fields.setdefault["admin_code"] = None

        return self.create_user(email, password, **extra_fields)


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


class Role(models.Model):

    class RoleChoices(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        USER = "USER", "User"

    role_id = models.SmallAutoField(primary_key=True, verbose_name="Role ID")
    role = models.CharField(
        max_length=20, choices=RoleChoices.choices, verbose_name="Role"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Last Updated")

    class Meta:
        db_table = "role"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.role}"


def profile_picture_path(instance, filename):
    # file will be uploaded to MEDIA_ROOT / user_<id>/profile_picture/<filename>
    return f"{instance.user.user_id}/profile_picture/{filename}"


class Profile(models.Model):
    user_profile_id = models.UUIDField(
        primary_key=True, default=uuid.uuid7, editable=False, verbose_name="Profile ID"
    )
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="profile", verbose_name="User ID"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Updated")
    first_name = models.CharField(
        max_length=255, verbose_name="First Name", null=True, blank=True
    )
    middle_name = models.CharField(
        max_length=255, verbose_name="Middle Name", null=True, blank=True
    )
    last_name = models.CharField(
        max_length=255, verbose_name="Last Name", null=True, blank=True
    )
    user_profile_picture = models.ImageField(
        upload_to=profile_picture_path,
        verbose_name="Profile Picture",
        null=True,
        blank=True,
    )
    about = models.TextField(verbose_name="About", null=True, blank=True)
    role = models.ForeignKey(Role, on_delete=models.PROTECT, related_name="users")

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
