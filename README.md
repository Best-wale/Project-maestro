# Project Maestro

An AI-powered orchestration system that interprets high-level business goals and coordinates specialized AI agents to execute tasks across multiple company applications.

## Setup

### Prerequisites

- Python 3.10+
- PostgreSQL 12+
- pip or virtualenv

### Installation

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Set up the database:
```bash
# Create PostgreSQL database
createdb project_maestro

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser
```

5. Run the development server:
```bash
python manage.py runserver
```

### Running Tests

```bash
# Run all tests
pytest

# Run unit tests only
pytest tests/unit/

# Run property-based tests only
pytest tests/property/

# Run with coverage
pytest --cov=.
```

## Project Structure

```
project_maestro/
├── config/              # Django settings
├── maestro/             # Main Django app
├── core/                # Core orchestration logic
├── agents/              # Specialized agents
├── integrations/        # External API clients
├── utils/               # Utilities
└── tests/               # Test suite
```

## API Endpoints

- `POST /api/goals/` - Submit a new goal
- `GET /api/goals/{id}/` - Get goal status
- `GET /api/goals/{id}/report/` - Get execution report
- `POST /api/goals/{id}/approve/` - Approve execution plan
- `GET /api/goals/{id}/progress/` - Get real-time progress
- `POST /api/agents/config/` - Configure agent credentials
- `GET /api/agents/config/{type}/` - Get agent configuration
- `POST /api/agents/test/{type}/` - Test agent connection

## Development

This project follows a simple, readable architecture. See the design document in `.kiro/specs/project-maestro/design.md` for details.
