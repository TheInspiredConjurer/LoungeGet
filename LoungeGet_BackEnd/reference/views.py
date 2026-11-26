from django.db.models import Prefetch, Count, Q
from django.db import transaction
from django.views.decorators.cache import cache_page
from django.core.cache import cache
from django.conf import settings
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from .models import Country, City, Subdivision
from .serializers import (
    CountrySerializer,
    SubdivisionSerializer,
    CitySerializer,
    CountryListSerializer,
    CountryCreateOrUpdateSerializer,
)
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet


@api_view(["GET"])
@permission_classes([AllowAny])
def GetCountriesList(request):
    COUNTRY_LIST_CACHE_KEY = "reference:countries"
    try:
        country_cached_data = cache.get(COUNTRY_LIST_CACHE_KEY)
        if country_cached_data is not None:
            return Response(data=country_cached_data, status=status.HTTP_200_OK)

        else:
            data = Country.objects.all().order_by("name")
            serializer = CountrySerializer(data, many=True)
            cache.set(
                COUNTRY_LIST_CACHE_KEY,
                serializer.data,
                settings.REFERENCE_DATA_CACHE_TTL,
            )
            return Response(data=serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response(
            {"error": "Internal Server Error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


@api_view(["GET"])
@permission_classes([AllowAny])
def GetSubdivisionsList(request, country_geoname_id):
    SUBDIVISIONS_LIST_CACHE_KEY = f"reference:subdivisions:{country_geoname_id}"
    try:
        subdivision_cached_data = cache.get(SUBDIVISIONS_LIST_CACHE_KEY)
        if subdivision_cached_data is not None:
            return Response(data=subdivision_cached_data, status=status.HTTP_200_OK)

        else:
            data = Subdivision.objects.filter(country__geoname_id=country_geoname_id)
            serializer = SubdivisionSerializer(data, many=True)
            cache.set(
                SUBDIVISIONS_LIST_CACHE_KEY,
                serializer.data,
                settings.REFERENCE_DATA_CACHE_TTL,
            )
            return Response(data=serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response(
            {"error": "Internal Server Error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


@api_view(["GET"])
@permission_classes([AllowAny])
def GetCitiesList(request, subdivision_geoname_id):
    CITIES_LIST_CACHE_KEY = f"reference:cities:{subdivision_geoname_id}"
    try:
        cities_cached_data = cache.get(CITIES_LIST_CACHE_KEY)
        if cities_cached_data is not None:
            return Response(data=cities_cached_data, status=status.HTTP_200_OK)

        else:
            data = City.objects.filter(subdivision__geoname_id=subdivision_geoname_id)
            serializer = CitySerializer(data, many=True)
            cache.set(
                CITIES_LIST_CACHE_KEY,
                serializer.data,
                settings.REFERENCE_DATA_CACHE_TTL,
            )
            return Response(data=serializer.data, status=status.HTTP_200_OK)
    except Exception as e:
        return Response(
            {"error": "Internal Server Error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


@api_view(["GET"])
@permission_classes([AllowAny])
def GetCombinedSubdivisionsAndCitiesList(request, country_geoname_id):
    COMBINED_SUBDIVISIONS_AND_CITIES_LIST_CACHE_KEY = (
        f"reference:locations:{country_geoname_id}"
    )
    try:
        combined_subdivisions_and_cities_cached_data = cache.get(
            COMBINED_SUBDIVISIONS_AND_CITIES_LIST_CACHE_KEY
        )
        if combined_subdivisions_and_cities_cached_data is not None:
            return Response(
                data=combined_subdivisions_and_cities_cached_data,
                status=status.HTTP_200_OK,
            )
        else:
            subdivision_data = Subdivision.objects.filter(
                country__geoname_id=country_geoname_id
            )
            city_data = City.objects.filter(
                country__geoname_id=country_geoname_id,
                subdivision__geoname_id=None,
            )
            subdivision_serializer = SubdivisionSerializer(subdivision_data, many=True)
            city_serializer = CitySerializer(city_data, many=True)
            data = {
                "subdivisions": subdivision_serializer.data,
                "cities_without_subdivisions": city_serializer.data,
            }
            cache.set(
                COMBINED_SUBDIVISIONS_AND_CITIES_LIST_CACHE_KEY,
                data,
                settings.REFERENCE_DATA_CACHE_TTL,
            )
            return Response(
                data=data,
                status=status.HTTP_200_OK,
            )
    except Exception as e:
        return Response(
            {"error": "Internal Server Error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


class CountryViewSet(ModelViewSet):

    ordering_fields = [
        "geoname_id",
        "name",
    ]

    def get_serializer_class(self):
        print("Inside get serializer class")
        print("Action: ", self.action)
        if self.action == "list":
            return CountryListSerializer
        else:
            return CountryCreateOrUpdateSerializer

    def get_queryset(self):
        if self.action == "list":
            queryset = Country.objects.annotate(
                subdivision_count=Count("subdivisions", distinct=True),
                city_count=Count("cities", distinct=True),
            ).order_by("pk")
        else:
            queryset = Country.objects.all()
        return queryset

    def perform_create(self, serializer):
        # TODO: Need to eventually wrap this in a transaction so we can store in log model when new country is created
        COUNTRY_LIST_CACHE_KEY = "reference:countries"
        serializer.save()
        # Ensure the old cached country data is invalidated only if the new country ia successfully added to the database
        transaction.on_commit(lambda: cache.delete(COUNTRY_LIST_CACHE_KEY))

    def perform_update(self, serializer):
        # TODO: Need to eventually wrap this in a transaction so we can store in log model when new country is created
        COUNTRY_LIST_CACHE_KEY = "reference:countries"
        serializer.save()
        # Ensure the old cached country data is invalidated only if the new country ia successfully added to the database
        transaction.on_commit(lambda: cache.delete(COUNTRY_LIST_CACHE_KEY))

    # def get_object(self):
    #     print("inside get_object method")
    #     print("self inside get_object method: ", self.__dict__)
    #     # print("queryset: ", self.get_queryset())

    # def list(self, request, *args, **kwargs):
    #     queryset = self.filter_queryset(self.get_queryset())

    #     print("ViewSet:", self.__class__.__name__)
    #     print("Queryset ordered:", queryset.ordered)
    #     print("Query:", queryset.query)

    #     return super().list(request, *args, **kwargs)

    # def create(self, request, *args, **kwargs):
    #     serializer = self.get_serializer(data=request.data)
    #     serializer.is_valid(raise_exception=True)
    #     NewAirport = serializer.save()
    #     print(request.FILES.getlist("images"))
    #     images = request.FILES.getlist("images")

    #     AirportImage.objects.bulk_create(
    #         [
    #             AirportImage(
    #                 airport=NewAirport,
    #                 image=image,
    #                 airport_image_order=index,
    #                 airport_image_alt_text=image.name.replace(" ", "_")
    #                 .replace("-", "_")
    #                 .strip(),
    #             )
    #             for index, image in enumerate(images, start=1)
    #         ]
    #     )

    #     return Response(
    #         serializer.data,
    #         status=status.HTTP_201_CREATED,
    #     )

    # def list(self, request, *args, **kwargs):
    #     print("Inside list method")
    #     ALLOWED_SORT_FIELDS = {
    #         "geoname_id",
    #         "name",
    #     }

    #     qs = self.get_queryset()
    #     if len(request.query_params) != 0:
    #         searchParams = request.query_params
    #         if "q" in searchParams:
    #             q = str(searchParams.get("q"))
    #             if q.isalpha():
    #                 qs = qs.filter(name__icontains=q)
    #             else:
    #                 qs = qs.filter(geoname_id__iexact=q)

    #         sorting = request.query_params.get("sort")

    #         if sorting:
    #             descending = sorting.startswith("-")
    #             field = sorting[1:] if descending else sorting

    #             if field in ALLOWED_SORT_FIELDS:
    #                 qs = qs.order_by(f"-{field}" if descending else field)

    #     paginator = self.pagination_class
    #     paginator_instance = paginator()
    #     print("paginator: ", paginator_instance)
    #     page_objects = paginator_instance.paginate_queryset(
    #         queryset=qs, request=request
    #     )
    #     srlzr = self.get_serializer(page_objects, many=True)
    #     return paginator_instance.get_paginated_response(data=srlzr.data)
