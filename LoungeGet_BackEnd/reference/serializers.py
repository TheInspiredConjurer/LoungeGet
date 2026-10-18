from rest_framework.serializers import ModelSerializer
from .models import Country, Subdivision, City

class CountrySerializer(ModelSerializer):

    class Meta:
        model = Country
        fields = ["geoname_id", "name"]
        read_only_fields = fields


class SubdivisionSerializer(ModelSerializer):

    class Meta:
        model = Subdivision
        fields = ["geoname_id", "name"]
        read_only_fields = fields


class CitySerializer(ModelSerializer):

    class Meta:
        model = City    
        fields = ["geoname_id", "name"]
        read_only_fields = fields

