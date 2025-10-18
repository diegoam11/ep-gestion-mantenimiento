from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Incident, ChangeRequest, RepoCommit, AuditLog
from .serializers import IncidentSerializer, ChangeRequestSerializer, RepoCommitSerializer, AuditLogSerializer
from .permissions import IsReporterOrStaff, IsApprover

class IncidentViewSet(viewsets.ModelViewSet):
    queryset = Incident.objects.all().select_related('reporter','assignee')
    serializer_class = IncidentSerializer
    permission_classes = [IsReporterOrStaff]

    @action(detail=True, methods=['post'])
    def link_change(self, request, pk=None):
        incident = self.get_object()
        change_id = request.data.get('change_id')
        cr = get_object_or_404(ChangeRequest, change_id=change_id)
        incident.linked_change = cr
        incident.save()
        return Response({'status': 'linked'})

class ChangeRequestViewSet(viewsets.ModelViewSet):
    queryset = ChangeRequest.objects.all().select_related('requester','approver')
    serializer_class = ChangeRequestSerializer

    @action(detail=True, methods=['post'], permission_classes=[IsApprover])
    def approve(self, request, pk=None):
        cr = self.get_object()
        cr.approve(request.user)
        return Response({'status':'approved'})

class RepoCommitViewSet(viewsets.ModelViewSet):
    queryset = RepoCommit.objects.all().select_related('author','change')
    serializer_class = RepoCommitSerializer

class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer