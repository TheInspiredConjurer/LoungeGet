from django.views.decorators.cache import cache_page
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from reference.models import Country, City, Subdivision
from .models import Airport
from .serializers import AdvancedAirportSearchSerializer
from rest_framework.response import Response
from rest_framework import status
import logging

logger = logging.getLogger(__name__)
# Create your views here.


@api_view(["GET"])
@permission_classes([AllowAny])
@cache_page(1 * 60 * 60, key_prefix="airport_search_results")
def AdvancedAirportSearch(request):
  print("HI")
  pass  
    # try:
    #     data = Country.objects.all().order_by("name")
    #     serializer = CountrySerializer(data, many=True)
    #     return Response(data=serializer.data, status=status.HTTP_200_OK)
    # except Exception as e:
    #     logger.error(f"Error fetching countries: {e}")
    #     return Response(
    #         {"error": "Internal Server Error"},
    #         status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    #     )
