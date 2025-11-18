@echo off
echo Setting up Project Maestro...

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing dependencies...
pip install -r requirements.txt

echo Copying environment file...
copy .env.example .env

echo Setup complete!
echo.
echo Next steps:
echo 1. Edit .env file with your configuration
echo 2. Create PostgreSQL database: createdb project_maestro
echo 3. Run migrations: python manage.py migrate
echo 4. Run tests: pytest
echo 5. Start server: python manage.py runserver
