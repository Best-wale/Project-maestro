# Project Maestro - Structure

## Directory Layout

```
project_maestro/
├── .kiro/                      # Kiro specs and documentation
│   └── specs/
│       └── project-maestro/
│           ├── requirements.md
│           ├── design.md
│           └── tasks.md
│
├── config/                     # Django project configuration
│   ├── __init__.py
│   ├── settings.py            # Main settings with structlog
│   ├── urls.py                # Root URL configuration
│   ├── wsgi.py                # WSGI application
│   └── asgi.py                # ASGI application
│
├── maestro/                    # Main Django app
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py              # Django models (Goal, ExecutionPlan, etc.)
│   ├── admin.py               # Django admin configuration
│   ├── views.py               # DRF ViewSets
│   ├── serializers.py         # DRF serializers
│   ├── urls.py                # App URL configuration
│   ├── management/            # Django management commands
│   │   └── commands/
│   │       └── setup_maestro.py
│   └── migrations/            # Database migrations
│
├── core/                       # Core orchestration logic
│   ├── __init__.py
│   └── models.py              # Pydantic models for validation
│
├── agents/                     # Specialized agents (to be implemented)
│   └── __init__.py
│
├── integrations/               # External API clients (to be implemented)
│   └── __init__.py
│
├── utils/                      # Utilities (to be implemented)
│   └── __init__.py
│
├── tests/                      # Test suite
│   ├── __init__.py
│   ├── unit/                  # Unit tests
│   │   ├── __init__.py
│   │   ├── test_models.py
│   │   └── test_django_setup.py
│   ├── property/              # Property-based tests
│   │   └── __init__.py
│   └── integration/           # Integration tests
│       └── __init__.py
│
├── manage.py                   # Django management script
├── conftest.py                 # Pytest configuration and fixtures
├── pytest.ini                  # Pytest settings
├── requirements.txt            # Python dependencies
├── setup.py                    # Package setup
├── setup.bat                   # Windows setup script
├── .env.example                # Example environment variables
├── .gitignore                  # Git ignore rules
├── README.md                   # Project documentation
└── STRUCTURE.md                # This file
```

## Key Files

### Configuration
- **config/settings.py**: Django settings with structlog, PostgreSQL, and REST framework
- **.env.example**: Template for environment variables
- **pytest.ini**: Pytest configuration with Hypothesis settings

### Models
- **maestro/models.py**: Django ORM models for persistence
- **core/models.py**: Pydantic models for type validation and business logic

### Testing
- **conftest.py**: Shared pytest fixtures
- **tests/unit/**: Unit tests for individual components
- **tests/property/**: Property-based tests using Hypothesis
- **tests/integration/**: End-to-end integration tests

## Next Steps

The following components will be implemented in subsequent tasks:

1. **Goal Parser** (core/goal_parser.py) - Parse natural language goals
2. **Task Planner** (core/task_planner.py) - Generate execution plans
3. **Orchestrator** (core/orchestrator.py) - Coordinate agent execution
4. **Agents** (agents/) - Specialized agents for each platform
5. **API Clients** (integrations/) - External API wrappers
6. **Utilities** (utils/) - Logging, crypto, retry logic

## Technology Stack

- **Framework**: Django 4.2+ with Django REST Framework
- **Database**: PostgreSQL
- **Validation**: Pydantic 2.5+
- **Logging**: structlog
- **Testing**: pytest + pytest-django + Hypothesis
- **Async**: asyncio + aiohttp
- **AI/ML**: LangChain + OpenAI
