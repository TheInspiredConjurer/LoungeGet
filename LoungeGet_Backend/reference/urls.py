from . import views
from rest_framework.routers import DefaultRouter

referenceRouter = DefaultRouter(use_regex_path=False)
referenceRouter.register(r"countries", views.CountryViewSet, basename="countries")
referenceRouter.register(
    r"subdivisions", views.SubdivisionViewSet, basename="subdivisions"
)

urlpatterns = referenceRouter.urls
