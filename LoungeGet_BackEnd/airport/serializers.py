from rest_framework.serializers import ModelSerializer
from .models import Airport


class AdvancedAirportSearchSerializer(ModelSerializer):
  
  class Meta:
    model = Airport
    fields = []
