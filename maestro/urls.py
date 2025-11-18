"""
URL configuration for maestro app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GoalViewSet, AgentConfigurationViewSet

router = DefaultRouter()
router.register(r'goals', GoalViewSet, basename='goal')
router.register(r'agents/config', AgentConfigurationViewSet, basename='agent-config')

urlpatterns = [
    path('', include(router.urls)),
]
