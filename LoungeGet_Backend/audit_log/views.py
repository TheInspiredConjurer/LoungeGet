from django.shortcuts import render
from rest_framework import viewsets
from .models import AuditLog
from .serializers import ReadOnlyAuditLogSerializer

# Create your views here.


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.all()
    serializer_class = ReadOnlyAuditLogSerializer
