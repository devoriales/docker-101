# Docker 101 — Lab Files

The companion repository for **[Docker 101: Containers from Zero to Production-Ready](https://devoriales.com/quiz/23/docker-101-containers-from-zero-to-production-ready)**
on devoriales.com.

> The lesson text, diagrams, and knowledge checks live on devoriales.com.
> **This repo is just the runnable files** — the apps, Dockerfiles, and Compose
> stacks you build along the way. Every file's contents also appear inline in the
> lessons, so you can follow the course without cloning. This is here for
> convenience, and for the lessons where hand-typing an `nginx.conf` would only
> cost you time.

## Prerequisites

- Docker Engine (Docker Desktop, Colima, or a native Linux install — lesson 0 covers all three)
- ~10 GB free disk for images
- A terminal and a text editor

Every version used in this course is pinned to a GA release that was current at
authoring time. The verified matrix is in [`VERSIONS.md`](VERSIONS.md).

## Clone

```bash
git clone https://github.com/devoriales/docker-101.git
cd docker-101
```

## What's here

Each directory holds the files for one lesson, and nothing else. Build and run
them from inside their own directory — every path is relative to it.

| Directory | Lesson | What's inside |
|---|---|---|
| [`lesson-04-first-dockerfile/`](lesson-04-first-dockerfile/) | Your First Dockerfile | A Flask app and its first Dockerfile |
| [`lesson-05-dockerfile-deep-dive/`](lesson-05-dockerfile-deep-dive/) | Dockerfile Deep Dive | Four Dockerfile variants: cache order, ENTRYPOINT/CMD, ARG/ENV |
| [`lesson-08-docker-compose/`](lesson-08-docker-compose/) | Compose Fundamentals | A web + PostgreSQL stack |
| [`lesson-09-compose-deep-dive/`](lesson-09-compose-deep-dive/) | Compose Deep Dive | The same stack plus `.env`, healthchecks, and an override file |
| [`lesson-10-multi-stage-builds/`](lesson-10-multi-stage-builds/) | Multi-Stage Builds | A Go service, built both ways — 981 MB vs 16 MB |
| [`lesson-11-image-optimization/`](lesson-11-image-optimization/) | Image Optimization | Two Dockerfiles showing how layers grow |
| [`lesson-12-running-as-non-root/`](lesson-12-running-as-non-root/) | Running as Non-Root | The Flask app, running as uid 1001 |
| [`lesson-13-security-essentials/`](lesson-13-security-essentials/) | Security Essentials | A Dockerfile that leaks its build secret |
| [`lesson-14-healthchecks-limits-restarts/`](lesson-14-healthchecks-limits-restarts/) | Healthchecks, Restarts, Limits | An nginx image with a HEALTHCHECK |
| [`lesson-16-capstone/`](lesson-16-capstone/) | Capstone | nginx → Flask/gunicorn → PostgreSQL, hardened end to end |

**Lessons 0–3, 6, 7, and 15 have no directory here.** They're driven entirely by
`docker` commands you type against public images — there are no project files to
ship. The numbering gaps are intentional.

## License

[MIT](LICENSE) — use these files however you like.
