from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _
import re


class MaximumLengthValidator:
    def __init__(self, max_length=32):
        self.max_length = max_length

    def validate(self, password, user=None):
        if len(password) > self.max_length:
            raise ValidationError(
                _("This password must contain at most %(max_length)d characters."),
                code="password_too_long",
                params={"max_length": self.max_length},
            )

    def get_help_text(self):
        return _(
            "Your password must contain at most %(max_length)d characters."
            % {"max_length": self.max_length}
        )


class UniquePatternValidator:
    def __init__(self, unique_pattern=None):
        self.unique_pattern = unique_pattern

    def validate(self, password, user=None):
        if not re.fullmatch(self.unique_pattern, password.strip()):
            raise ValidationError(
                _(
                    "Sorry! This password is not valid! Password must be between 8-32 characters. be a combination of letters and numbers with an '@' between them"
                ),
                code="password_does_not_satisfy_unique_pattern",
                params={"unique_pattern": self.unique_pattern},
            )

    def get_help_text(self):
        return _(
            "Your password must satisfy this pattern: Between 8-32 characters, a combination of letters and numbers with an '@' between them"
        )
