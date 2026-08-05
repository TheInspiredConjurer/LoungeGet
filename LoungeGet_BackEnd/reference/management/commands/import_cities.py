from decimal import Decimal
from pathlib import Path
import csv
from typing import Iterator

from django.core.management.base import BaseCommand
from django.db import transaction

from reference.models import Country, Subdivision, City


class Command(BaseCommand):
    help = "Imports cities from GeoNames cities500.txt"

    BASE_DIR = Path(__file__).resolve().parents[3]
    CITY_FILE = BASE_DIR / "data" / "geonames" / "cities500.txt"

    COLUMN_NAMES = (
        "geonameid",
        "name",
        "ascii_name",
        "alternate_names",
        "latitude",
        "longitude",
        "feature_class",
        "feature_code",
        "country_code",
        "cc2",
        "admin1_code",
        "admin2_code",
        "admin3_code",
        "admin4_code",
        "population",
        "elevation",
        "dem",
        "timezone",
        "modification_date",
    )

    def load_rows(self) -> Iterator[dict[str, str]]:
        with open(
            self.CITY_FILE,
            encoding="utf-8",
            newline="",
        ) as file:
            reader = csv.DictReader(
                (line for line in file if not line.startswith("#")),
                delimiter="\t",
                fieldnames=self.COLUMN_NAMES,
            )

            yield from reader

    def load_country_cache(self) -> None:
        self.country_cache = {
            country.iso2: country for country in Country.objects.all()
        }

    def load_subdivision_cache(self) -> None:
        self.subdivision_cache = {
            (sub.country.iso2, sub.code): sub
            for sub in Subdivision.objects.select_related("country")
        }

    def handle(self, *args, **options):
        with transaction.atomic():
            self.stdout.write(self.style.SUCCESS("Starting city import..."))

            self.load_country_cache()
            self.load_subdivision_cache()
            created_count = 0
            for row in self.load_rows():
                city = self.transform_row(row)
                self.import_city(city)
                created_count += 1

            self.stdout.write(self.style.SUCCESS("Successfully imported all cities. Total cities imported: {}".format(created_count)))

    def transform_row(
        self,
        row: dict[str, str],
    ) -> dict[str, object]:

        country_iso2 = row["country_code"]
        admin1_code = row["admin1_code"]

        try:
            country = self.country_cache[country_iso2]
        except KeyError:
            raise ValueError(f"Unknown country code: {country_iso2}")

        subdivision = None

        if admin1_code:
            subdivision = self.subdivision_cache.get((country_iso2, admin1_code))

        print(f"Transforming row for city: {row['name']} in country: {country.name}, subdivision: {subdivision.name if subdivision else 'N/A'}")
        return {
            "geoname_id": int(row["geonameid"]),
            "country": country,
            "subdivision": subdivision,
            "name": row["name"],
            "ascii_name": row["ascii_name"],
            "latitude": (Decimal(row["latitude"]) if row["latitude"] else None),
            "longitude": (Decimal(row["longitude"]) if row["longitude"] else None),
            "population": (int(row["population"]) if row["population"] else None),
            "timezone": row["timezone"],
            "feature_code": row["feature_code"],
        }

    def import_city(
        self,
        city_data: dict[str, object],
    ) -> bool:
  
        _, created = City.objects.update_or_create(
            geoname_id=city_data["geoname_id"],
            defaults=city_data,
        )

        return created
