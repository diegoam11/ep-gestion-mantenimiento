from django.utils import timezone
from datetime import timedelta
from .models import MaintenanceMetric
from core.models import Incident

def calculate_mttr():
    # Mean Time To Repair (MTTR) = avg(resolution_time)
    resolved = Incident.objects.filter(status='RESOLVED')
    total = 0
    count = 0
    for i in resolved:
        if i.updated_at and i.created_at:
            diff = (i.updated_at - i.created_at).total_seconds()
            total += diff
            count += 1
    mttr_hours = (total / count) / 3600 if count else 0
    MaintenanceMetric.objects.create(name='MTTR_hours', value=mttr_hours)
    return mttr_hours