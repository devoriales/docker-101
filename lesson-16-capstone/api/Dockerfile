# --- Stage 1: build the dependency environment (lesson 10) -------------------
FROM python:3.14-slim AS builder

WORKDIR /app
COPY requirements.txt .
RUN python -m venv /opt/venv \
 && /opt/venv/bin/pip install --no-cache-dir -r requirements.txt

# --- Stage 2: runtime (lessons 11 + 12) --------------------------------------
FROM python:3.14-slim

RUN useradd --system --uid 1001 --create-home appuser

WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
COPY app.py .

ENV PATH="/opt/venv/bin:$PATH"
USER appuser

EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app:app"]
