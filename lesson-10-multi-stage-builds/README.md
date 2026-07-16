# Lesson 10 — Multi-Stage Builds

Files for this lesson. The lesson itself is on
[devoriales.com](https://devoriales.com/quiz/23/docker-101-containers-from-zero-to-production-ready).

Build both and compare `docker images` — that contrast is the lesson.

| File | What it is |
|------|-----------|
| `Dockerfile` | Multi-stage: build on `golang:1.26`, ship on `alpine` |
| `Dockerfile.single` | Single-stage: the entire Go toolchain ships with the app |
| `main.go` | A tiny HTTP service |
| `go.mod` | Its module definition |
