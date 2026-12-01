from django.core.management.base import BaseCommand
from pathlib import Path
from django.db import transaction
import psycopg2
from django.conf import settings
from utils.auditlogger import createLog
from reference.models import Country, Subdivision, City


class Command(BaseCommand):
    help = (
        "Imports all reference data from data/[country, subdivision, city, airport].sql"
    )

    BASE_DIR = Path(__file__).resolve().parents[3]

    COUNTRY_FILE = BASE_DIR / "data" / "country.sql"
    SUBDIVISION_FILE = BASE_DIR / "data" / "subdivision.sql"
    CITY_FILE = BASE_DIR / "data" / "city.sql"
    AIRPORTS_FILE = BASE_DIR / "data" / "airport.sql"

    def handle(self, *args, **options):
        conn = psycopg2.connect(
            host=settings.DATABASES["default"]["HOST"],
            port=settings.DATABASES["default"]["PORT"],
            user=settings.DATABASES["default"]["USER"],
            password=settings.DATABASES["default"]["PASSWORD"],
            dbname=settings.DATABASES["default"]["NAME"],
        )

        try:
            with conn:
                with conn.cursor() as cur:
                    sql_files = [
                        ("Countries", self.COUNTRY_FILE),
                        ("Subdivisions", self.SUBDIVISION_FILE),
                        ("Cities", self.CITY_FILE),
                        ("Airports", self.AIRPORTS_FILE),
                    ]

                    for name, file_path in sql_files:
                        self.stdout.write(f"Started {name} Import...")

                        with open(file_path, "r", encoding="utf-8") as file:
                            sql_script = file.read()

                        cur.execute(sql_script)
                        self.stdout.write(
                            self.style.SUCCESS(
                                f"{name} SQL script executed successfully!"
                            )
                        )

            createLog(
                {
                    "entity_type": "COUNTRY",
                    "entity_id": None,
                    "actor": "SYSTEM",
                    "action_type": "CREATED",
                    "actor_email": None,
                    "changes": {
                        "countries": {
                            "old": None,
                            "new": Country.objects.count(),
                        }
                    },
                }
            )
            createLog(
                {
                    "entity_type": "SUBDIVISION",
                    "entity_id": None,
                    "actor": "SYSTEM",
                    "action_type": "CREATED",
                    "actor_email": None,
                    "changes": {
                        "subdivisions": {
                            "old": None,
                            "new": Subdivision.objects.count(),
                        }
                    },
                }
            )
            createLog(
                {
                    "entity_type": "CITY",
                    "entity_id": None,
                    "actor": "SYSTEM",
                    "action_type": "CREATED",
                    "actor_email": None,
                    "changes": {
                        "cities": {
                            "old": None,
                            "new": City.objects.count(),
                        }
                    },
                }
            )
            createLog(
                {
                    "entity_type": "AIRPORT",
                    "entity_id": None,
                    "actor": "SYSTEM",
                    "action_type": "CREATED",
                    "actor_email": None,
                    "changes": {
                        "airports": {
                            "old": None,
                            "new": City.objects.count(),
                        }
                    },
                }
            )

        except Exception as e:
            print(f"SQL execution failed: {e}")
            raise

        finally:
            conn.close()
