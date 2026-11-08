from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.contrib.auth.password_validation import validate_password
from django.core.validators import RegexValidator, EmailValidator
from django.core.exceptions import ValidationError
from django.db.utils import IntegrityError
from accounts.models import Profile
import datetime
import getpass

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


class Command(BaseCommand):
    help = "Creates a superuser / superadmin for the app on invocation"

    def handle(self, *args, **options):
        user = get_user_model()
        self.stdout.write(self.style.NOTICE("Creating SUPERUSER/ADMIN!!!"))
        email = input("Please enter email: ")
        password = getpass.getpass("Please enter password: ", echo_char="*")
        passwordConfirm = getpass.getpass(
            "Please enter password (again): ", echo_char="*"
        )
        admin_first_name = input("Please enter First Name: ")
        admin_middle_name = input("Please enter Middle Name. Leave blank otherwise: ")
        admin_last_name = input("Please enter Last Name: ")
        try:
            validate_email = EmailValidator(
                message="Sorry! This email is not valid!",
                code="invalid_email",
            )
            validate_email(email)
            validate_password(password=password)
            EmailValidator(
                message="Sorry! This email is not valid!", code="Invalid Email"
            ).__call__(email)
            RegexValidator(
                regex=r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[!@#$%^])(?!^[!@#$%^])(?![^!@#$%^]*[!@#$%^]$)[A-Za-z\d!@#$%^]{8,32}$",
                message="Sorry! This password is not valid! Password must be between 8-32 characters. be a combination of letters and numbers with an '@' between them",
            ).__call__(password)
            if password.strip() != passwordConfirm.strip():
                raise ValidationError("Error: Passwords don't match")

            admin_user = user.objects.create(
                email=email, is_staff=True, is_superuser=True, is_email_verified=True
            )
            admin_user.set_password(password)
            admin_user.save()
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
            admin_group, created = Group.objects.get_or_create(name="ADMIN")
            if created:
                admin_user.groups.set([admin_group])
                admin_group.permissions.set(Permission.objects.all())

            self.stdout.write(self.style.SUCCESS("Admin User Created Successfully!"))
            user_group, created = Group.objects.get_or_create(name="USER")
            if created:
                user_perms = Permission.objects.filter(
                    codename__in=USER_PERMISSION_CODENAMES
                )
                user_group.permissions.set(user_perms)
                user_group.save()
            self.stdout.write(self.style.SUCCESS("User Groups Created Successfully!"))

        except ValidationError as ve:
            for message in ve:
                self.stdout.write(self.style.ERROR(f"Error: {message}\n"))

        except IntegrityError as ie:
            self.stdout.write(self.style.ERROR(f"Error: {ie}"))
