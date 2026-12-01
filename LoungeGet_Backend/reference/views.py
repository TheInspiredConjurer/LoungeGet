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
from rest_framework import status, viewsets
from utils.auditlogger import createLog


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
def GetSubdivisionsList(request, country_id):
    SUBDIVISIONS_LIST_CACHE_KEY = f"reference:subdivisions:{country_id}"
    try:
        subdivision_cached_data = cache.get(SUBDIVISIONS_LIST_CACHE_KEY)
        if subdivision_cached_data is not None:
            return Response(data=subdivision_cached_data, status=status.HTTP_200_OK)

        else:
            data = Subdivision.objects.filter(country__pk=country_id)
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
def GetCitiesList(request, subdivision_id):
    CITIES_LIST_CACHE_KEY = f"reference:cities:{subdivision_id}"
    try:
        cities_cached_data = cache.get(CITIES_LIST_CACHE_KEY)
        if cities_cached_data is not None:
            return Response(data=cities_cached_data, status=status.HTTP_200_OK)

        else:
            data = City.objects.filter(subdivision__pk=subdivision_id)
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
def GetCombinedSubdivisionsAndCitiesList(request, country_id):
    COMBINED_SUBDIVISIONS_AND_CITIES_LIST_CACHE_KEY = (
        f"reference:locations:{country_id}"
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
            subdivision_data = Subdivision.objects.filter(country__pk=country_id)
            city_data = City.objects.filter(
                country__pk=country_id,
                subdivision__pk=None,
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


class CountryViewSet(viewsets.ModelViewSet):

    COUNTRY_LIST_CACHE_KEY = "reference:countries"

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
        print("Inside get queryset method")
        if self.action == "list":
            queryset = Country.objects.annotate(
                subdivision_count=Count("subdivisions", distinct=True),
                city_count=Count("cities", distinct=True),
            ).order_by("pk")
        else:
            queryset = Country.objects.all()
        return queryset

    def perform_create(self, serializer):
        with transaction.atomic():
            instance = serializer.save()
            createLog(
                {
                    "entity_type": "COUNTRY",
                    "entity_id": instance.pk,
                    "actor": "USER",
                    "action_type": "CREATED",
                    "actor_email": self.request.user.email,
                    "changes": {
                        "country": {
                            "old": None,
                            "new": instance.name,
                        }
                    },
                }
            )
            # Ensure the old cached country data is invalidated only if the new country ia successfully added to the database
            transaction.on_commit(lambda: cache.delete(self.COUNTRY_LIST_CACHE_KEY))

    def perform_update(self, serializer):
        print("inside perform update method")
        COUNTRY_LIST_CACHE_KEY = "reference:countries"
        with transaction.atomic():
            instance = self.get_object()
            changes = {}

            for attr, new_value in serializer.validated_data.items():

                old_value = getattr(instance, attr)

                # Store only fields whose values have actually changed
                if old_value != new_value:
                    changes[attr] = {"old": str(old_value), "new": str(new_value)}

            serializer.save()

            if bool(changes):
                createLog(
                    {
                        "entity_type": "AIRPORT",
                        "entity_id": instance.pk,
                        "actor": "SYSTEM",
                        "action_type": "UPDATED",
                        "actor_email": None,
                        "changes": changes,
                    }
                )

        # Ensure the old cached country data is invalidated only if the updated country data is successfully added to the database
        transaction.on_commit(lambda: cache.delete(COUNTRY_LIST_CACHE_KEY))

    def perform_destroy(self, instance):
        print("inside perform update method")
        COUNTRY_LIST_CACHE_KEY = "reference:countries"
        with transaction.atomic():
            instance = self.get_object()
            changes = {}

            for attr, new_value in serializer.validated_data.items():

                old_value = getattr(instance, attr)

                # Store only fields whose values have actually changed
                if old_value != new_value:
                    changes[attr] = {"old": str(old_value), "new": str(new_value)}

            serializer.save()

            if bool(changes):
                createLog(
                    {
                        "entity_type": "AIRPORT",
                        "entity_id": instance.pk,
                        "actor": "SYSTEM",
                        "action_type": "UPDATED",
                        "actor_email": None,
                        "changes": changes,
                    }
                )

        # Ensure the old cached country data is invalidated only if the updated country data is successfully added to the database
        transaction.on_commit(lambda: cache.delete(COUNTRY_LIST_CACHE_KEY))
