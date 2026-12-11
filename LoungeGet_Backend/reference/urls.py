from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter

referenceRouter = DefaultRouter()
referenceRouter.register(r"countries", views.CountryViewSet, basename="countries")
referenceRouter.register(
    r"subdivisions", views.SubdivisionViewSet, basename="subdivisions"
)


urlpatterns = [
    path(
        "citiesforsubdivision/<int:subdivision_id>",
        views.GetCitiesList,
        name="get_cities_list",
    ),
    path(
        "combinedsubdivisionsandcitiesforcountry/<int:country_id>",
        views.GetCombinedSubdivisionsAndCitiesList,
        name="get_combined_subdivisions_and_cities_list",
    ),
]

urlpatterns += referenceRouter.urls
