from django.db import models
from reference.models import Country, Subdivision, City


# Create your models here.
def airport_picture_path(instance, filename):
    # file will be uploaded to MEDIA_ROOT / airports/ airport_<id>/images/<filename>
    return f"airports/{instance.airport.airport_id}/images/{filename}"


class Airport(models.Model):
    class AirportType(models.TextChoices):
        LARGE = "large_airport"
        MEDIUM = "medium_airport"
        SMALL = "small_airport"
        HELIPORT = "heliport"
        SEAPLANE = "seaplane_base"
        BALLOON = "balloonport"
        CLOSED = "closed"

    airport_id = models.BigAutoField(
        primary_key=True, editable=False, verbose_name="Airport ID"
    )
    ourairports_id = models.PositiveIntegerField(
        unique=True,
        verbose_name="OurAirports ID",
    )
    ident = models.CharField(
        max_length=12,
        unique=True,
        verbose_name="Airport Identifier",
        db_comment="Same as GPS Code, if applicable",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Last Updated")
    iata_code = models.CharField(
        max_length=3, unique=True, null=True, blank=True, verbose_name="IATA Code"
    )
    gps_code = models.CharField(
        max_length=8,
        unique=True,
        null=True,
        blank=True,
        verbose_name="GPS Code",
    )
    name = models.CharField(max_length=255, verbose_name="Airport Name")
    country = models.ForeignKey(
        Country,
        on_delete=models.PROTECT,
        related_name="airports",
        verbose_name="Country",
    )
    city = models.ForeignKey(
        City,
        on_delete=models.PROTECT,
        related_name="airports",
        null=True,
        blank=True,
        verbose_name="City",
    )
    subdivision = models.ForeignKey(
        Subdivision,
        on_delete=models.PROTECT,
        related_name="airports",
        null=True,
        blank=True,
        verbose_name="Subdivision",
    )

    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True,
        verbose_name="Airport Latitude",
    )
    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True,
        verbose_name="Airport Longitude",
    )
    elevation_in_feet = models.IntegerField(
        verbose_name="Elevation in feet", null=True, blank=True
    )
    airport_type = models.CharField(
        max_length=30,
        choices=AirportType.choices,
        verbose_name="Airport Type",
        blank=True,
    )
    scheduled_service = models.BooleanField(
        default=False, verbose_name="Provides Scheduled Services Or Not"
    )
    wikipedia_url = models.URLField(
        null=True, blank=True, verbose_name="Wikipedia Link"
    )
    home_url = models.URLField(null=True, blank=True, verbose_name="Website Link")

    class Meta:
        db_table = "airport"
        ordering = ["airport_id"]

        indexes = [
            models.Index(fields=["name"]),
        ]

    def __str__(self):
        if self.iata_code:
            return f"{self.name} ({self.iata_code})"

        return self.name


class AirportImage(models.Model):
    airport_image_id = models.BigAutoField(
        primary_key=True, editable=False, verbose_name="Airport Image ID"
    )
    airport = models.ForeignKey(
        Airport,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Airport ID",
    )
    image = models.ImageField(
        upload_to=airport_picture_path,
        verbose_name="Airport Images",
        null=True,
        blank=True,
    )
    airport_image_alt_text = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name="Airport Image Alternative Text",
    )
    # Use this eventually when we integrate amazon S3
    # airport_image_s3_key = models.CharField(
    #     max_length=512,
    #     null=True,
    #     blank=True,
    #     verbose_name="Airport Image Amazon S3 Key",
    # )
    airport_image_order = models.PositiveSmallIntegerField(
        default=1, verbose_name="Airport Image Order"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "airport_images"
        ordering = ["airport_image_id"]

    def __str__(self) -> str:
        return f"{self.airport.name} - Image {self.airport_image_order}"
