from rest_framework import filters
from django.db.models import Q


class LoungegetFilterBackend(filters.BaseFilterBackend):

    def get_allowed_sort_fields_for_viewset_type(self, viewset_name):
        AIRPORT_ALLOWED_SORT_FIELDS = {
            "airport_id",
            "name",
            "iata_code",
            "scheduled_service",
        }

        TERMINAL_ALLOWED_SORT_FIELDS = {
            "terminal_id",
            "name",
            "terminal_code",
            "operating_hours",
        }

        COUNTRIES_ALLOWED_SORT_FIELDS = {
            "country_id",
            "geoname_id",
            "name",
        }

        AUDITLOG_ALLOWED_SORT_FIELDS = {
            "auditlog_id",
            "entity_type",
            "action_type",
        }

        SORT_FIELD_DICTIONARY = {
            "airports": AIRPORT_ALLOWED_SORT_FIELDS,
            "terminals": TERMINAL_ALLOWED_SORT_FIELDS,
            "countries": COUNTRIES_ALLOWED_SORT_FIELDS,
            "auditlogs": AUDITLOG_ALLOWED_SORT_FIELDS,
        }

        return SORT_FIELD_DICTIONARY[viewset_name]

    def filter_queryset(self, request, queryset, view):
        if len(request.query_params) != 0:
            searchParams = request.query_params
            if "q" in searchParams:
                q = str(searchParams.get("q"))
                if view.basename == "airports":
                    queryset = queryset.filter(
                        Q(iata_code__iexact=q) | Q(name__icontains=q)
                    )

                elif view.basename == "countries":
                    queryset = queryset.filter(
                        Q(geoname_id__iexact=q) | Q(name__icontains=q)
                    )

                elif view.basename == "auditlog":
                    queryset = queryset.filter(
                        Q(action_type__iexact=q) | Q(entity_type__iexact=q)
                    )

            sorting = request.query_params.get("sort")

            if sorting:
                descending = sorting.startswith("-")
                field = sorting[1:] if descending else sorting

                ALLOWED_SORT_FIELDS = self.get_allowed_sort_fields_for_viewset_type(
                    view.basename
                )

                if field in ALLOWED_SORT_FIELDS:
                    queryset = queryset.order_by(f"-{field}" if descending else field)

            else:
                queryset = queryset.order_by("pk")
        return queryset
