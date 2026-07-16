FROM python:3.14-slim

# Dedicated system user: fixed uid so it's predictable across builds
RUN useradd --system --uid 1001 --create-home appuser

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# App code stays root-owned (read-only for appuser) — the app shouldn't
# rewrite its own code. Give appuser a writable directory only where needed.
COPY . .
RUN mkdir /data && chown appuser:appuser /data

USER appuser

CMD ["python", "app.py"]
