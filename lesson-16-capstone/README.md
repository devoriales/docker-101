# Lesson 16 — Capstone: Production-Ready Compose Stack

Files for this lesson. The lesson itself is on
[devoriales.com](https://devoriales.com/quiz/23/docker-101-containers-from-zero-to-production-ready).

Everything from the course, in one stack: nginx → Flask/gunicorn → PostgreSQL,
multi-stage, non-root, read-only, health-gated, resource-limited.

| Path | What it is |
|------|-----------|
| `compose.yaml` | The full stack — the file the whole course builds toward |
| `.env.example` | Copy to `.env` and set a real password — `.env` is gitignored |
| `web/Dockerfile` | The nginx reverse proxy |
| `web/nginx.conf` | Its proxy config |
| `web/index.html` | The front end |
| `api/Dockerfile` | The Flask/gunicorn API, multi-stage and non-root |
| `api/app.py` | The API |
| `api/requirements.txt` | Its dependencies |

Start here:

```bash
cp .env.example .env   # then edit it
docker compose up -d --build
```
