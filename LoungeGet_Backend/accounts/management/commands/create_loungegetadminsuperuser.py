from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.contrib.auth.password_validation import validate_password
from django.core.validators import RegexValidator, EmailValidator
from django.core.exceptions import ValidationError
from django.db.utils import IntegrityError
from accounts.models import Profile
from utils.auditlogger import createLog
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
        User = get_user_model()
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

            admin_user = User.objects.create_superuser(
                email=email,
                admin_first_name=admin_first_name,
                admin_middle_name=admin_middle_name,
                admin_last_name=admin_last_name,
                password=password,
            )
            createLog(
                {
                    "modelType":"User", 
                    "modelId":str(admin_user.pk),
                    "actor":"User",
                    "action_type":"Created",
                    "actor_email":admin_user.email,
                    "changes":{"old": None, "new": str(admin_user.pk)},
                }
            )

            self.stdout.write(
                self.style.SUCCESS(
                    "Successfully Created Admin User, User Groups and set appropriate permissions!"
                )
            )

        except ValidationError as ve:
            for message in ve:
                self.stdout.write(self.style.ERROR(f"Error: {message}\n"))

        except IntegrityError as ie:
            self.stdout.write(self.style.ERROR(f"Error: {ie}"))
