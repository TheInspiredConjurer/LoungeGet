from django.db.models import Q
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from .models import Airport, AirportImage
from utils.loungegetpagination import LoungeGetPagination
from .serializers import AirportListSerializer, AirportSerializer
from utils.loungegetfiltersbackend import LoungegetFilterBackend


class AirportViewSet(ModelViewSet):
    queryset = Airport.objects.select_related("country", "subdivision", "city")
    ordering_fields = [
        "airport_id",
        "name",
        "iata_code",
        "scheduled_service",
    ]

    def get_serializer_class(self):
        if self.action == 'list':
            return AirportListSerializer
        else:
            return AirportSerializer

    def perform_create(self, serializer):
        print("Inside perform_create hook\n")
        instance = serializer.save()
        print("instance: ", instance)

        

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
    #     ALLOWED_SORT_FIELDS = {
    #         "airport_id",
    #         "name",
    #         "iata_code",
    #         "scheduled_service",
    #     }

    #     qs = self.get_queryset()
    #     print("filtered queryset: ", self.filter_queryset(qs))
    #     if len(request.query_params) != 0:
    #         searchParams = request.query_params
    #         if "q" in searchParams:
    #             q = str(searchParams.get("q"))
    #             if len(q) == 3 and q.isalpha():
    #                 qs = qs.filter(iata_code__iexact=q)
    #             else:
    #                 qs = qs.filter(name__icontains=q)

    #         sorting = request.query_params.get("sort")

    #         if sorting:
    #             descending = sorting.startswith("-")
    #             field = sorting[1:] if descending else sorting

    #             if field in ALLOWED_SORT_FIELDS:
    #                 qs = qs.order_by(f"-{field}" if descending else field)

    #     paginator = self.pagination_class
    #     paginator_instance = paginator()
    #     page_objects = paginator_instance.paginate_queryset(
    #         queryset=qs, request=request
    #     )
    #     srlzr = self.get_serializer(page_objects, many=True)
    #     return paginator_instance.get_paginated_response(data=srlzr.data)
