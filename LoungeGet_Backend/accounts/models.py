from django.db import models, IntegrityError
from django.contrib.auth.models import (
    AbstractBaseUser,
    PermissionsMixin,
    BaseUserManager,
    Group,
    Permission,
)
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator, EmailValidator
from django.contrib.auth.password_validation import validate_password
import uuid
from utils.auditlogger import createLog

# Create your models here.


USER_PERMISSION_CODENAMES = [
    "change_profile",
    "view_profile",
    "delete_profile",
    "view_airline",
    "view_airport",
    "view_airportimage",
    "view_amentiy",
    "add_blogcategory",
    "change_blogcategory",
    "delete_blogcategory",
    "view_blogcategory",
    "add_blogpost",
    "change_blogpost",
    "delete_blogpost",
    "add_blogpostimage",
    "change_blogpostimage",
    "delete_blogpostimage",
    "view_blogpostimage",
    "add_comment",
    "change_comment",
    "delete_comment",
    "view_comment",
    "view_lounge",
    "view_loungeimage",
    "view_terminal",
    "view_terminalimage",
    "view_country",
    "view_subdivision",
    "view_city",
    "add_review",
    "change_review",
    "delete_review",
    "view_review",
    "view_airportstats",
    "view_amenitystats",
    "view_loungestats",
    "view_terminalstats",
]


class LoungegetUserManager(BaseUserManager):
    def validate_email_and_password(self, email, password):
        validate_email = EmailValidator(
            message="Sorry! This email is not valid!",
            code="invalid_email",
        )

        validate_email(email)
        validate_password(password=password)

        return email, password

    def create_user(self, email, password):
        if not email:
            raise ValueError("Email is required")

        validated_email, validated_password = self.validate_email_and_password(
            email, password
        )

        normalized_email = self.normalize_email(validated_email)

        user = self.model(email=normalized_email)
        user.set_password(validated_password)

        if self.model.objects.filter(email=normalized_email).exists():
            raise ValueError("A user with this email already exists.")
        else:
            user.save(using=self._db)
            createLog(
                {
                    "entity_type": "USER",
                    "entity_id": str(user.pk),
                    "actor": "USER",
                    "action_type": "CREATED",
                    "actor_email": user.email,
                    "changes": {"user_id": {"old": None, "new": str(user.pk)}},
                }
            )
            user_group, created = Group.objects.get_or_create(name="USER")
            if created:
                createLog(
                    {
                        "entity_type": "ROLE",
                        "entity_id": str(user_group.pk),
                        "actor": "USER",
                        "action_type": "CREATED",
                        "actor_email": user.email,
                        "changes": {"role": {"old": None, "new": "USER"}},
                    }
                )
                user_perms = Permission.objects.filter(
                    codename__in=USER_PERMISSION_CODENAMES
                )
                user_group.permissions.set(user_perms)
            user.groups.set([user_group])
            user_group.save()
            createLog(
                {
                    "entity_type": "USER",
                    "entity_id": str(user.pk),
                    "actor": "USER",
                    "action_type": "UPDATED",
                    "actor_email": user.email,
                    "changes": {
                        "user": {
                            "role": {"old": None, "new": "USER"},
                        },
                    },
                }
            )

            return user

    def create_superuser(
        self, email, password, admin_first_name, admin_middle_name, admin_last_name
    ):
        admin_user = self.create_user(email, password)
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.is_email_verified = True

        if admin_user.is_staff is not True:
            raise ValueError("Superuser must have is_staff=True")

        if admin_user.is_superuser is not True:
            raise ValueError("Superuser must have is_superuser=True")

        admin_user.save(using=self._db)
        createLog(
            {
                "entity_type": "USER",
                "entity_id": str(admin_user.pk),
                "actor": "USER",
                "action_type": "CREATED",
                "actor_email": admin_user.email,
                "changes": {"user_id": {"old": None, "new": str(admin_user.pk)}},
            }
        )
        admin_profile = Profile.objects.create(
            user=admin_user,
            first_name=admin_first_name,
            middle_name=(
                admin_middle_name.strip()
                if (admin_middle_name and admin_middle_name.strip())
                else None
            ),
            last_name=admin_last_name,
            profile_picture=None,
            about=None,
        )
        createLog(
            {
                "entity_type": "PROFILE",
                "entity_id": str(admin_profile.pk),
                "actor": "USER",
                "action_type": "CREATED",
                "actor_email": admin_user.email,
                "changes": {"profile_id": {"old": None, "new": str(admin_profile.pk)}},
            }
        )
        admin_group, created = Group.objects.get_or_create(name="ADMIN")
        if created:
            createLog(
                {
                    "entity_type": "ROLE",
                    "entity_id": str(admin_group.pk),
                    "actor": "USER",
                    "action_type": "CREATED",
                    "actor_email": admin_user.email,
                    "changes": {
                        "user": {
                            "role": {"old": None, "new": "ADMIN"},
                        }
                    },
                }
            )
        admin_user.groups.set([admin_group], clear=True)
        admin_group.permissions.set(Permission.objects.all())
        createLog(
            {
                "entity_type": "USER",
                "entity_id": str(admin_user.pk),
                "actor": "USER",
                "action_type": "UPDATED",
                "actor_email": admin_user.email,
                "changes": {
                    "user": {
                        "role": {"old": None, "new": "ADMIN"},
                    }
                },
            }
        )

        return admin_user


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

    objects = LoungegetUserManager()

    class Meta:
        db_table = "users"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"User with Email: {self.email}"

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []


def profile_picture_path(instance, filename):
    # file will be uploaded to MEDIA_ROOT / profile_<id> / profile_picture / <filename>
    filename = filename.strip().lower().replace(" ", "_")
    return f"{instance.profile_id}/profile_picture/{filename}"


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
        max_length=255, verbose_name="Middle Name", null=True
    )
    last_name = models.CharField(
        max_length=255, verbose_name="Last Name", null=False, blank=False
    )
    profile_picture = models.ImageField(
        upload_to=profile_picture_path,
        verbose_name="Profile Picture",
        null=True,
        default=None,
    )
    about = models.TextField(verbose_name="About", null=True)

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
    used_at = models.DateTimeField(null=True)
    expires_at = models.DateTimeField(db_index=True)
    revoked_at = models.DateTimeField(null=True)
    request_ip_address = models.GenericIPAddressField(max_length=255, null=True)
    user_agent = models.TextField(null=True)

    class Meta:
        db_table = "passwordresettokens"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Reset Token - {self.token_hash[11]} for user {self.user.email}"
