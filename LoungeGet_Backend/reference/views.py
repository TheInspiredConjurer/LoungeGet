from django.db.models import Prefetch, Count, Q, OuterRef, Subquery, IntegerField
from django.db.models.functions import Coalesce
from django.db import transaction
from django.views.decorators.cache import cache_page
from django.core.cache import cache
from django.conf import settings
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.permissions import AllowAny
from .models import Country, City, Subdivision
from .serializers import (
    CountrySerializer,
    SubdivisionSerializer,
    CitySerializer,
    CountryListSerializer,
    CountryCreateOrUpdateSerializer,
    SubdivisionListSerializer,
    SubdivisionCreateOrUpdateSerializer
)
from rest_framework.response import Response
from rest_framework import status, viewsets
from utils.auditlogger import createLog

COUNTRY_LIST_CACHE_KEY = "reference:countries"
SUBDIVISION_LIST_CACHE_KEY = "reference:subdivisions"
CITY_LIST_CACHE_KEY = "reference:cities"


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

    def get_serializer_class(self):
        print("Inside get serializer class")
        print("Action: ", self.action)
        if self.action == "list":
            return CountryListSerializer
        else:
            return CountryCreateOrUpdateSerializer

    def get_queryset(self):
        print("Inside get queryset method")
        COUNTRY_LIST_CACHE_KEY_WITH_NUMBER_OF_DIVISIONS_AND_SUBDIVISIONS = (
            "reference:countries-with-number-of-subdivisions-and-cities"
        )
        if self.action == "list":
            countries_list_cached_data_for_admin_listing_page = cache.get(
                COUNTRY_LIST_CACHE_KEY_WITH_NUMBER_OF_DIVISIONS_AND_SUBDIVISIONS
            )
            # if countries_list_cached_data_for_admin_listing_page is not None:
            #     print("cache hit!")
            #     return countries_list_cached_data_for_admin_listing_page
            # else:
            #     print("cache miss!")
            # WAY TOO MUCH PROCESSING, JUST TO RETURN COUNTS. NEED TO OPTIMIZE THIS QUERY
            # queryset = Country.objects.annotate(
            #     subdivision_count=Count("subdivisions", distinct=True),
            #     city_count=Count("cities", distinct=True),
            # ).order_by("pk")
            # print(queryset.explain(verbose=True, analyze=True))

            # OPTIMIZED QUERY => Calculate subdivision counts and city counts separately, then simply add them to Country info
            subdivision_counts = (
                Subdivision.objects.filter(country_id=OuterRef("pk"))
                .values("country_id")
                .annotate(total=Count("pk"))
                .values("total")
            )

            city_counts = (
                City.objects.filter(country_id=OuterRef("pk"))
                .values("country_id")
                .annotate(total=Count("pk"))
                .values("total")
            )

            queryset = Country.objects.annotate(
                subdivision_count=Coalesce(
                    Subquery(subdivision_counts, output_field=IntegerField()),
                    0,
                ),
                city_count=Coalesce(
                    Subquery(city_counts, output_field=IntegerField()),
                    0,
                ),
            ).order_by("pk")
            print(queryset.explain(verbose=True, analyze=True))
            cache.set(
                COUNTRY_LIST_CACHE_KEY_WITH_NUMBER_OF_DIVISIONS_AND_SUBDIVISIONS,
                queryset,
                settings.REFERENCE_DATA_CACHE_TTL,
            )
        else:
            country_cached_data = cache.get(COUNTRY_LIST_CACHE_KEY)
            if country_cached_data is not None:
                return country_cached_data
            else:
                queryset = Country.objects.all()
                cache.set(
                    COUNTRY_LIST_CACHE_KEY,
                    queryset,
                    settings.REFERENCE_DATA_CACHE_TTL,
                )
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
            transaction.on_commit(lambda: cache.delete(COUNTRY_LIST_CACHE_KEY))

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
                        "entity_type": "COUNTRY",
                        "entity_id": instance.pk,
                        "actor": "USER",
                        "action_type": "UPDATED",
                        "actor_email": None,
                        "changes": changes,
                    }
                )

        # Ensure the old cached country data is invalidated only if the updated country data is successfully added to the database
        transaction.on_commit(lambda: cache.delete(COUNTRY_LIST_CACHE_KEY))

    def perform_destroy(self, instance):
        print("inside perform delete method")
        print("instance: ", instance)
        COUNTRY_LIST_CACHE_KEY = "reference:countries"
        with transaction.atomic():

            instance.delete()

            createLog(
                {
                    "entity_type": "COUNTRY",
                    "entity_id": instance.pk,
                    "actor": "USER",
                    "action_type": "DELETED",
                    "actor_email": self.request.user.email,
                    "changes": {
                        "country": {
                            "old": instance.name,
                            "new": None,
                        }
                    },
                }
            )

        # Ensure the old cached country data is invalidated only if the updated country data is successfully added to the database
        transaction.on_commit(lambda: cache.delete(COUNTRY_LIST_CACHE_KEY))

    @action(
        detail=False,
        methods=["get"],
        permission_classes=[AllowAny],
        url_path="countrieslist",
        url_name="get_country_list",
    )
    def GetNonPaginatedCountriesList(self, request):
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

    @action(
        detail=False,
        methods=["get"],
        permission_classes=[AllowAny],
        url_path=r"subdivisionsforcountry/(?P<country_id>\d+)",
        url_name="get_subdivisions_list",
    )
    def GetSubdivisionsList(self, request, country_id):

        SUBDIVISIONS_LIST_CACHE_KEY_FOR_PARTICULAR_COUNTRY = f"reference:subdivisions:{country_id}"

        try:
            subdivision_cached_data = cache.get(SUBDIVISIONS_LIST_CACHE_KEY_FOR_PARTICULAR_COUNTRY)
            if subdivision_cached_data is not None:
                return Response(data=subdivision_cached_data, status=status.HTTP_200_OK)

            else:
                data = Subdivision.objects.filter(country__pk=country_id)
                serializer = SubdivisionSerializer(data, many=True)
                cache.set(
                    SUBDIVISIONS_LIST_CACHE_KEY_FOR_PARTICULAR_COUNTRY,
                    serializer.data,
                    settings.REFERENCE_DATA_CACHE_TTL,
                )
                return Response(data=serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"error": "Internal Server Error"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class SubdivisionViewSet(viewsets.ModelViewSet):

    def get_serializer_class(self):
        print("Inside get serializer class")
        print("Action: ", self.action)
        if self.action == "list":
            return SubdivisionListSerializer
        else:
            return SubdivisionCreateOrUpdateSerializer

    def get_queryset(self):
        print("Inside get queryset method")
        SUBDIVISION_LIST_CACHE_KEY_WITH_PARENT_COUNTRY_NAME_AND_NUMBER_OF_CITIES = (
            "reference:subdivisions-with-parent-country-name-and-number-of-cities"
        )
        if self.action == "list":
            subdivision_list_cached_data_for_admin_listing_page = cache.get(
                SUBDIVISION_LIST_CACHE_KEY_WITH_PARENT_COUNTRY_NAME_AND_NUMBER_OF_CITIES
            )
            if subdivision_list_cached_data_for_admin_listing_page is not None:
                print("cache hit!")
                return subdivision_list_cached_data_for_admin_listing_page
            else:
                # Original query
                # print("Not Coalescing city count")
                # queryset = Subdivision.objects.select_related('country').annotate(cities_count=Count("cities"))
                # print("analysis: ", queryset.explain(analyze=True, buffers=True))

                # optimization using subqueries
                # print("Coalescing city count")

                # cities_count = (
                #     City.objects.filter(subdivision_id=OuterRef("pk"))
                #     .order_by()
                #     .values("subdivision_id")
                #     .annotate(total=Count("pk"))
                #     .values("total")
                # )

                # queryset = (
                #     Subdivision.objects.select_related("country")
                #     .annotate(
                #         cities_count=Coalesce(
                #             Subquery(cities_count, output_field=IntegerField()),
                #             0,
                #         )
                #     )
                #     .order_by("pk")
                # )
                # print("analysis: ", queryset.explain(analyze=True, buffers=True))

                # cache.set(
                #     SUBDIVISION_LIST_CACHE_KEY_WITH_PARENT_COUNTRY_NAME_AND_NUMBER_OF_CITIES,
                #     queryset,
                #     settings.REFERENCE_DATA_CACHE_TTL,
                # )

                # print("Version 3 with annotating entire count instead of only pk")
                cities_count = (
                    City.objects.filter(subdivision_id=OuterRef("pk"))
                    .order_by()
                    .values("subdivision_id")
                    .annotate(total=Count("*"))
                    .values("total")
                )
                queryset = (
                    Subdivision.objects.select_related("country")
                    .annotate(
                        cities_count=Coalesce(
                            Subquery(cities_count, output_field=IntegerField()),
                            0,
                        )
                    )
                    .order_by("pk")
                )
                # print("analysis: ", queryset.explain(analyze=True, buffers=True))
        else:
            subdivision_cached_data = cache.get(SUBDIVISION_LIST_CACHE_KEY)
            if subdivision_cached_data is not None:
                return subdivision_cached_data
            else:
                queryset = Subdivision.objects.all()
                cache.set(
                    SUBDIVISION_LIST_CACHE_KEY,
                    queryset,
                    settings.REFERENCE_DATA_CACHE_TTL,
                )
        return queryset

    def perform_create(self, serializer):
        print(serializer.validated_data)
        # with transaction.atomic():
        #     instance = serializer.save()
        #     createLog(
        #         {
        #             "entity_type": "SUBDIVISION",
        #             "entity_id": instance.pk,
        #             "actor": "USER",
        #             "action_type": "CREATED",
        #             "actor_email": self.request.user.email,
        #             "changes": {
        #                 "country": {
        #                     "old": None,
        #                     "new": instance.name,
        #                 }
        #             },
        #         }
        #     )
        #     # Ensure the old cached country data is invalidated only if the new country ia successfully added to the database
        #     transaction.on_commit(lambda: cache.delete(COUNTRY_LIST_CACHE_KEY))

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
                        "entity_type": "SUBDIVISION",
                        "entity_id": instance.pk,
                        "actor": "USER",
                        "action_type": "UPDATED",
                        "actor_email": None,
                        "changes": changes,
                    }
                )

        # Ensure the old cached country data is invalidated only if the updated country data is successfully added to the database
        transaction.on_commit(lambda: cache.delete(COUNTRY_LIST_CACHE_KEY))

    def perform_destroy(self, instance):
        print("inside perform delete method")
        print("instance: ", instance)
        COUNTRY_LIST_CACHE_KEY = "reference:countries"
        with transaction.atomic():

            instance.delete()

            createLog(
                {
                    "entity_type": "COUNTRY",
                    "entity_id": instance.pk,
                    "actor": "USER",
                    "action_type": "DELETED",
                    "actor_email": self.request.user.email,
                    "changes": {
                        "country": {
                            "old": instance.name,
                            "new": None,
                        }
                    },
                }
            )

        # Ensure the old cached country data is invalidated only if the updated country data is successfully added to the database
        transaction.on_commit(lambda: cache.delete(COUNTRY_LIST_CACHE_KEY))

    @action(
        detail=False,
        methods=["get"],
        permission_classes=[AllowAny],
        url_path=r"citiesforsubdivision/(?P<subdivision_id>\d+)",
        url_name="get_cities_list",
    )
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
