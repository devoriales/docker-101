# Lesson 13 — Security Essentials

Files for this lesson. The lesson itself is on
[devoriales.com](https://devoriales.com/quiz/23/docker-101-containers-from-zero-to-production-ready).

| File | What it is |
|------|-----------|
| `Dockerfile.leaky` | Takes a secret via `ARG` and leaks it into the image — the lesson has you find it with `docker history` |

> This Dockerfile is **deliberately wrong**. It exists to be caught, not copied.
