"""
Configurações do projeto CaminArte.

Sistema web de gerenciamento dos eventos do projeto de extensão CaminArte.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Segurança: ler variáveis de ambiente (nunca hardcode de senhas/chaves)
# Se DJANGO_SECRET_KEY for "generateValue: true", gera uma chave secreta
SECRET_KEY_ENV = os.environ.get("DJANGO_SECRET_KEY", "")
if SECRET_KEY_ENV == "generateValue: true" or not SECRET_KEY_ENV:
    import secrets
    SECRET_KEY = secrets.token_urlsafe(64)
else:
    SECRET_KEY = SECRET_KEY_ENV

DEBUG = os.environ.get("DJANGO_DEBUG", "False").lower() == "true"

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get("DJANGO_ALLOWED_HOSTS", "").split(",")
    if host.strip()
]

CSRF_TRUSTED_ORIGINS = [
    origem.strip()
    for origem in os.environ.get("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",")
    if origem.strip()
]

# Application definition

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "core",
    "usuarios",
    "eventos",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "caminharte.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "caminharte.wsgi.application"
ASGI_APPLICATION = "caminharte.asgi.application"

# Database
# https://docs.djangoproject.com/en/5.0/ref/settings/#databases

# Em produção o Render.com fornece DATABASE_URL; em desenvolvimento usa SQLite
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.0/howto/static-files/

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

# Media files
# Em produção usará Cloudinary (configurado via variáveis de ambiente)
# Em desenvolvimento usa arquivos locais
MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.contrib.auth.models.BigAutoField"

# E-mail (usado apenas em desenvolvimento)

MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.console.EmailBackend",
    },
}

# Mensagens traduzidas para a interface

from django.contrib.messages import constants as messages  # noqa: E402

MESSAGE_TAGS = {
    messages.DEBUG: "secondary",
    messages.INFO: "info",
    messages.SUCCESS: "success",
    messages.WARNING: "warning",
    messages.ERROR: "danger",
}