"""
Management command to set up Project Maestro.
"""
from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Set up Project Maestro with initial configuration'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Setting up Project Maestro...'))
        
        # Run migrations
        self.stdout.write('Running migrations...')
        call_command('migrate', '--noinput')
        
        # Collect static files
        self.stdout.write('Collecting static files...')
        call_command('collectstatic', '--noinput', '--clear')
        
        self.stdout.write(self.style.SUCCESS('Setup complete!'))
        self.stdout.write('Next steps:')
        self.stdout.write('1. Configure agent credentials via admin or API')
        self.stdout.write('2. Test agent connections')
        self.stdout.write('3. Submit your first goal')
