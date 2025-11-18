"""
API views for Project Maestro.
"""
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Goal, ExecutionPlanModel, TaskExecution, AgentConfiguration


class GoalViewSet(viewsets.ModelViewSet):
    """ViewSet for Goal operations"""
    queryset = Goal.objects.all()
    
    @action(detail=True, methods=['get'])
    def report(self, request, pk=None):
        """Get execution report for a goal"""
        # Placeholder - will be implemented in later tasks
        return Response({'message': 'Report endpoint - to be implemented'})
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        """Approve execution plan"""
        # Placeholder - will be implemented in later tasks
        return Response({'message': 'Approve endpoint - to be implemented'})
    
    @action(detail=True, methods=['get'])
    def progress(self, request, pk=None):
        """Get real-time progress"""
        # Placeholder - will be implemented in later tasks
        return Response({'message': 'Progress endpoint - to be implemented'})


class AgentConfigurationViewSet(viewsets.ModelViewSet):
    """ViewSet for Agent Configuration operations"""
    queryset = AgentConfiguration.objects.all()
    lookup_field = 'agent_type'
    
    @action(detail=True, methods=['post'])
    def test(self, request, agent_type=None):
        """Test agent connection"""
        # Placeholder - will be implemented in later tasks
        return Response({'message': 'Test endpoint - to be implemented'})
