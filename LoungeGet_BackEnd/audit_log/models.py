from django.db import models
import uuid
from accounts.models import Profile
# Create your models here.

class AuditLog(models.Model):
  ENTITY_TYPE_CHOICES = [
    ("USER", "User"),
    ("PROFILE", "Profile"),
    ("TOKEN", "Token"),
    ("AIRPORT", "Airport"),
    ("TERMINAL", "Terminal"),
    ("LOUNGE", "Lounge"),
    ("AMENITY", "Amenity"),
    ("BLOG", "Blog"),
    ("COMMENT", "Comment"),
    ("COMMENT_MODERATION", "Comment_Moderation"),
  ]

  ACTION_TYPE_CHOICES = [
    ("CREATED", "Created"),
    ("UPDATED", "Updated"),
    ("DELETED", "Deleted"),
    ("REMOVED", "Removed"),
    ("UNDER REVIEW", "Under Review"),
    ("REINSTATED", "Reinstated"),
  ]
  auditlog_id = models.BigAutoField(primary_key=True, editable=False, verbose_name="Audit Log ID")
  actor_profile_id = models.ForeignKey(Profile, on_delete=models.SET_NULL, null=True, related_name="audits", verbose_name="Actor")
  entity_type = models.CharField(max_length=20, choices=ENTITY_TYPE_CHOICES, verbose_name="Entity Type")
  entity_id = models.UUIDField(editable=False, default=uuid.uuid7, verbose_name="Affected Entity ID")
  action_type = models.CharField(max_length=20, choices=ACTION_TYPE_CHOICES, verbose_name="Action Type")
  metadata = models.JSONField(null=True, verbose_name="Metadata")
  created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")


  class Meta:
    db_table = "auditlog"
    ordering = ['-created_at']

  
  def __str__(self) -> str:
    return f"{self.entity_type} with ID {self.entity_id}: {self.action_type} by {self.actor_profile_id.first_name} {self.actor_profile_id.last_name}" # type: ignore
  
