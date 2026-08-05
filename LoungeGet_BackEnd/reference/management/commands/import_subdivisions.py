from django.core.management.base import BaseCommand
from pathlib import Path
import csv
from typing import Iterator
from django.db import transaction
from reference.models import Country, Subdivision


class Command(BaseCommand):
    help = "Imports subdivisions from GeoNames admin1CodesASCII.txt"
    BASE_DIR = Path(__file__).resolve().parents[3]

    SUBDIVISION_FILE = BASE_DIR / "data" / "geonames" / "admin1CodesASCII.txt"

    COLUMN_NAMES = (
        "code",
        "name",
        "ascii_name",
        "geoname_id",
    )

    def load_rows(self) -> Iterator[dict[str, str]]:
        with open(
            self.SUBDIVISION_FILE,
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

    def handle(self, *args, **options):
        with transaction.atomic():
            self.stdout.write(self.style.SUCCESS("Starting subdivision import..."))
            self.load_country_cache()
            for row in self.load_rows():
                subdivision = self.transform_row(row)
                self.import_subdivision(subdivision)

            self.stdout.write(
                self.style.SUCCESS(f"Successfully imported all subdivisions")
            )

    def transform_row(
        self,
        row: dict[str, str],
    ) -> dict[str, object]:

        country_iso2, subdivision_code = row["code"].split(".", maxsplit=1)
        try:
            country = self.country_cache[country_iso2]
        except KeyError:
            raise ValueError(f"Unknown country code: {country_iso2}")

        return {
            "geoname_id": int(row["geoname_id"]),
            "country": country,
            "code": subdivision_code,
            "name": row["name"],
            "ascii_name": row["ascii_name"],
        }

    def import_subdivision(self, subdivision_data: dict[str, object]) -> None:

        created = Subdivision.objects.update_or_create(
            country=subdivision_data["country"],
            code=subdivision_data["code"],
            defaults=subdivision_data,
        )

        return created
