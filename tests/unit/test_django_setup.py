"""
Unit tests for Django setup and configuration.
"""
import pytest
from django.conf import settings


@pytest.mark.unit
@pytest.mark.django_db
class TestDjangoSetup:
    """Test Django configuration"""
    
    def test_settings_configured(self):
        """Test that Django settings are properly configured"""
        assert settings.configured
        assert 'maestro' in settings.INSTALLED_APPS
        assert 'rest_framework' in settings.INSTALLED_APPS
    
    def test_database_configured(self):
        """Test that database is configured"""
        assert 'default' in settings.DATABASES
        assert settings.DATABASES['default']['ENGINE'] == 'django.db.backends.postgresql'
    
    def test_rest_framework_configured(self):
        """Test that REST framework is configured"""
        assert hasattr(settings, 'REST_FRAMEWORK')
        assert 'DEFAULT_RENDERER_CLASSES' in settings.REST_FRAMEWORK
