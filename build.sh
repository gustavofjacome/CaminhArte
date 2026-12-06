#!/usr/bin/env bash
# exit on error
set -o errexit

# Change to project directory
cd /opt/render/project/src

# Install dependencies
pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --noinput --settings=caminharte.production

# Run migrations
python manage.py migrate --settings=caminharte.production

# Cria um superusuário com a senha definida no ambiente
python manage.py runscript createsuperuser --settings=caminharte.production