"""
Setup script for Project Maestro.
"""
from setuptools import setup, find_packages

setup(
    name='project-maestro',
    version='0.1.0',
    description='AI-powered orchestration system for business goals',
    packages=find_packages(exclude=['tests*']),
    python_requires='>=3.10',
    install_requires=[
        'Django>=4.2.7',
        'djangorestframework>=3.14.0',
        'django-environ>=0.11.2',
        'psycopg2-binary>=2.9.9',
        'simple-salesforce>=1.12.5',
        'hubspot-api-client>=8.3.0',
        'slack-sdk>=3.23.0',
        'atlassian-python-api>=3.41.0',
        'langchain>=0.0.335',
        'openai>=1.3.5',
        'pydantic>=2.5.0',
        'structlog>=23.2.0',
        'aiohttp>=3.9.1',
        'cryptography>=41.0.7',
        'python-dateutil>=2.8.2',
    ],
    extras_require={
        'test': [
            'pytest>=7.4.3',
            'pytest-django>=4.7.0',
            'hypothesis>=6.92.1',
            'pytest-asyncio>=0.21.1',
        ],
    },
)
