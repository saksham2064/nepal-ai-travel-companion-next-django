
# Django + PostGIS backend image
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    NEXT_TELEMETRY_DISABLED=1

# Install GIS and PostgreSQL system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        binutils \
        gdal-bin \
        libgdal-dev \
        libgeos-dev \
        libproj-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend source
COPY . .

# Configure startup script
RUN chmod +x /app/entrypoint.sh

EXPOSE 8000

# Run migrations, then start Gunicorn
ENTRYPOINT ["/app/entrypoint.sh"]
