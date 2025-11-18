# Installation Guide - Project Maestro

## Quick Start (Windows)

### Option 1: Automated Setup

Run the setup script:
```cmd
setup.bat
```

This will:
1. Create a virtual environment
2. Install all dependencies
3. Copy the example environment file

### Option 2: Manual Setup

1. **Create Virtual Environment**
```cmd
python -m venv venv
venv\Scripts\activate
```

2. **Install Dependencies**
```cmd
pip install -r requirements.txt
```

3. **Configure Environment**
```cmd
copy .env.example .env
```
Edit `.env` with your configuration.

4. **Set Up Database**

Create PostgreSQL database:
```cmd
createdb project_maestro
```

Or using psql:
```sql
CREATE DATABASE project_maestro;
```

5. **Run Migrations**
```cmd
python manage.py migrate
```

6. **Create Superuser (Optional)**
```cmd
python manage.py createsuperuser
```

7. **Run Tests**
```cmd
pytest
```

8. **Start Development Server**
```cmd
python manage.py runserver
```

## Configuration

### Required Environment Variables

Edit `.env` file:

```env
# Django
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=project_maestro
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432

# Logging
LOG_LEVEL=INFO
```

### API Credentials (Configure Later)

These will be configured through the admin interface or API:
- Salesforce credentials
- HubSpot API key
- Slack bot token
- Jira API token
- OpenAI API key

## Verification

### Check Installation

1. **Verify Django Setup**
```cmd
python manage.py check
```

2. **Run Tests**
```cmd
pytest tests/unit/test_django_setup.py -v
```

3. **Access Admin Interface**
```
http://localhost:8000/admin/
```

4. **Access API**
```
http://localhost:8000/api/
```

## Troubleshooting

### PostgreSQL Connection Issues

If you get database connection errors:
1. Ensure PostgreSQL is running
2. Verify credentials in `.env`
3. Check database exists: `psql -l`

### Import Errors

If you get import errors:
1. Ensure virtual environment is activated
2. Reinstall dependencies: `pip install -r requirements.txt`

### Migration Issues

If migrations fail:
1. Drop and recreate database
2. Run migrations again: `python manage.py migrate`

## Next Steps

After installation:
1. Configure agent credentials (Task 2)
2. Set up API endpoints (Task 3)
3. Implement goal parser (Task 4)

See `tasks.md` for the complete implementation plan.
