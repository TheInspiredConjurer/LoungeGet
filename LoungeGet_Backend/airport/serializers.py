from rest_framework.serializers import ModelSerializer, SlugRelatedField
from .models import Airport, AirportImage
from reference.models import Country, Subdivision, City
from reference.serializers import (
    CountrySerializer,
    SubdivisionSerializer,
    CitySerializer,
)

class AirportImageSerializer(ModelSerializer):
    class Meta:
        model = AirportImage
        fields = '__all__'


class AirportSerializer(ModelSerializer):
    images = AirportImageSerializer(
        many=True,
        required=False
    )

    country = CountrySerializer()
    subdivision = SubdivisionSerializer()
    city = CitySerializer()

    class Meta:
        model = Airport
        fields = '__all__'


class AirportListSerializer(ModelSerializer):
    country = CountrySerializer()
    subdivision = SubdivisionSerializer()
    city = CitySerializer()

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
            "longitude",
        ]
        read_only_fields = fields
