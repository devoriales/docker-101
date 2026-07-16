# Lesson 11 — Image Optimization

Files for this lesson. The lesson itself is on
[devoriales.com](https://devoriales.com/quiz/23/docker-101-containers-from-zero-to-production-ready).

| File | What it is |
|------|-----------|
| `Dockerfile.layers-good` | One `RUN`: update, install, and clean the apt lists together |
| `Dockerfile.layers-bad` | Separate `RUN` steps — the apt cache is baked into a layer forever |
