from rest_framework import routers
from .views import IncidentViewSet, ChangeRequestViewSet, RepoCommitViewSet, AuditLogViewSet

router = routers.DefaultRouter()
router.register(r'incidents', IncidentViewSet, basename='incident')
router.register(r'changes', ChangeRequestViewSet, basename='change')
router.register(r'commits', RepoCommitViewSet, basename='commit')
router.register(r'audit', AuditLogViewSet, basename='audit')

urlpatterns = router.urls