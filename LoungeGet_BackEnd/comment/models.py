from django.db import models

from accounts.models import Profile
from blogs.models import BlogPost
import uuid
# Create your models here.


class Comment(models.Model):
  comment_id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid7, verbose_name="Comment ID")
  author = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="comments", verbose_name="Author")
  blog = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name="comments", verbose_name="Blog Post")
  parent_comment = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True, related_name="replies", verbose_name="Parent Comment")
  comment_content = models.TextField(verbose_name="Comment Content")
  created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
  updated_at = models.DateTimeField(auto_now=True, verbose_name="Updated")


  class Meta:
    db_table = "comment"
    ordering = ['-created_at']

  
  def __str__(self) -> str:
    return f"Comment {str(self.comment_id)[:11]} by {self.author.first_name} {self.author.last_name}"
  