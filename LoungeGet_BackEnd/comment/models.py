from django.db import models

from accounts.models import Profile
from blogs.models import BlogPost
import uuid
# Create your models here.


class Comment(models.Model):
  comment_id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid7, verbose_name="Comment ID")
  author = models.ForeignKey(Profile, on_delete=models.SET_NULL, null=True, related_name="comments", verbose_name="Author")
  blog = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name="comments", verbose_name="Blog Post")
  parent_comment = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True, related_name="replies", verbose_name="Parent Comment")
  comment_content = models.TextField(verbose_name="Comment Content")
  created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
  updated_at = models.DateTimeField(auto_now=True, verbose_name="Updated")


  class Meta:
    db_table = "comment"
    ordering = ['-created_at']

  
  def __str__(self) -> str:
    return f"Comment {str(self.comment_id)[:11]} by {self.author.first_name} {self.author.last_name}" # type: ignore
  

class CommentFlag(models.Model):
  comment_flag_id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid7, verbose_name="Comment Flag ID")
  comment_id = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name="flags", verbose_name="Comment")
  profile_id = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="flag", verbose_name="Profile")
  reason = models.TextField(verbose_name="Flagging Reason")
  created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")


  class Meta:
    db_table = "comment_flag"
    ordering = ['-created_at']

  
  def __str__(self) -> str:
    return f"Comment Flag: {str(self.comment_flag_id)[:11]} on {self.comment_id} at {self.comment_id.created_at}"
  


class CommentModeration(models.Model):
  COMMENT_MODERATION_TYPE_CHOICES = [
    ("APPROVED", "Approved"),
    ("REMOVED", "Removed"),
    ("UNDER REVIEW", "Under Review"),
    ("REINSTATED", "Reinstated"),
  ]
  comment_moderation_id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid7, verbose_name="Comment Moderation ID")
  comment_id = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name="commentmoderation", verbose_name="Comment")
  profile_id = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="commentmoderation", verbose_name="Moderator")
  moderation_action = models.CharField(max_length=20, choices=COMMENT_MODERATION_TYPE_CHOICES, verbose_name="Moderation Action")
  moderation_reason = models.TextField(verbose_name="Flagging Reason")
  created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")


  class Meta:
    db_table = "comment_moderation"
    ordering = ['-created_at']

  
  def __str__(self) -> str:
    return f"{self.profile_id.first_name} {self.profile_id.last_name} {self.moderation_action} comment \"{self.comment_id.comment_content[10] + '...'}\" on ${self.created_at}"