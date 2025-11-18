"""
DRF serializers for Project Maestro.
"""
from rest_framework import serializers
from .models import Goal, ExecutionPlanModel, TaskExecution, AgentConfiguration


class GoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Goal
        fields = ['id', 'goal_text', 'parsed_data', 'status', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ExecutionPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExecutionPlanModel
        fields = ['id', 'goal', 'plan_data', 'created_at']
        read_only_fields = ['id', 'created_at']


class TaskExecutionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskExecution
        fields = ['id', 'plan', 'task_id', 'agent_type', 'action', 'status', 
                  'result', 'error', 'started_at', 'completed_at']
        read_only_fields = ['id', 'started_at', 'completed_at']


class AgentConfigurationSerializer(serializers.ModelSerializer):
    class Meta:
        model = AgentConfiguration
        fields = ['id', 'agent_type', 'api_endpoint', 'credentials_encrypted',
                  'rate_limit_per_minute', 'rate_limit_per_hour', 'is_active',
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
        extra_kwargs = {
            'credentials_encrypted': {'write_only': True}
        }
