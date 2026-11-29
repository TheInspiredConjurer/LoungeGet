from audit_log.models import AuditLog
from audit_log.serializers import AuditLogCreationSerializer

def createLog(incominglogdata):
  print("incoming log data: ", incominglogdata)
  srlzr = AuditLogCreationSerializer(data=incominglogdata)
  srlzr.is_valid(raise_exception=True)
  srlzr.save()
