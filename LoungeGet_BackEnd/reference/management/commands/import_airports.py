from decimal import Decimal
from pathlib import Path
import csv
from typing import Iterator

from django.core.management.base import BaseCommand
from django.db import transaction

from reference.models import Country, Subdivision, City
from airport.models import Airport


class Command(BaseCommand):
    help = "Imports airports from OurAirports airports.csv"

    BASE_DIR = Path(__file__).resolve().parents[3]
    AIRPORTS_FILE = BASE_DIR / "data" / "ourairports" / "airports.csv"

    def handle(self, *args, **options):

        self.unmatched_cities = set()

        with transaction.atomic():
            self.stdout.write(self.style.SUCCESS("Starting Airports import..."))

            self.load_country_cache()
            self.load_subdivision_cache()
            self.load_city_cache()

            self.stdout.write(f"Check country cache: {len(self.country_cache)}")
            self.stdout.write(f"Check subdivision cache: {len(self.subdivision_cache)}")
            self.stdout.write(f"Check city cache: {len(self.city_cache)}")
            created_count = 0
            skipped_count = 0
            for i, row in enumerate(self.load_rows(), start=1):
                airport = self.transform_row(row)

                if airport is None:
                    skipped_count += 1
                    continue

                created = self.import_airport(airport)

                if created:
                    created_count += 1

                if i % 1000 == 0:
                    self.stdout.write(f"Processed {i:,} airports...")

            self.stdout.write(
                self.style.WARNING(
                    f"Unmatched municipalities: {len(self.unmatched_cities)}"
                )
            )
            self.stdout.write(
                self.style.SUCCESS(
                    f"Processed {i:,} airports. Created {created_count:,} new airports."
                )
            )
            self.stdout.write(
                self.style.WARNING(
                    f"Skipped {skipped_count:,} airports with unknown country codes."
                )
            )
            with open(
                self.BASE_DIR / "data" / "unmatched_municipalities.csv",
                "w",
                newline="",
                encoding="utf-8",
            ) as f:
                writer = csv.writer(f)
                writer.writerow(["municipality", "country", "subdivision"])

                for municipality, country, subdivision in sorted(self.unmatched_cities):
                    writer.writerow([municipality, country, subdivision])
                print("write complete")

    def load_country_cache(self) -> None:
        self.country_cache = {
            country.iso2: country for country in Country.objects.all()
        }

        self.stdout.write(
            f"Country cache loaded with {len(self.country_cache)} entries."
        )

    def load_subdivision_cache(self) -> None:
        self.subdivision_cache = {
            (sub.country.iso2, sub.code): sub
            for sub in Subdivision.objects.select_related("country")
        }
        self.stdout.write(
            "Subdivision cache loaded with {} entries.".format(
                len(self.subdivision_cache)
            )
        )

    def load_city_cache(self) -> None:
        self.city_cache = {}

        for city in City.objects.select_related("country", "subdivision"):
            if city.subdivision is None:
                continue

            self.city_cache[
                (city.country.iso2, city.subdivision.code, city.name.lower())
            ] = city

            if city.ascii_name:
                self.city_cache[
                    (city.country.iso2, city.subdivision.code, city.ascii_name.lower())
                ] = city

        self.stdout.write(f"City cache loaded with {len(self.city_cache)} entries.")

    def load_rows(self) -> Iterator[dict[str, str]]:
        with open(
            self.AIRPORTS_FILE,
            encoding="utf-8",
            newline="",
        ) as file:
            reader = csv.DictReader((line for line in file if not line.startswith("#")))

            yield from reader

    def normalize_municipality(self, municipality: str) -> str:
        if not municipality:
            return ""

        municipality = municipality.strip()
        municipality = municipality.split(",", 1)[0]
        municipality = municipality.split("(", 1)[0]

        return municipality.strip()

    def transform_row(
        self,
        row: dict[str, str],
    ) -> dict[str, object] | None:

        country_iso2 = row["iso_country"]
        iso_region = row["iso_region"]

        country = self.country_cache.get(country_iso2)

        if country is None:
            return None

        subdivision = None
        city = None

        if iso_region and "-" in iso_region:
            # Normalize municipality names so they match GeoNames city names.
            municipality = self.normalize_municipality(row["municipality"])

            _, admin1_code = iso_region.split("-", maxsplit=1)
            subdivision = self.subdivision_cache.get((country_iso2, admin1_code))

            if municipality and subdivision:
                city = self.city_cache.get(
                    (
                        country_iso2,
                        subdivision.code,
                        municipality.lower(),
                    )
                )

            if municipality and subdivision and city is None:
                self.unmatched_cities.add(
                    (
                        municipality,
                        country_iso2,
                        subdivision.code,
                    )
                )
        return {
            "ourairports_id": int(row["id"]),
            "ident": row["ident"],
            "iata_code": row["iata_code"] or None,
            "gps_code": row["gps_code"] or None,
            "name": row["name"],
            "country": country,
            "subdivision": subdivision,
            "city": city,
            "latitude": (Decimal(row["latitude_deg"]) if row["latitude_deg"] else None),
            "longitude": (
                Decimal(row["longitude_deg"]) if row["longitude_deg"] else None
            ),
            "elevation_in_feet": (
                int(row["elevation_ft"]) if row["elevation_ft"] else None
            ),
            "airport_type": row["type"],
            "scheduled_service": (row["scheduled_service"].lower() == "yes"),
            "wikipedia_url": row["wikipedia_link"] or None,
            "home_url": row["home_link"] or None,
        }

    def import_airport(
        self,
        airport_data: dict[str, object],
    ) -> bool:

        _, created = Airport.objects.update_or_create(
            ourairports_id=airport_data["ourairports_id"],
            defaults=airport_data,
        )

        return created
