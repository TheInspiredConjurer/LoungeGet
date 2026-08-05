from django.db import models
from reference.models import Country
from airport.models import Airport

# Create your models here.


def airline_logo_path(instance, filename):
    # file will be uploaded to MEDIA_ROOT / airline_logos/ airline_<id>/<filename>
    return f"airline_logos/{instance.airline_id}/{filename}"


class Airline(models.Model):

    class AirlineStatusChoices(models.TextChoices):
            ACTIVE = "ACTIVE", "Active"
            DEFUNCT = "DEFUNCT", "Defunct"
            SUSPENDED = "SUSPENDED", "Suspended"

    airline_id = models.BigAutoField(
        primary_key=True, editable=False, verbose_name="Airline ID"
    )

    airline_name = models.CharField(max_length=100, null=True, blank=True, verbose_name="Airline Name")
    airline_iata_code = models.CharField(
        max_length=3, null=True, blank=True, verbose_name="IATA Code"
    )
    airline_icao_code = models.CharField(
        max_length=4, null=True, blank=True, verbose_name="ICAO Code"
    )
    callsign = models.CharField(
        max_length=100, null=True, blank=True, verbose_name="Call Sign"
    )
    country = models.ForeignKey(
        Country, on_delete=models.SET_NULL, null=True, blank=True
    )
    website_urk = models.URLField(null=True, blank=True, verbose_name="Website Link")
    logo = models.ImageField(
        upload_to=airline_logo_path,
        verbose_name="Airline Logo",
        null=True,
        blank=True,
    )
    alliance = models.CharField(
        max_length=100, null=True, blank=True, verbose_name="Airline Alliance"
    )
    founded = models.DateField(
        auto_now_add=False, null=True, blank=True, verbose_name="Founded"
    )
    hub_airports = models.ManyToManyField(
        Airport,
        related_name="hub_airlines",
        blank=True,
        verbose_name="Hub Airport",
    )
    fleet_size = models.PositiveSmallIntegerField(
        default=1, null=True, blank=True, verbose_name="Fleet Size"
    )
    airline_status = models.CharField(
        max_length=50,
        choices=AirlineStatusChoices.choices,
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.airline_name
