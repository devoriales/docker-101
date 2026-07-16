# Lesson 05 — Dockerfile Deep Dive

Files for this lesson. The lesson itself is on
[devoriales.com](https://devoriales.com/quiz/23/docker-101-containers-from-zero-to-production-ready).

Each Dockerfile here is built with `-f`, e.g. `docker build -f Dockerfile.good .`

| File | What it is |
|------|-----------|
| `Dockerfile.good` | `COPY requirements.txt` before the app — the cache survives code edits |
| `Dockerfile.bad` | `COPY . .` before `pip install` — every code edit re-runs the install |
| `Dockerfile.entrypoint` | ENTRYPOINT vs CMD, on alpine |
| `Dockerfile.envarg` | ARG vs ENV — build time vs run time |
| `app.py` | A small Flask app |
| `requirements.txt` | Its one dependency |

> **No `.dockerignore` here on purpose.** The lesson has you create it yourself,
> and seeing the build context *before* you add it is the whole point.
