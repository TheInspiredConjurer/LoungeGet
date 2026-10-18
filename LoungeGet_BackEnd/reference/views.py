from django.db.models import Q
from django.views.decorators.cache import cache_page
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from reference.models import Country, City, Subdivision
from .serializers import CountrySerializer, SubdivisionSerializer, CitySerializer
from rest_framework.response import Response
from rest_framework import status
import logging
logger = logging.getLogger(__name__)
# Create your views here.


@api_view(["GET"])
@permission_classes([AllowAny])
@cache_page(60 * 60 * 24 * 365, key_prefix="countries_list")
def GetCountriesList(request):
    try:
        data = Country.objects.all().order_by("name")
        serializer = CountrySerializer(data, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        logger.error(f"Error fetching countries: {e}")
        return Response(
            {"error": "Internal Server Error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


@api_view(["GET"])
@permission_classes([AllowAny])
@cache_page(60 * 60 * 24 * 365, key_prefix="subdivisions_list")
def GetSubdivisionsList(request, country_id):
    try:
        data = Subdivision.objects.filter(country__geoname_id=country_id)
        serializer = SubdivisionSerializer(data, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        logger.error(f"Error fetching subdivisions: {e}")
        return Response(
            {"error": "Internal Server Error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


@api_view(["GET"])
@permission_classes([AllowAny])
@cache_page(60 * 60 * 24 * 365, key_prefix="cities_list")
def GetCitiesList(request, subdivision_id):
    try:
        data = City.objects.filter(subdivision__geoname_id=subdivision_id)
        serializer = CitySerializer(data, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        logger.error(f"Error fetching cities: {e}")
        return Response(
            {"error": "Internal Server Error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


@api_view(["GET"])
@permission_classes([AllowAny])
@cache_page(60 * 60 * 24 * 365, key_prefix="subdivisions_and_cities_together_list")
def GetCombinedSubdivisionsAndCitiesList(request, country_id):
    try:
        subdivision_data = Subdivision.objects.filter(country__geoname_id=country_id)
        city_data = City.objects.filter(
            country__geoname_id=country_id,
            subdivision__geoname_id=None,
        )
        subdivision_serializer = SubdivisionSerializer(subdivision_data, many=True)
        city_serializer = CitySerializer(city_data, many=True)
        return Response(data={"subdivisions": subdivision_serializer.data, "cities_without_subdivisions": city_serializer.data}, status=status.HTTP_200_OK)
    except Exception as e:
        logger.error(f"Error fetching relevant data: {e}")
        return Response(
            {"error": "Internal Server Error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
