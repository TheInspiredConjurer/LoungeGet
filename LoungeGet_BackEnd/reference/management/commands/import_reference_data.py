from django.core.management.base import BaseCommand
from pathlib import Path
from django.db import transaction
import psycopg2
from django.conf import settings


class Command(BaseCommand):
    help = "Imports all reference data from data/[country, subdivision, city, airport].sql"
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
                    with open(f"{self.COUNTRY_FILE}", "r", encoding="utf-8") as file:
                        sql_script = file.read()
                    print("Started Countries Import...")
                    cur.execute(sql_script)

                    conn.commit()
                    print("Country SQL script executed successfully!")

                    with open(
                        f"{self.SUBDIVISION_FILE}", "r", encoding="utf-8"
                    ) as file:
                        sql_script = file.read()

                    print("Started Subdivisions Import...")
                    cur.execute(sql_script)

                    conn.commit()
                    print("Subdivision SQL script executed successfully!")

                    with open(f"{self.CITY_FILE}", "r", encoding="utf-8") as file:
                        sql_script = file.read()

                    print("Started Cities Import...")
                    cur.execute(sql_script)

                    conn.commit()
                    print("City SQL script executed successfully!")

                    with open(f"{self.AIRPORTS_FILE}", "r", encoding="utf-8") as file:
                        sql_script = file.read()
                    print("Started Airports Import...")
                    cur.execute(sql_script)

                    conn.commit()
                    print("Airport SQL script executed successfully!")

        except Exception as e:
            print(f"SQL execution failed: {e}")

        finally:
            conn.close()
