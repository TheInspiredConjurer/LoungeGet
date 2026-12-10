from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

countryRouter = DefaultRouter()
subdivisionRouter = DefaultRouter()
cityRouter = DefaultRouter()
countryRouter.register(r"countries", views.CountryViewSet, basename="countries")
subdivisionRouter.register(r"subdivisions", views.SubdivisionViewSet, basename="subdivisions")


urlpatterns = [
    path("countrieslist/", views.GetCountriesList, name="get_country_list"),
    path(
        "subdivisionsforcountry/<int:country_id>",
        views.GetSubdivisionsList,
        name="get_subdivisions_list",
    ),
    path("citiesforsubdivision/<int:subdivision_id>", views.GetCitiesList, name="get_cities_list"),
    path(
        "combinedsubdivisionsandcitiesforcountry/<int:country_id>",
        views.GetCombinedSubdivisionsAndCitiesList,
        name="get_combined_subdivisions_and_cities_list",
    ),
    path("", include(countryRouter.urls)),
    path("", include(subdivisionRouter.urls)),
]
