from django.core.management.base import BaseCommand
from pathlib import Path
import csv
from typing import Iterator
from decimal import Decimal
from django.db import transaction
from reference.models import Country


class Command(BaseCommand):
    help = "Imports countries from GeoNames countryinfo.txt"
    BASE_DIR = Path(__file__).resolve().parents[3]
    print(BASE_DIR)

    COUNTRY_FILE = BASE_DIR / "data" / "geonames" / "countryInfo.txt"

    COLUMN_NAMES = (
        "ISO",
        "ISO3",
        "ISO-Numeric",
        "fips",
        "Country",
        "Capital",
        "Area(in sq km)",
        "Population",
        "Continent",
        "tld",
        "CurrencyCode",
        "CurrencyName",
        "Phone",
        "Postal Code Format",
        "Postal Code Regex",
        "Languages",
        "geonameid",
        "neighbours",
        "EquivalentFipsCode",
    )

    def load_rows(self) -> Iterator[dict[str, str]]:
        with open(
            self.COUNTRY_FILE,
            encoding="utf-8",
            newline="",
        ) as file:
            reader = csv.DictReader(
                (line for line in file if not line.startswith("#")),
                delimiter="\t",
                fieldnames=self.COLUMN_NAMES,
            )

            yield from reader

    def handle(self, *args, **options):
        with transaction.atomic():
            self.stdout.write(self.style.SUCCESS("Starting country import..."))
            for row in self.load_rows():
                country = self.transform_row(row)
                self.import_country(country)

            self.stdout.write(
                self.style.SUCCESS(f"Successfully imported all countries")
            )

    def transform_row(
        self,
        row: dict[str, str],
    ) -> dict[str, object]:

        return {
            "geoname_id": int(row["geonameid"]),
            "iso2": row["ISO"],
            "iso3": row["ISO3"],
            "iso_numeric": int(row["ISO-Numeric"]),
            "name": row["Country"],
            "capital": row["Capital"],
            "continent": row["Continent"],
            "area_sq_km": (
                Decimal(row["Area(in sq km)"]) if row["Area(in sq km)"] else None
            ),
            "population": int(row["Population"]) if row["Population"] else None,
            "tld": row["tld"],
            "currency_code": row["CurrencyCode"],
            "currency_name": row["CurrencyName"],
            "phone_prefix": row["Phone"],
            "languages": (row["Languages"].split(",") if row["Languages"] else []),
            "neighbours": (row["neighbours"].split(",") if row["neighbours"] else []),
        }

    def import_country(
        self,
        country_data: dict,
    ) -> None:

        Country.objects.update_or_create(
            iso2=country_data["iso2"],
            defaults=country_data,
        )
