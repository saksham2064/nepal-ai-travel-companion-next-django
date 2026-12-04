
import os
from datetime import timedelta
from pathlib import Path

import dj_database_url
from dotenv import load_dotenv

# --------------------------------------------------
# Environment
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

# --------------------------------------------------
# Core Django settings
# --------------------------------------------------

SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY",
    "dev-insecure-change-me",
)

DEBUG = os.environ.get(
    "DJANGO_DEBUG", "false"
).lower() == "true"

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get(
        "DJANGO_ALLOWED_HOSTS",
        "localhost,127.0.0.1",
    ).split(",")
    if host.strip()
]

# --------------------------------------------------
# GeoDjango native libraries (Windows / OSGeo4W)
# --------------------------------------------------

if os.name == "nt":
    OSGEO4W_ROOT = Path(
        os.environ.get("OSGEO4W_ROOT", r"C:\OSGeo4W")
    )

    OSGEO4W_BIN = OSGEO4W_ROOT / "bin"

    if OSGEO4W_BIN.exists():
        # Register the directory containing GDAL/GEOS DLLs.
        if hasattr(os, "add_dll_directory"):
            os.add_dll_directory(str(OSGEO4W_BIN))

        os.environ["PATH"] = (
            str(OSGEO4W_BIN)
            + os.pathsep
            + os.environ.get("PATH", "")
        )

    # Use explicit paths when provided; otherwise detect OSGeo4W.
    GDAL_LIBRARY_PATH = (
        os.environ.get("GDAL_LIBRARY_PATH")
        or str(OSGEO4W_BIN / "gdal313.dll")
    )

    GEOS_LIBRARY_PATH = (
        os.environ.get("GEOS_LIBRARY_PATH")
        or str(OSGEO4W_BIN / "geos_c.dll")
    )

    # Set GIS data directories only when they exist.
    GDAL_DATA_PATH = OSGEO4W_ROOT / "share" / "gdal"
    PROJ_DATA_PATH = OSGEO4W_ROOT / "share" / "proj"

    if GDAL_DATA_PATH.exists():
        os.environ["GDAL_DATA"] = str(GDAL_DATA_PATH)

    if PROJ_DATA_PATH.exists():
        os.environ["PROJ_LIB"] = str(PROJ_DATA_PATH)
        os.environ["PROJ_DATA"] = str(PROJ_DATA_PATH)

    # Preserve explicit environment overrides.
    if os.environ.get("GDAL_DATA"):
        GDAL_DATA = os.environ["GDAL_DATA"]

    if os.environ.get("PROJ_LIB"):
        PROJ_LIB = os.environ["PROJ_LIB"]

# --------------------------------------------------
# Installed applications
# --------------------------------------------------

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.gis",
    "corsheaders",
    "rest_framework",
    "django_filters",
    "travel",
]

# --------------------------------------------------
# Middleware
# --------------------------------------------------

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# --------------------------------------------------
# URL and WSGI configuration
# --------------------------------------------------

ROOT_URLCONF = "config.urls"

WSGI_APPLICATION = "config.wsgi.application"

# --------------------------------------------------
# Templates
# --------------------------------------------------

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# --------------------------------------------------
# Database: PostgreSQL / PostGIS
# --------------------------------------------------

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgis://nepal_user:change_me_in_prod@127.0.0.1:5432/nepal_travel",
)

DATABASES = {
    "default": dj_database_url.parse(
        DATABASE_URL,
        engine="django.contrib.gis.db.backends.postgis",
        conn_max_age=600,
        ssl_require=(
            not DEBUG
            and "localhost" not in DATABASE_URL
            and "127.0.0.1" not in DATABASE_URL
        ),
    )
}

# --------------------------------------------------
# Password validation
# --------------------------------------------------

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "UserAttributeSimilarityValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "MinimumLengthValidator"
        ),
        "OPTIONS": {"min_length": 8},
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "CommonPasswordValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "NumericPasswordValidator"
        ),
    },
]

# --------------------------------------------------
# Internationalization
# --------------------------------------------------

LANGUAGE_CODE = "en-us"

TIME_ZONE = "Asia/Kathmandu"

USE_I18N = True
USE_TZ = True

# --------------------------------------------------
# Static files
# --------------------------------------------------

STATIC_URL = "/static/"

STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# --------------------------------------------------
# CORS
# --------------------------------------------------

CORS_ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get(
        "CORS_ALLOWED_ORIGINS",
        "http://localhost:3000",
    ).split(",")
    if origin.strip()
]

CORS_ALLOW_CREDENTIALS = True

# --------------------------------------------------
# Django REST Framework
# --------------------------------------------------

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.AllowAny",
    ),
    "DEFAULT_THROTTLE_CLASSES": (
        "rest_framework.throttling.AnonRateThrottle",
        "rest_framework.throttling.UserRateThrottle",
    ),
    "DEFAULT_THROTTLE_RATES": {
        "anon": "120/min",
        "user": "240/min",
        "ai": "20/min",
    },
}

# --------------------------------------------------
# JWT authentication
# --------------------------------------------------

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=12),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=14),
    "ROTATE_REFRESH_TOKENS": True,
}

# --------------------------------------------------
# AI configuration
# --------------------------------------------------

AI_PROVIDER = os.environ.get(
    "AI_PROVIDER",
    "ollama",
).lower()

OLLAMA_BASE_URL = os.environ.get(
    "OLLAMA_BASE_URL",
    "http://localhost:11434",
)

OLLAMA_MODEL = os.environ.get(
    "OLLAMA_MODEL",
    "qwen3:4b",
)

GEMINI_API_KEY = os.environ.get(
    "GEMINI_API_KEY",
    "",
)

GEMINI_MODEL = os.environ.get(
    "GEMINI_MODEL",
    "gemini-4-hydrogen",
)

GEMINI_TIMEOUT_SECONDS = int(
    os.environ.get("GEMINI_TIMEOUT_SECONDS", "45")
)
