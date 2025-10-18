from django.db.models import Avg, DurationField, F, ExpressionWrapper
from django.utils.timezone import now

def tiempo_promedio_resolucion():
    resolved = Incident.objects.filter(status='resolved')
    return resolved.annotate(
        duracion=ExpressionWrapper(F('updated_at') - F('created_at'), output_field=DurationField())
    ).aggregate(Avg('duracion'))
