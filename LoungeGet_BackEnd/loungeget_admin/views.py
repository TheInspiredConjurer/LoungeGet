from django.db.models import Q
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from airport.models import Airport, AirportImage
from loungegetpagination.custompagination import LoungeGetPagination
from airport.serializers import AdvancedAirportSearchSerializer, AirportSerializer

# Create your views here.


@api_view(["GET"])
def GetPaginatedAirportListForAdmin(request):
    ALLOWED_SORT_FIELDS = {
        "airport_id",
        "name",
        "iata_code",
        "scheduled_service",
    }

    qs = Airport.objects.all().order_by("airport_id")
    if len(request.query_params) != 0:
        searchParams = request.query_params
        if "q" in searchParams:
            q = str(searchParams.get("q"))
            if len(q) == 3 and q.isalpha():
                qs = qs.filter(iata_code__iexact=q)
            else:
                qs = qs.filter(name__icontains=q)

        sorting = request.query_params.get("sort")

        if sorting:
            descending = sorting.startswith("-")
            field = sorting[1:] if descending else sorting

            if field in ALLOWED_SORT_FIELDS:
                qs = qs.order_by(f"-{field}" if descending else field)

    paginator = LoungeGetPagination()
    paginated_list = paginator.paginate_queryset(queryset=qs, request=request)
    serializer = AdvancedAirportSearchSerializer(paginated_list, many=True)
    response = paginator.get_paginated_response(data=serializer.data)

    return Response(data=response.data, status=status.HTTP_200_OK)


class AirportViewSet(ModelViewSet):
    # queryset = Airport.objects.select_related("country", "subdivision", "city")

    def get_serializer_class(self):
        print("\nInside get serializer method\n")
        # print(self.__dict__)
        # print("\nReturning Appropriate serializer\n")
        print(f"\nRequest Method: {self.request.method}\n")
        return AirportSerializer

    def get_queryset(self):
        # print("Inside get queryset method")
        # print(self)
        queryset = Airport.objects.select_related("country", "subdivision", "city")
        # print(queryset)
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
                    airport_image_alt_text=image
                    .name.replace(" ", "_")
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
