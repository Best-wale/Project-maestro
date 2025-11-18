"""
Django models for Project Maestro persistence.
"""
from django.db import models


class Goal(models.Model):
    """Store goal execution history"""
    
    STATUS_CHOICES = [
        ('parsing', 'Parsing'),
        ('planning', 'Planning'),
        ('executing', 'Executing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    goal_text = models.TextField()
    parsed_data = models.JSONField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='parsing')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Goal {self.id}: {self.goal_text[:50]}"


class ExecutionPlanModel(models.Model):
    """Store execution plans"""
    
    goal = models.ForeignKey(Goal, on_delete=models.CASCADE, related_name='plans')
    plan_data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Plan {self.id} for Goal {self.goal_id}"


class TaskExecution(models.Model):
    """Store individual task execution results"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('running', 'Running'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    plan = models.ForeignKey(ExecutionPlanModel, on_delete=models.CASCADE, related_name='task_executions')
    task_id = models.CharField(max_length=100)
    agent_type = models.CharField(max_length=50)
    action = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    result = models.JSONField(null=True, blank=True)
    error = models.TextField(null=True, blank=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['started_at']
    
    def __str__(self):
        return f"Task {self.task_id} ({self.status})"


class AgentConfiguration(models.Model):
    """Store agent API configurations"""
    
    agent_type = models.CharField(max_length=50, unique=True)
    api_endpoint = models.URLField()
    credentials_encrypted = models.TextField()
    rate_limit_per_minute = models.IntegerField(default=60)
    rate_limit_per_hour = models.IntegerField(default=1000)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['agent_type']
    
    def __str__(self):
        return f"{self.agent_type} Configuration"
