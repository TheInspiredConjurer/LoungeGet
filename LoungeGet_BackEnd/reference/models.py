from django.db import models

# Create your models here.


class Country(models.Model):

    class Continent(models.TextChoices):
        AFRICA = "AF", "Africa"
        ANTARCTICA = "AN", "Antarctica"
        ASIA = "AS", "Asia"
        EUROPE = "EU", "Europe"
        NORTH_AMERICA = "NA", "North America"
        OCEANIA = "OC", "Oceania"
        SOUTH_AMERICA = "SA", "South America"

    geoname_id = models.PositiveIntegerField(unique=True)

    iso2 = models.CharField(
        max_length=2,
        unique=True,
    )
    iso3 = models.CharField(
        max_length=3,
        unique=True,
    )

    iso_numeric = models.PositiveSmallIntegerField()

    name = models.CharField(max_length=200)

    capital = models.CharField(
        max_length=200,
        blank=True,
    )

    continent = models.CharField(
        max_length=2,
        choices=Continent.choices,
    )

    area_sq_km = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        null=True,
        blank=True,
    )

    population = models.BigIntegerField(
        null=True,
        blank=True,
    )

    tld = models.CharField(
        max_length=3,
        null=True,
        blank=True,
    )

    currency_code = models.CharField(
        max_length=5,
        null=True,
        blank=True,
    )

    currency_name = models.CharField(
        max_length=50,
        null=True,
        blank=True,
    )

    phone_prefix = models.CharField(
        max_length=20,
        null=True,
        blank=True,
    )

    languages = models.JSONField(
        default=list,
        null=True,
        blank=True,
    )

    neighbours = models.JSONField(
        default=list,
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "country"
        ordering = ["pk"]

        indexes = [
            models.Index(fields=["name"]),
        ]

    def __str__(self):
        return self.name


class Subdivision(models.Model):
    subdivision_id = models.BigAutoField(
        primary_key=True,
        editable=False,
    )

    geoname_id = models.PositiveIntegerField(
        unique=True,
    )

    country = models.ForeignKey(
        Country,
        on_delete=models.CASCADE,
        related_name="subdivisions",
    )

    code = models.CharField(
        max_length=10,
    )

    name = models.CharField(
        max_length=200,
    )

    ascii_name = models.CharField(
        max_length=200,
        blank=True,
    )

    class Meta:
        db_table = "subdivision"
        constraints = [
            models.UniqueConstraint(
                fields=["country", "code"],
                name="unique_country_subdivision_code",
            )
        ]
        indexes = [
            models.Index(fields=["country"]),
        ]

    def __str__(self):
        return f"{self.name} ({self.country.name})"


class City(models.Model):
    city_id = models.BigAutoField(
        primary_key=True, editable=False, verbose_name="City ID"
    )
    country = models.ForeignKey(
        Country, on_delete=models.CASCADE, related_name="cities", verbose_name="Country"
    )

    geoname_id = models.PositiveIntegerField(
        unique=True, verbose_name="City Geoname ID"
    )

    subdivision = models.ForeignKey(
        Subdivision,
        on_delete=models.CASCADE,
        related_name="cities",
        null=True,
        blank=True,
        verbose_name="Subdivision",
    )
    name = models.CharField(max_length=200, db_index=True, verbose_name="City Name")
    ascii_name = models.CharField(
        max_length=200, blank=True, verbose_name="City ASCII Name"
    )
    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True,
        verbose_name="City Latitude",
    )
    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True,
        verbose_name="City Longitude",
    )
    population = models.BigIntegerField(
        null=True, blank=True, verbose_name="City Population"
    )
    timezone = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="City Timezone",
    )
    feature_code = models.CharField(
        max_length=10,
        blank=True,
        verbose_name="City Feature Code",
    )

    class Meta:
        db_table = "city"
        indexes = [
            models.Index(fields=["subdivision"]),
        ]

    def __str__(self):
        if self.subdivision:
            return f"{self.name} ({self.subdivision.name}, {self.country.iso2})"

        return f"{self.name} ({self.country.iso2})"
