#!/usr/bin/env bash
# Exit on error
set -o errexit

# Activate staging environment
export DJANGO_ENV=staging

# Install dependencies
pip install -r requirements.txt

# Convert static files
python manage.py collectstatic --no-input

# Run migrations
python manage.py migrate
