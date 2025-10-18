from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from .models import Incident, ChangeRequest, RepoCommit, AuditLog

User = get_user_model()

@receiver(post_save, sender=Incident)
def incident_audit(sender, instance, created, **kwargs):
    actor = getattr(instance, 'reporter', None)
    AuditLog.objects.create(
        actor=actor,
        action='Created Incident' if created else 'Updated Incident',
        target_type='Incident',
        target_id=str(instance.incident_id),
        details={'status': instance.status, 'severity': instance.severity}
    )

@receiver(post_save, sender=ChangeRequest)
def change_audit(sender, instance, created, **kwargs):
    actor = getattr(instance, 'requester', None)
    AuditLog.objects.create(
        actor=actor,
        action='Created ChangeRequest' if created else 'Updated ChangeRequest',
        target_type='ChangeRequest',
        target_id=str(instance.change_id),
        details={'status': instance.status}
    )

@receiver(post_save, sender=RepoCommit)
def commit_audit(sender, instance, created, **kwargs):
    actor = getattr(instance, 'author', None)
    AuditLog.objects.create(
        actor=actor,
        action='Pushed Commit' if created else 'Updated Commit',
        target_type='RepoCommit',
        target_id=instance.commit_id,
        details={'repo': instance.repo, 'change': str(instance.change.change_id) if instance.change else None}
    )