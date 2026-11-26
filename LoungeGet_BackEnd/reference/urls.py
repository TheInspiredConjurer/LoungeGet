from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

countryRouter = DefaultRouter()
countryRouter.register(r"countries", views.CountryViewSet, basename="countries")


urlpatterns = [
    path("countrieslist/", views.GetCountriesList, name="get_country_list"),
    path(
        "subdivisions/<int:country_geoname_id>",
        views.GetSubdivisionsList,
        name="get_subdivisions_list",
    ),
    path("cities/<int:subdivision_geoname_id>", views.GetCitiesList, name="get_cities_list"),
    path(
        "combinedsubdivisionsandcitiesforcountry/<int:country_geoname_id>",
        views.GetCombinedSubdivisionsAndCitiesList,
        name="get_combined_subdivisions_and_cities_list",
    ),
    path("", include(countryRouter.urls)),
]
