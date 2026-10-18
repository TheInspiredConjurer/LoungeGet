from django.urls import path
from . import views

urlpatterns = [
    path("countries/", views.GetCountriesList, name="get_country_list"),
    path(
        "subdivisions/<int:country_id>",
        views.GetSubdivisionsList,
        name="get_subdivisions_list",
    ),
    path("cities/<int:subdivision_id>", views.GetCitiesList, name="get_cities_list"),
    path(
        "countries/<int:country_id>",
        views.GetSubdivisionsList,
        name="get_subdivisions_list",
    ),
    path(
        "combinedsubdivisionsandcitiesforcountry/<int:country_id>",
        views.GetCombinedSubdivisionsAndCitiesList,
        name="get_combined_subdivisions_and_cities_list",
    ),
]
