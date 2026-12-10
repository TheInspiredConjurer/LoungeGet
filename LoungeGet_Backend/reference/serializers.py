from rest_framework import serializers
from .models import Country, Subdivision, City

class CountrySerializer(serializers.ModelSerializer):

    class Meta:
        model = Country
        fields = ["country_id", "name"]
        read_only_fields = fields


class SubdivisionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Subdivision
        fields = ["subdivision_id", "name"]
        read_only_fields = fields


class CitySerializer(serializers.ModelSerializer):

    class Meta:
        model = City    
        fields = ["city_id", "name"]
        read_only_fields = fields


class CountryListSerializer(serializers.ModelSerializer):
    subdivision_count = serializers.IntegerField()
    city_count = serializers.IntegerField()
    class Meta:
        model = Country
        fields = [
            "country_id",
            "geoname_id",
            "name",
            "iso2",
            "iso3",
            "iso_numeric",
            "capital",
            "continent",
            "area_sq_km",
            "population",
            "tld",
            "currency_code",
            "currency_name",
            "phone_prefix",
            "languages",
            "neighbours",
            "subdivision_count",
            "city_count",
        ]
        read_only_fields = fields


class CountryCreateOrUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Country
        fields = [
            "country_id",
            "geoname_id",
            "name",
            "iso2",
            "iso3",
            "iso_numeric",
            "capital",
            "continent",
            "area_sq_km",
            "population",
            "tld",
            "currency_code",
            "currency_name",
            "phone_prefix",
            "languages",
            "neighbours",
        ]
        read_only_fields = ["country_id"]


class SubdivisionListSerializer(serializers.ModelSerializer):
    cities_count = serializers.IntegerField()
    country = serializers.CharField(source='country.name')
    class Meta:
        model = Subdivision
        fields = [
            "subdivision_id",
            "geoname_id",
            "country",
            "cities_count",
            "name",
            "code",
            "ascii_name",
        ]
        read_only_fields = fields


class SubdivisionCreateOrUpdateSerializer(serializers.ModelSerializer):
    # country = CountrySerializer(read_only=True)
    # cities = CitySerializer(many=True, read_only=True)
    class Meta:
        model = Subdivision
        fields = [
            "subdivision_id",
            "geoname_id",
            "name",
            "code",
            "ascii_name",
            "country",
            "cities"
        ]
        read_only_fields = ["subdivision_id"]
