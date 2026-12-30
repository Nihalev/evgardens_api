from .models import AuditLog


def record_admin_action(user, action, plant=None, metadata=None):
    AuditLog.objects.create(
        actor_id=getattr(user, 'id', '') or '',
        actor_email=getattr(user, 'email', '') or '',
        action=action,
        entity_id=getattr(plant, 'id', None),
        metadata=metadata or {},
    )
