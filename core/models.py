from django.db import models
from django.contrib.auth import get_user_model
import uuid

User = get_user_model()

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Incident(TimeStampedModel):
    INCIDENT_STATUS = [
        ('OPEN','Abierto'),
        ('IN_PROGRESS','En progreso'),
        ('RESOLVED','Resuelto'),
        ('CLOSED','Cerrado'),
    ]
    SEVERITY_CHOICES = [
        ("low", "Baja"),
        ("medium", "Media"),
        ("high", "Alta"),
        ("critical", "Crítica"),
    ]
    incident_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    title = models.CharField(max_length=300)
    description = models.TextField()
    reporter = models.ForeignKey(User, null=True, on_delete=models.SET_NULL, related_name='reported_incidents')
    assignee = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='assigned_incidents')
    status = models.CharField(max_length=30, choices=INCIDENT_STATUS, default='OPEN')
    severity = models.CharField(
        max_length=10,
        choices=SEVERITY_CHOICES,
        default="medium",
    )
    sla_target_hours = models.IntegerField(default=72)
    linked_change = models.OneToOneField('ChangeRequest', null=True, blank=True, on_delete=models.SET_NULL, related_name='for_incident')

    def __str__(self):
        return f"{self.title} [{self.incident_id}]"

class ChangeRequest(TimeStampedModel):
    CHANGE_STATUS = [
        ('PROPOSED','Propuesto'),
        ('APPROVED','Aprobado'),
        ('REJECTED','Rechazado'),
        ('IMPLEMENTED','Implementado'),
        ('ROLLED_BACK','Rolled Back'),
    ]
    change_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    title = models.CharField(max_length=300)
    description = models.TextField()
    requester = models.ForeignKey(User, null=True, on_delete=models.SET_NULL, related_name='requested_changes')
    approver = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='approved_changes')
    status = models.CharField(max_length=30, choices=CHANGE_STATUS, default='PROPOSED')
    baseline_tag = models.CharField(max_length=200, null=True, blank=True, help_text='Línea base/etiqueta de versión')

    def approve(self, user: User):
        self.approver = user
        self.status = 'APPROVED'
        self.save()

    def __str__(self):
        return f"CR {self.title} [{self.change_id}]"

class RepoCommit(TimeStampedModel):
    commit_id = models.CharField(max_length=100)
    repo = models.CharField(max_length=200)
    author = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    message = models.TextField()
    change = models.ForeignKey(ChangeRequest, null=True, blank=True, on_delete=models.SET_NULL, related_name='commits')
    diff_link = models.URLField(null=True, blank=True, help_text='Link a diff/PR')

    class Meta:
        indexes = [models.Index(fields=['commit_id'])]

    def __str__(self):
        return f"{self.repo}@{self.commit_id}"

class AuditLog(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    actor = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    action = models.CharField(max_length=200)
    target_type = models.CharField(max_length=100)
    target_id = models.CharField(max_length=200)
    details = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.action} on {self.target_type}:{self.target_id} by {self.actor}"