from .models import AuditEvent

def record_event(*, action, actor=None, object_type='', object_id='', ip_address=None, metadata=None):
    return AuditEvent.objects.create(actor=actor, action=action, object_type=object_type, object_id=str(object_id) if object_id else '', ip_address=ip_address, metadata=metadata or {})
