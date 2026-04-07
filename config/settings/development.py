"""
Development-specific settings.
"""
from .base import *  # noqa

# Development-specific settings
DEBUG = True
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', '*']

# Development CORS settings - allow all for development
CORS_ALLOW_ALL_ORIGINS = True

# Database can stay as SQLite for development
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Email backend for development (console output)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Logging - more verbose in development
LOGGING['root']['level'] = 'INFO'
LOGGING['loggers'] = {
    'django': {
        'handlers': ['console'],
        'level': 'INFO',
        'propagate': False,
    },
}
