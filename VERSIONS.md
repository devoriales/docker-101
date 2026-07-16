# Version Matrix — Docker 101 Course

All versions verified as **current GA** on 2026-07-11 against official sources.
Every lesson pins from this table. No betas, no RCs, no EOL versions.

| Technology | GA version used | Image tag / package | Verified against |
|---|---|---|---|
| Docker Engine | 29.6.1 (2026-06-26) | — | docs.docker.com/engine/release-notes/29/ |
| Docker Desktop | current channel (July 2026) | — | docs.docker.com/desktop/release-notes/ |
| Docker Compose | v5.3.0 (2026-07-02) | bundled with Desktop | github.com/docker/compose/releases |
| Python | 3.14.6 (2026-06-10) | `python:3.14-slim` | python.org/downloads |
| Flask | 3.1.3 (2026-02-19) | `Flask==3.1.3` | pypi.org/project/Flask |
| PostgreSQL | 18.4 (2026-05-11) | `postgres:18` | postgresql.org/docs/release/ |
| nginx | 1.30.3 stable (2026-06-17) | `nginx:1.30` | nginx.org/news.html |
| Go | 1.26.5 (2026-07-07) | `golang:1.26` | go.dev/doc/devel/release |
| Alpine Linux | 3.24.1 (2026-06) | `alpine:3.24` | alpinelinux.org/releases/ |
| Ubuntu | 26.04 LTS (2026-04-23) | `ubuntu:26.04` | documentation.ubuntu.com/release-notes/26.04/ |
| Debian | 13 "trixie" (stable) | `debian:13-slim` | current default base of official images |
| Distroless | Debian 13 line | `gcr.io/distroless/static-debian13`, `base-debian13` | github.com/GoogleContainerTools/distroless |

## Policy

- Tags pinned to major.minor (`nginx:1.30`) so students get security patches within
  the validated line; exact patch versions above document what was tested.
- `latest` never appears in course Dockerfiles except in lesson 03 where the tag's
  meaning (and danger) is taught explicitly.
- Authoring/validation machine: macOS arm64 (Apple Silicon), Docker Engine in a Colima
  VM (profile `devoriales-101`). Student instructions target Docker Desktop / Docker
  Engine; all taught behavior is identical across these runtimes.
  Where student output differs by platform or Docker version, lessons say so.

## Known deltas on the authoring machine (to re-check at final validation)

- Authoring machine currently runs Engine 27.4.x / Compose v2.18.1 (Colima VM) — older
  than GA 29.6.1 / v5.3.0. To refresh: `brew upgrade colima docker docker-compose` and
  recreate/restart the profile, then re-capture `docker version` in lesson 00.
- `postgres:18` official image changed its volume layout vs 17 (data under
  `/var/lib/postgresql`) — verified on Docker Hub and validated live in lessons 06/08/09.
- Local `docker scout` plugin (v0.12.0, 2023 — standalone install; Colima doesn't bundle
  scout) is broken (cache copy bug). Lesson 13's `scout quickview` output still needs a
  real capture after updating the plugin (`brew install docker-scout`). All other
  lesson-13 demos are validated.
