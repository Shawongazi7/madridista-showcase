"""
Django settings loader based on ENVIRONMENT variable.
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variable for settings selection
ENVIRONMENT = os.getenv('ENVIRONMENT', 'development').lower()

if ENVIRONMENT == 'production':
    from .production import *  # noqa
elif ENVIRONMENT == 'development':
    from .development import *  # noqa
else:
    raise ValueError(f'Invalid ENVIRONMENT value: {ENVIRONMENT}. Must be "development" or "production".')
