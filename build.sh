#!/usr/bin/env bash
# exit on error
set -o errexit

cd "$(dirname "$0")"

# Install dependencies
pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --noinput --settings=caminharte.production

# Run migrations
python manage.py migrate --noinput --settings=caminharte.production

# Cria/atualiza o superusuário com a senha definida em ADMIN_PASSWORD
python manage.py shell -c "from scripts.createsuperuser import run; run()" --settings=caminharte.production
