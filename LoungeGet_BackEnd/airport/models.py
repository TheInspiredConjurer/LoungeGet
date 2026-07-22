from django.db import models
import uuid
# Create your models here.

class Airport(models.Model):
    AIRPORT_TYPE_CHOICES = [
    ("small_airport", "Small Airport"),
    ("medium_airport", "Medium Airport"),
    ("large_airport", "Large Airport"),
  ]
    airport_id = models.BigAutoField(
        primary_key=True, editable=False, verbose_name="Airport ID"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Last Updated")
    iata_code = models.CharField(
        max_length=3, null=True, blank=True, verbose_name="IATA Code"
    )
    icao_code = models.CharField(
        max_length=4, null=True, blank=True, verbose_name="ICAO Code"
    )
    airport_name = models.CharField(max_length=255, verbose_name="Airport Name")
    time_zone = models.CharField(max_length=80, verbose_name="Time Zone")
    city = models.CharField(max_length=100, verbose_name="City", null=True, blank=True)
    country = models.CharField(
        max_length=100, verbose_name="Country", null=True, blank=True
    )
    country_code = models.CharField(max_length=8, verbose_name="Country Code", null=True, blank=True)
    subdivision = models.CharField(
        max_length=8, verbose_name="Subdivision", null=True, blank=True
    )
    continent = models.CharField(max_length=15, verbose_name="Continent", null=True, blank=True)
    latitude = models.FloatField(verbose_name="Latitude")
    longitude = models.FloatField(verbose_name="Longitude")
    elevation_in_feet = models.FloatField(
        verbose_name="Elevation in feet", null=True, blank=True
    )
    airport_type = models.CharField(
        max_length=30,
        choices=AIRPORT_TYPE_CHOICES,
        verbose_name="Airport Type",
        null=True,
        blank=True,
    )
    scheduled_service = models.BooleanField(
        default=False, verbose_name="Provides Scheduled Services", null=True, blank=True
    )
    wikipedia_url = models.URLField(null=True, blank=True, verbose_name="Wikipedia Link")
    website_url = models.URLField(null=True, blank=True, verbose_name="Website Link")
    runway_length_in_feet = models.IntegerField(
        null=True, blank=True, verbose_name="Runway Length in feet"
    )
    flightradar24_url = models.URLField(
        null=True, blank=True, verbose_name="FlightRadar24 Link"
    )
    radarbox_url = models.URLField(null=True, blank=True, verbose_name="RadarBox Link")
    flightaware_url = models.URLField(
        null=True, blank=True, verbose_name="FlightAware Link"
    )

    class Meta:
        db_table = "airport"
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f"{self.airport_name}"


class AirportImage(models.Model):
  airport_image_id = models.BigAutoField(primary_key=True, editable=False, verbose_name="Airport Image ID")
  airport = models.ForeignKey(Airport, on_delete=models.CASCADE, related_name='images', verbose_name="Airport ID")
  airport_image_alt_text = models.CharField(max_length=255, null=True, blank=True, verbose_name="Airport Image Alternative Text")
  airport_image_s3_key = models.CharField(max_length=512, null=True, blank=True, verbose_name="Airport Image Amazon S3 Key")
  airport_image_order = models.PositiveSmallIntegerField(default=1, verbose_name="Airport Image Order")
  created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

  class Meta:
    db_table = "airport_images"
    ordering = ['-created_at']

  
  def __str__(self) -> str:
    return f"{self.airport.airport_name} - Image {self.airport_image_order}"
