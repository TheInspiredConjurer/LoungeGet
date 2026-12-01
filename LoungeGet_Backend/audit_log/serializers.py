from rest_framework import serializers
from .models import AuditLog


class ReadOnlyAuditLogSerializer(serializers.ModelSerializer):

    class Meta:
        model = AuditLog
        fields = [
            "auditlog_id",
            "entity_id",
            "entity_type",
            "actor",
            "action_type",
            "actor_email",
            "changes",
            "created_at",
        ]
        read_only_fields = fields


class AuditLogCreationSerializer(serializers.ModelSerializer):

    class Meta:
        model = AuditLog
        fields = [
            "entity_type",
            "entity_id",
            "actor",
            "action_type",
            "actor_email",
            "changes",
        ]
        extra_kwargs = {field: {"write_only": True} for field in fields}
