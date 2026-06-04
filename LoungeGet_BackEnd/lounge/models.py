from django.db import models
import uuid
from amenity.models import Amenity
# Create your models here.

class Lounge(models.Model):
  lounge_id = models.UUIDField(primary_key=True, default=uuid.uuid7, editable=False, verbose_name="Lounge ID")
  created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
  updated_at = models.DateTimeField(auto_now=True, verbose_name="Last Updated")
  lounge_name = models.CharField(max_length=255, verbose_name="Lounge Name")
  lounge_description = models.TextField(null=True, blank=True, verbose_name="Lounge Description")
  opening_time = models.TimeField(null=True, blank=True, verbose_name="Opening Time")
  closing_time = models.TimeField(null=True, blank=True, verbose_name="Closing Time")
  price = models.FloatField(max_length=100, null=True, blank=True, verbose_name="Price")
  important_information = models.TextField(null=True, blank=True, verbose_name="Lounge Important Information")
  lounge_policy = models.TextField(null=True, blank=True, verbose_name="Lounge Policy")
  amenity = models.ManyToManyField(Amenity, related_name="lounges")  # type: ignore

  class Meta:
    db_table = "lounge"
    ordering = ['-created_at']

  
  def __str__(self) -> str:
    return f"{self.lounge_name}"
  

class LoungeImage(models.Model):
  lounge_image_id = models.BigAutoField(primary_key=True, editable=False, verbose_name="Lounge Image ID")
  lounge = models.ForeignKey(Lounge, on_delete=models.CASCADE, related_name='images', verbose_name="Lounge ID")
  lounge_image_alt_text = models.CharField(max_length=255, null=True, blank=True, verbose_name="Lounge Image Alternative Text")
  lounge_image_s3_key = models.CharField(max_length=512, null=True, blank=True, verbose_name="Lounge Image Amazon S3 Key")
  lounge_image_order = models.PositiveSmallIntegerField(default=1, verbose_name="Lounge Image Order")
  created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

  class Meta:
    db_table = "lounge_images"
    ordering = ['-created_at']

  
  def __str__(self) -> str:
    return f"{self.lounge.lounge_name} - Image {self.lounge_image_order}"