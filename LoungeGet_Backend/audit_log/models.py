from django.db import models
import uuid

# Create your models here.


class AuditLog(models.Model):
    MODEL_TYPE_CHOICES = [
        ("USER", "User"),
        ("PROFILE", "Profile"),
        ("ROLE", "Role"),
        ("TOKEN", "Token"),
        ("AIRPORT", "Airport"),
        ("TERMINAL", "Terminal"),
        ("LOUNGE", "Lounge"),
        ("AMENITY", "Amenity"),
        ("BLOG", "Blog"),
        ("COMMENT", "Comment"),
        ("COUNTRY", "Country"),
        ("SUBDIVISION", "Subdivision"),
        ("CITY", "City"),
    ]

    ACTOR_TYPE_CHOICES = [
        ("USER", "User"),
        ("SYSTEM", "System"),
    ]

    ACTION_TYPE_CHOICES = [
        ("CREATED", "Created"),
        ("UPDATED", "Updated"),
        ("DELETED", "Deleted"),
        ("REMOVED", "Removed"),
        ("LOGGED IN", "Logged In"),
        ("LOGGED OUT", "Logged Out"),
        ("UNDER_REVIEW", "Under Review"),
        ("REINSTATED", "Reinstated"),
        ("REVOKED", "Revoked"),
    ]

    auditlog_id = models.BigAutoField(
        primary_key=True, editable=False, verbose_name="Audit Log ID"
    )
    entity_type = models.CharField(
        max_length=20,
        choices=MODEL_TYPE_CHOICES,
        verbose_name="Entity Type",
        db_comment="Airport, Terminal, Lounge, etc.",
    )
    entity_id = models.CharField(
        max_length=255,
        null=True,
        verbose_name="Affected Entity ID",
        db_comment="ID of model changed:- AirportId, LoungeId, TerminalId, etc.",
    )
    actor = models.CharField(
        max_length=20,
        choices=ACTOR_TYPE_CHOICES,
        verbose_name="Actor Type",
        db_comment="Who performed the action? (USER or SYSTEM)",
    )
    action_type = models.CharField(
        max_length=20,
        choices=ACTION_TYPE_CHOICES,
        verbose_name="Action Type",
        db_comment="What happened (Created, Updated, Deleted, etc.)",
    )
    actor_email = models.CharField(
        max_length=100,
        null=True,
        verbose_name="Actor",
        db_comment="The actual entity that performed the action (UserEmail) or NULL in case of System",

    )
    changes = models.JSONField(
        null=True,
        verbose_name="Metadata",
        db_comment="Record of (old + new) values, stored as JSON",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "auditlog"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.modelType} => {self.action_type if self.action_type != "Under Review" else 'Has put under review' } with ID {self.modelId} => by {self.actor_email if self.actor_email is not None else 'SYSTEM'}"
