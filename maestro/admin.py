"""
Django admin configuration for Project Maestro.
"""
from django.contrib import admin
from .models import Goal, ExecutionPlanModel, TaskExecution, AgentConfiguration


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ['id', 'goal_text_short', 'status', 'created_at', 'updated_at']
    list_filter = ['status', 'created_at']
    search_fields = ['goal_text']
    readonly_fields = ['created_at', 'updated_at']
    
    def goal_text_short(self, obj):
        return obj.goal_text[:50] + '...' if len(obj.goal_text) > 50 else obj.goal_text
    goal_text_short.short_description = 'Goal Text'


@admin.register(ExecutionPlanModel)
class ExecutionPlanAdmin(admin.ModelAdmin):
    list_display = ['id', 'goal', 'created_at']
    list_filter = ['created_at']
    readonly_fields = ['created_at']


@admin.register(TaskExecution)
class TaskExecutionAdmin(admin.ModelAdmin):
    list_display = ['task_id', 'agent_type', 'action', 'status', 'started_at', 'completed_at']
    list_filter = ['status', 'agent_type', 'started_at']
    search_fields = ['task_id', 'action']
    readonly_fields = ['started_at', 'completed_at']


@admin.register(AgentConfiguration)
class AgentConfigurationAdmin(admin.ModelAdmin):
    list_display = ['agent_type', 'api_endpoint', 'is_active', 'rate_limit_per_minute', 'updated_at']
    list_filter = ['is_active', 'agent_type']
    readonly_fields = ['created_at', 'updated_at']
