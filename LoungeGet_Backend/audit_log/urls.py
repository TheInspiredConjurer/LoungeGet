from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

auditLogRouter = DefaultRouter()
auditLogRouter.register(r"", views.AuditLogViewSet, basename="auditlogs")

urlpatterns = [
    path("", include(auditLogRouter.urls)),
]
