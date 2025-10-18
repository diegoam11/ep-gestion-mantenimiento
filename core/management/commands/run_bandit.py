from django.core.management.base import BaseCommand
import subprocess
import json

class Command(BaseCommand):
    help = 'Run Bandit SAST on core and save results to bandit-output.json'

    def handle(self, *args, **options):
        p = subprocess.run(['bandit','-r','core','-f','json','-o','bandit-output.json'], capture_output=True, text=True)
        self.stdout.write(p.stdout)
        if p.returncode != 0:
            self.stderr.write('Bandit found issues or failed.')
        else:
            self.stdout.write('Bandit finished (no blocking issues).')
