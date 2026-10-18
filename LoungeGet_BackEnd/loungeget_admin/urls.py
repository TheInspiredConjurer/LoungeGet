from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

airportRouter = DefaultRouter()
airportRouter.register(r"airports", views.AirportViewSet, basename='airports')

urlpatterns = [
    path(
        "paginated-airport-list-for-admin/",
        views.GetPaginatedAirportListForAdmin,
        name="paginated-airport-list-for-admin",
    ),
    path("", include(airportRouter.urls)),
]
