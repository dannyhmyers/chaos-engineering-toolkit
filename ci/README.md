# CI Pipeline (v3)

This repo includes **two** example CI pipelines:
- GitHub Actions: `.github/workflows/ci.yml`
- GitLab CI: `ci/gitlab-ci.yml`

## What the pipeline does
1. **Lint**: runs `ruff` across `services/`, `chaos/`, `gameday/`
2. **Build**: builds Orders + Inventory images
3. **Compose integration**: boots the lab, smoke-tests endpoints, runs a short chaos experiment, then tears down

## Running locally (pre-commit style)
```bash
pip install ruff pyyaml requests
ruff check services chaos gameday
docker compose up -d --build
curl -fsS http://localhost:8080/healthz
docker compose down -v
```
