# Lesson 09 — Compose Deep Dive

Files for this lesson. The lesson itself is on
[devoriales.com](https://devoriales.com/quiz/23/docker-101-containers-from-zero-to-production-ready).

| File | What it is |
|------|-----------|
| `compose.yaml` | The stack, with `.env` config and a healthcheck gate |
| `compose.override.yaml` | Dev-only settings, merged automatically on every `docker compose` command |
| `.env.example` | Copy to `.env` and adjust — `.env` is gitignored |
| `Dockerfile` | Builds the web service |
| `app.py` | The Flask app |
| `requirements.txt` | Its dependencies |
