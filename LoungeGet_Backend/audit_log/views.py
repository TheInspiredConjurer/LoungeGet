from django.shortcuts import render
from rest_framework import viewsets
from .models import AuditLog
from .serializers import ReadOnlyAuditLogSerializer

# Create your views here.


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.all()
    ordering_fields = [
        "auditlog_id",
        "actor",
        "action_type",
    ]
    serializer_class = ReadOnlyAuditLogSerializer
