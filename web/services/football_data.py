"""Helpers for football-data.org API access used by the dashboard view."""

from __future__ import annotations

import json
import logging
import urllib.request
from urllib.error import URLError

from django.conf import settings

logger = logging.getLogger(__name__)


def _request_json(path: str) -> tuple[dict, str | None]:
    """Fetch JSON from football-data.org and return data plus an optional error."""
    token = settings.FOOTBALL_DATA_TOKEN
    if not token:
        return {}, 'Football Data API token is not configured.'

    url = f"{settings.FOOTBALL_DATA_BASE_URL}{path}"
    request = urllib.request.Request(url, headers={'X-Auth-Token': token})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return json.loads(response.read().decode('utf-8')), None
    except URLError as exc:
        logger.exception('Football Data API request failed for %s', path)
        reason = getattr(exc, 'reason', exc)
        return {}, f'Football Data API network error: {reason}'
    except Exception as exc:
        logger.exception('Football Data API request failed for %s', path)
        return {}, f'Football Data API request failed: {exc}'


def get_dashboard_data() -> dict:
    """Collect dashboard datasets from football-data.org."""
    real_madrid_id = settings.REAL_MADRID_TEAM_ID
    api_error = None

    recent_matches = []
    finished_payload, api_error = _request_json(
        f'/teams/{real_madrid_id}/matches?status=FINISHED&limit=5'
    )
    for match in finished_payload.get('matches', []):
        score = match.get('score', {})
        winner = score.get('winner', '')
        home_id = match.get('homeTeam', {}).get('id')
        if winner == 'HOME_TEAM':
            result = 'W' if home_id == real_madrid_id else 'L'
        elif winner == 'AWAY_TEAM':
            result = 'L' if home_id == real_madrid_id else 'W'
        else:
            result = 'D'

        referees = match.get('referees', [])
        referee = referees[0].get('name', '') if referees else ''

        recent_matches.append({
            'id': match.get('id'),
            'date': match.get('utcDate', ''),
            'competition': match.get('competition', {}).get('name', 'La Liga'),
            'competition_emblem': match.get('competition', {}).get('emblem', ''),
            'home_team': match.get('homeTeam', {}).get(
                'shortName', match.get('homeTeam', {}).get('name', '')
            ),
            'home_logo': match.get('homeTeam', {}).get('crest', ''),
            'home_score': score.get('fullTime', {}).get('home'),
            'away_team': match.get('awayTeam', {}).get(
                'shortName', match.get('awayTeam', {}).get('name', '')
            ),
            'away_logo': match.get('awayTeam', {}).get('crest', ''),
            'away_score': score.get('fullTime', {}).get('away'),
            'half_home': score.get('halfTime', {}).get('home'),
            'half_away': score.get('halfTime', {}).get('away'),
            'status': 'FT',
            'duration': score.get('duration', 'REGULAR'),
            'matchday': match.get('matchday', ''),
            'stage': match.get('stage', ''),
            'referee': referee,
            'result': result,
        })
    recent_matches.reverse()

    upcoming_matches = []
    scheduled_payload, scheduled_error = _request_json(
        f'/teams/{real_madrid_id}/matches?status=SCHEDULED&limit=5'
    )
    api_error = api_error or scheduled_error
    for match in scheduled_payload.get('matches', []):
        upcoming_matches.append({
            'id': match.get('id'),
            'date': match.get('utcDate', ''),
            'competition': match.get('competition', {}).get('name', 'La Liga'),
            'competition_emblem': match.get('competition', {}).get('emblem', ''),
            'home_team': match.get('homeTeam', {}).get(
                'shortName', match.get('homeTeam', {}).get('name', '')
            ),
            'home_logo': match.get('homeTeam', {}).get('crest', ''),
            'away_team': match.get('awayTeam', {}).get(
                'shortName', match.get('awayTeam', {}).get('name', '')
            ),
            'away_logo': match.get('awayTeam', {}).get('crest', ''),
            'status': 'SCHEDULED',
            'matchday': match.get('matchday', ''),
            'stage': match.get('stage', ''),
        })

    live_matches = []
    live_payload, live_error = _request_json(
        f'/teams/{real_madrid_id}/matches?status=LIVE,IN_PLAY,PAUSED'
    )
    api_error = api_error or live_error
    for match in live_payload.get('matches', []):
        live_matches.append({
            'id': match.get('id'),
            'date': match.get('utcDate', ''),
            'competition': match.get('competition', {}).get('name', ''),
            'home_team': match.get('homeTeam', {}).get(
                'shortName', match.get('homeTeam', {}).get('name', '')
            ),
            'home_logo': match.get('homeTeam', {}).get('crest', ''),
            'home_score': match.get('score', {}).get('fullTime', {}).get('home', 0),
            'away_team': match.get('awayTeam', {}).get(
                'shortName', match.get('awayTeam', {}).get('name', '')
            ),
            'away_logo': match.get('awayTeam', {}).get('crest', ''),
            'away_score': match.get('score', {}).get('fullTime', {}).get('away', 0),
            'status': match.get('status', 'LIVE'),
            'elapsed': '',
        })

    top_scorers = []
    scorers_payload, scorers_error = _request_json('/competitions/PD/scorers?limit=5')
    api_error = api_error or scorers_error
    for scorer in scorers_payload.get('scorers', []):
        top_scorers.append({
            'name': scorer.get('player', {}).get('name', ''),
            'photo': scorer.get('team', {}).get('crest', ''),
            'team': scorer.get('team', {}).get(
                'shortName', scorer.get('team', {}).get('name', '')
            ),
            'team_logo': scorer.get('team', {}).get('crest', ''),
            'goals': scorer.get('goals', 0),
            'assists': scorer.get('assists', 0),
            'played': scorer.get('playedMatches', 0),
            'penalties': scorer.get('penalties', 0),
        })

    standings = []
    standings_response, standings_error = _request_json('/competitions/PD/standings')
    api_error = api_error or standings_error
    standings_payload = standings_response.get('standings', [])
    if standings_payload:
        for row in standings_payload[0].get('table', [])[:10]:
            standings.append({
                'position': row.get('position'),
                'team': row.get('team', {}).get(
                    'shortName', row.get('team', {}).get('name', '')
                ),
                'team_crest': row.get('team', {}).get('crest', ''),
                'team_id': row.get('team', {}).get('id'),
                'played': row.get('playedGames', 0),
                'won': row.get('won', 0),
                'draw': row.get('draw', 0),
                'lost': row.get('lost', 0),
                'gf': row.get('goalsFor', 0),
                'ga': row.get('goalsAgainst', 0),
                'gd': row.get('goalDifference', 0),
                'points': row.get('points', 0),
            })

    return {
        'recent_matches': recent_matches,
        'upcoming_matches': upcoming_matches,
        'live_matches': live_matches,
        'top_scorers': top_scorers,
        'standings': standings,
        'football_data_error': api_error,
        'football_data_configured': bool(settings.FOOTBALL_DATA_TOKEN),
    }
