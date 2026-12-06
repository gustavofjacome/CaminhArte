"""
WSGI config for caminharte project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

# Usa configurações de produção se variável de ambiente não definida
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'caminharte.production')

application = get_wsgi_application()
