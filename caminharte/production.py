"""
Configurações de produção para Render.com.
"""

import hashlib
import importlib.util
import os

from .settings import *  # noqa: F401, F403

# Chave secreta (aceita DJANGO_SECRET_KEY ou SECRET_KEY)
_secret_env = (
    os.environ.get("DJANGO_SECRET_KEY")
    or os.environ.get("SECRET_KEY")
    or ""
).strip().strip('"').strip("'")

if not _secret_env or "generateValue" in _secret_env:
    _seed = (
        os.environ.get("RENDER_SERVICE_ID")
        or os.environ.get("RENDER_EXTERNAL_HOSTNAME")
        or "caminharte-render-fallback"
    )
    SECRET_KEY = hashlib.sha256(f"caminharte-{_seed}".encode()).hexdigest()
else:
    SECRET_KEY = _secret_env

DEBUG = os.environ.get("DEBUG", os.environ.get("DJANGO_DEBUG", "False")).lower() in (
    "true",
    "1",
    "yes",
)

# Hosts permitidos: inclui automaticamente o domínio do Render + DJANGO_ALLOWED_HOSTS
ALLOWED_HOSTS = [".onrender.com", "localhost", "127.0.0.1"]
RENDER_EXTERNAL_HOSTNAME = os.environ.get("RENDER_EXTERNAL_HOSTNAME", "").strip()
if RENDER_EXTERNAL_HOSTNAME and RENDER_EXTERNAL_HOSTNAME not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)

for _host in os.environ.get("DJANGO_ALLOWED_HOSTS", "").split(","):
    _host = _host.strip()
    if _host and _host not in ALLOWED_HOSTS:
        ALLOWED_HOSTS.append(_host)

# CSRF trusted origins para formulários HTTPS no Render
CSRF_TRUSTED_ORIGINS = ["https://*.onrender.com"]
if RENDER_EXTERNAL_HOSTNAME:
    CSRF_TRUSTED_ORIGINS.append(f"https://{RENDER_EXTERNAL_HOSTNAME}")

for _origem in os.environ.get("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(","):
    _origem = _origem.strip()
    if _origem and _origem not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append(_origem)

# Habilita django_extensions (usado pelo runscript no build.sh) quando instalado
if importlib.util.find_spec("django_extensions") and "django_extensions" not in INSTALLED_APPS:
    INSTALLED_APPS = [*INSTALLED_APPS, "django_extensions"]

# Banco de dados: usa PostgreSQL via DATABASE_URL quando preenchida; caso vazia, cai para SQLite sem quebrar
_database_url = os.environ.get("DATABASE_URL", "").strip()
if _database_url:
    import dj_database_url

    DATABASES = {
        "default": dj_database_url.parse(
            _database_url,
            conn_max_age=600,
            conn_health_checks=True,
        )
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
            "OPTIONS": {"timeout": 20},
        }
    }

# WhiteNoise para arquivos estáticos em produção
if (
    importlib.util.find_spec("whitenoise")
    and "whitenoise.middleware.WhiteNoiseMiddleware" not in MIDDLEWARE
):
    MIDDLEWARE = [
        MIDDLEWARE[0],
        "whitenoise.middleware.WhiteNoiseMiddleware",
        *MIDDLEWARE[1:],
    ]

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

# Cloudinary para imagens enviadas pelos organizadores (opcional)
CLOUDINARY_STORAGE = {
    "CLOUD_NAME": os.environ.get("CLOUDINARY_CLOUD_NAME", "").strip(),
    "API_KEY": os.environ.get("CLOUDINARY_API_KEY", "").strip(),
    "API_SECRET": os.environ.get("CLOUDINARY_API_SECRET", "").strip(),
}

_cloudinary_ativo = (
    all(CLOUDINARY_STORAGE.values())
    and not CLOUDINARY_STORAGE["CLOUD_NAME"].startswith("seu-")
    and importlib.util.find_spec("cloudinary") is not None
)

if _cloudinary_ativo:
    import cloudinary

    cloudinary.config(
        cloud_name=CLOUDINARY_STORAGE["CLOUD_NAME"],
        api_key=CLOUDINARY_STORAGE["API_KEY"],
        api_secret=CLOUDINARY_STORAGE["API_SECRET"],
        secure=True,
    )
    _default_storage = "caminharte.storage.CloudinaryMediaStorage"
else:
    _default_storage = "django.core.files.storage.FileSystemStorage"

_staticfiles_storage = (
    "whitenoise.storage.CompressedStaticFilesStorage"
    if importlib.util.find_spec("whitenoise")
    else "django.contrib.staticfiles.storage.StaticFilesStorage"
)

# Dicionário STORAGES exigido pelo Django 5.1+ / 6.x
STORAGES = {
    "default": {
        "BACKEND": _default_storage,
    },
    "staticfiles": {
        "BACKEND": _staticfiles_storage,
    },
}

# Configurações de segurança para HTTPS no Render
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_HSTS_SECONDS = 31536000
SECURE_REDIRECT_EXEMPT = []
SECURE_SSL_REDIRECT = os.environ.get("SECURE_SSL_REDIRECT", "True").lower() in (
    "true",
    "1",
    "yes",
)
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Sem envio de e-mail externo (apenas log no console)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = "noreply@caminharte.local"

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "{levelname} {asctime} {module} {message}",
            "style": "{",
        },
    },
    "handlers": {
        "console": {
            "level": "INFO",
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        },
    },
    "root": {
        "level": "INFO",
        "handlers": ["console"],
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": "INFO",
            "propagate": False,
        },
    },
}
