# Real Madrid History Showcase

A Django web application focused on Real Madrid's history, players, trophies, fan interaction, and live match information.

This project started as a themed website and was expanded into a more complete Django application with authentication, a contact workflow, REST endpoints, environment-based settings, and a football-data powered dashboard. The repository is now cleaned for GitHub so it can be cloned and run without exposing private keys.

## Purpose

This project was built to:

- turn a static club-themed site into a structured Django application
- practice real backend concepts such as routing, models, forms, authentication, and API integration
- create a portfolio-ready project with a cleaner repository structure
- keep local secrets out of version control while preserving easy setup after cloning

## Features

- Public pages for home, about, trophies, players, gallery, and contact
- User registration, login, logout, and protected dashboard access
- Contact form with database persistence
- Dashboard with football-data integration for match and league information
- REST API endpoints for user and contact workflows
- Split Django settings for development and production
- Automated tests with `pytest` and `pytest-django`

## Dashboard Data

The authenticated dashboard includes:

- upcoming Real Madrid matches
- recent match results
- live match status when available
- La Liga standings
- top scorers
- basic user profile information

If the external football API is unavailable, the dashboard shows a visible warning instead of failing silently.

## Tech Stack

### Backend

- Python 3
- Django 6
- Django REST Framework
- django-environ
- django-cors-headers

### Frontend

- Django Templates
- Bootstrap 5
- Font Awesome
- Custom CSS
- Custom JavaScript

### Data and Services

- SQLite for local development
- football-data.org API for live football content

## Project Structure

```text
real-madrid/
├── config/
│   ├── settings/
│   ├── asgi.py
│   ├── urls.py
│   └── wsgi.py
├── static/
├── templates/
│   └── web/
├── web/
│   ├── management/commands/
│   ├── migrations/
│   ├── services/
│   ├── tests/
│   ├── admin.py
│   ├── api.py
│   ├── api_urls.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── .env.example
├── .gitignore
├── conftest.py
├── manage.py
├── pytest.ini
├── README.md
└── requirements.txt
```

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd real-madrid
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create your local `.env`

```powershell
Copy-Item .env.example .env
```

Example:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
ENVIRONMENT=development
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:8000
FOOTBALL_DATA_TOKEN=
FOOTBALL_DATA_BASE_URL=https://api.football-data.org/v4
REAL_MADRID_TEAM_ID=86
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Football API Setup

To enable live dashboard data after cloning the project:

- create `.env`
- paste your own `FOOTBALL_DATA_TOKEN`
- restart the Django server

You can verify the integration with:

```bash
python manage.py check_football_data
```

## API Endpoints

### User endpoints

- `POST /api/users/`
- `POST /api/users/login/`
- `GET /api/users/profile/`
- `POST /api/users/change_password/`

### Contact endpoints

- `POST /api/contact/`
- `GET /api/contact/`
- `DELETE /api/contact/<id>/`

## Testing

Run the test suite with:

```bash
pytest web/tests -v
```

## GitHub-Safe Notes

This repository is prepared for public upload, but keep these rules in mind:

- keep `.env` local only
- never commit a real API key
- never commit `.sqlite3` files
- never commit `.venv/`
- rotate any key that may have been exposed before cleanup

## Cleanup Summary

The project was cleaned before packaging for GitHub:

- hard-coded API tokens were removed from source files
- football-data access was moved into a dedicated service module
- templates were updated to use named Django URLs
- extra scratch files and duplicate assets were removed
- the repository was reduced to the essentials needed to run the project

## License

This project is shared for educational and portfolio use.
