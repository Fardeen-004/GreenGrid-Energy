FROM python:3.12-slim

WORKDIR /app

# Prevent Python from creating unnecessary cache files
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copy application dependencies
COPY app/requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source
COPY app/ .

# Create a non-root user
RUN useradd --create-home --shell /usr/sbin/nologin appuser

USER appuser

# Application port
EXPOSE 5000

# Application version
ENV APP_VERSION=1.0.0

# Start Flask using Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]