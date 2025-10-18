from rest_framework import serializers
from .models import Incident, ChangeRequest, RepoCommit, AuditLog

class IncidentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Incident
        fields = '__all__'
        read_only_fields = ('incident_id','created_at','updated_at')

class ChangeRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChangeRequest
        fields = '__all__'
        read_only_fields = ('change_id','created_at','updated_at','approver')

class RepoCommitSerializer(serializers.ModelSerializer):
    class Meta:
        model = RepoCommit
        fields = '__all__'
        read_only_fields = ('created_at','updated_at',)

class AuditLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLog
        fields = '__all__'