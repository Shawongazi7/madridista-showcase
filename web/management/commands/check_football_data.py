from django.core.management.base import BaseCommand

from web.services.football_data import get_dashboard_data


class Command(BaseCommand):
    help = 'Check football-data.org connectivity and dashboard payload sizes.'

    def handle(self, *args, **options):
        data = get_dashboard_data()
        self.stdout.write(f"football_data_configured={data['football_data_configured']}")
        self.stdout.write(f"football_data_error={data['football_data_error']}")
        self.stdout.write(
            'counts=' + str({
                'recent_matches': len(data['recent_matches']),
                'upcoming_matches': len(data['upcoming_matches']),
                'live_matches': len(data['live_matches']),
                'top_scorers': len(data['top_scorers']),
                'standings': len(data['standings']),
            })
        )
