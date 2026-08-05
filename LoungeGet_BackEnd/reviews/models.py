from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from accounts.models import Profile
from airport.models import Airport
from lounge.models import Lounge
from amenity.models import Amenity
from terminal.models import Terminal
import uuid
# Create your models here.


class Review(models.Model):
    review_id = models.UUIDField(
        primary_key=True, default=uuid.uuid7, editable=False, verbose_name="Review ID"
    )
    profile = models.ForeignKey(
        Profile, on_delete=models.CASCADE, related_name="reviews"
    )

    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        db_index=True
    )
    title = models.CharField(max_length=200, blank=True)
    comment = models.TextField(blank=True)

    airport = models.ForeignKey(
        Airport, on_delete=models.CASCADE, null=True, blank=True, related_name="reviews"
    )
    lounge = models.ForeignKey(
        Lounge,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="reviews",
    )
    terminal = models.ForeignKey(
        Terminal,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="reviews",
    )
    amenity = models.ForeignKey(
        Amenity,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="reviews",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["profile", "airport"],
                condition=models.Q(airport__isnull=False),
                name="unique_user_airport_review",
            ),
            models.UniqueConstraint(
                fields=["profile", "lounge"],
                condition=models.Q(lounge__isnull=False),
                name="unique_user_lounge_review",
            ),
            models.UniqueConstraint(
                fields=["profile", "terminal"],
                condition=models.Q(terminal__isnull=False),
                name="unique_user_terminal_review",
            ),
            models.UniqueConstraint(
                fields=["profile", "amenity"],
                condition=models.Q(amenity__isnull=False),
                name="unique_user_amenity_review",
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(
                        airport__isnull=False,
                        lounge__isnull=True,
                        terminal__isnull=True,
                        amenity__isnull=True,
                    )
                    | models.Q(
                        airport__isnull=True,
                        lounge__isnull=False,
                        terminal__isnull=True,
                        amenity__isnull=True,
                    )
                    | models.Q(
                        airport__isnull=True,
                        lounge__isnull=True,
                        terminal__isnull=False,
                        amenity__isnull=True,
                    )
                    | models.Q(
                        airport__isnull=True,
                        lounge__isnull=True,
                        terminal__isnull=True,
                        amenity__isnull=False,
                    )
                ),
                name="review_must_target_exactly_one_entity",
            ),
        ]

    def __str__(self):
        target = self.airport or self.lounge or self.terminal or self.amenity
        return f"Review by {self.profile} for {target} ({self.rating}★)"
