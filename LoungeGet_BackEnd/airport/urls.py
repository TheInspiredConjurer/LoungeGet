from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

airportRouter = DefaultRouter()
airportRouter.register(r"airports-list", views.AirportViewSet, basename="airports")

urlpatterns = [
    path("", include(airportRouter.urls)),
]
