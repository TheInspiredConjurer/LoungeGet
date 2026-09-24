from rest_framework.serializers import ModelSerializer
from .models import Airport
from reference.serializers import (
    CountrySerializer,
    SubdivisionSerializer,
    CitySerializer,
)


class AirportSerializer(ModelSerializer):

    class Meta:
        model = Airport
        fields = '__all__'




class AdvancedAirportSearchSerializer(ModelSerializer):
    country = CountrySerializer(read_only=True)
    subdivision = CountrySerializer(read_only=True)
    city = CitySerializer(read_only=True)

    class Meta:
        model = Airport
        fields = [
            "airport_id",
            "ourairports_id",
            "ident",
            "iata_code",
            "gps_code",
            "name",
            "country",
            "subdivision",
            "city",
            "elevation_in_feet",
            "airport_type",
            "scheduled_service",
            "wikipedia_url",
            "home_url",
            "latitude",
            "longitude"
        ]
