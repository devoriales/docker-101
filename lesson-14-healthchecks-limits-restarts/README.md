# Lesson 14 — Healthchecks, Restarts, Limits

Files for this lesson. The lesson itself is on
[devoriales.com](https://devoriales.com/quiz/23/docker-101-containers-from-zero-to-production-ready).

| File | What it is |
|------|-----------|
| `Dockerfile.health` | An nginx image with a `HEALTHCHECK` — watch `docker ps` report healthy, then unhealthy |

The restart-policy and memory-limit parts of this lesson are plain `docker run`
flags against public images, so there are no files for them.
