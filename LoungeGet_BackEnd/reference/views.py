from django.db.models import Prefetch, Count, Q
from django.views.decorators.cache import cache_page
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from .models import Country, City, Subdivision
from .serializers import (
    CountrySerializer,
    SubdivisionSerializer,
    CitySerializer,
    CountryListSerializer,
)
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet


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
        return Response(
            data={
                "subdivisions": subdivision_serializer.data,
                "cities_without_subdivisions": city_serializer.data,
            },
            status=status.HTTP_200_OK,
        )
    except Exception as e:
        logger.error(f"Error fetching relevant data: {e}")
        return Response(
            {"error": "Internal Server Error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


class CountryViewSet(ModelViewSet):

    def get_serializer_class(self):
        return CountryListSerializer

    def get_queryset(self):
        queryset = Country.objects.annotate(
            subdivision_count=Count("subdivisions", distinct=True),
            city_count=Count("cities", distinct=True),
        )
        return queryset

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        NewAirport = serializer.save()
        print(request.FILES.getlist("images"))
        images = request.FILES.getlist("images")

        AirportImage.objects.bulk_create(
            [
                AirportImage(
                    airport=NewAirport,
                    image=image,
                    airport_image_order=index,
                    airport_image_alt_text=image.name.replace(" ", "_")
                    .replace("-", "_")
                    .strip(),
                )
                for index, image in enumerate(images, start=1)
            ]
        )

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )

    def list(self, request, *args, **kwargs):
        print("Inside list method")
        ALLOWED_SORT_FIELDS = {
            "geoname_id",
            "name",
        }

        qs = self.get_queryset()
        if len(request.query_params) != 0:
            searchParams = request.query_params
            if "q" in searchParams:
                q = str(searchParams.get("q"))
                if q.isalpha():
                    qs = qs.filter(name__icontains=q)
                else:
                    qs = qs.filter(geoname_id__iexact=q)

            sorting = request.query_params.get("sort")

            if sorting:
                descending = sorting.startswith("-")
                field = sorting[1:] if descending else sorting

                if field in ALLOWED_SORT_FIELDS:
                    qs = qs.order_by(f"-{field}" if descending else field)

        paginator = self.pagination_class
        paginator_instance = paginator()
        print("paginator: ", paginator_instance)
        page_objects = paginator_instance.paginate_queryset(
            queryset=qs, request=request
        )
        srlzr = self.get_serializer(page_objects, many=True)
        return paginator_instance.get_paginated_response(data=srlzr.data)
