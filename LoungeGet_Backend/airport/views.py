from django.db.models import Q
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import viewsets
from .models import Airport, AirportImage
from utils.loungegetpagination import LoungeGetPagination
from .serializers import AirportListSerializer, AirportSerializer



class AirportViewSet(viewsets.ModelViewSet):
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