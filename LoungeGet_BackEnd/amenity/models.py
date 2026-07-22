from django.db import models
import uuid
# Create your models here.

class Amenity(models.Model):
    AMENITY_TYPE_CHOICES = [
    ("COMPLIMENTARY", "Complimentary"),
    ("FREE", "Free"),
  ]
    amenity_id = models.BigAutoField(
        primary_key=True, editable=False, verbose_name="Amenity ID"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Last Updated")
    amenity_name = models.CharField(max_length=255, verbose_name="Amenity Name")
    amenity_description = models.TextField(
        null=True, blank=True, verbose_name="Amenity Description"
    )
    amenity_type = models.CharField(
        max_length=20, choices=AMENITY_TYPE_CHOICES, verbose_name="Amenity Type"
    )

    class Meta:
        db_table = "amenity"
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f"{self.amenity_name}"


class AmenityImage(models.Model):
  amenity_image_id = models.BigAutoField(primary_key=True, editable=False, verbose_name="Amenity Image ID")
  amenity = models.ForeignKey(Amenity, on_delete=models.CASCADE, related_name='images', verbose_name="Amenity ID")
  amenity_image_alt_text = models.CharField(max_length=255, null=True, blank=True, verbose_name="Amenity Image Alternative Text")
  amenity_image_s3_key = models.CharField(max_length=512, null=True, blank=True, verbose_name="Amenity Image Amazon S3 Key")
  amenity_image_order = models.PositiveSmallIntegerField(default=1, verbose_name="Amenity Image Order")
  created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

  class Meta:
    db_table = "amenity_images"
    ordering = ['-created_at']

  
  def __str__(self) -> str:
    return f"{self.amenity.amenity_name} - Image {self.amenity_image_order}"
