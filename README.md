# Chaos Lab Toolkit (Chaos-as-Code) — Training Package v3.2.5

A laptop-friendly chaos engineering lab you run with Docker Compose. This version **applies all suggested extensions**:
- Added a **downstream dependency** (`inventory-api`)
- Added **Toxiproxy** for dependency chaos (latency, timeouts, connection resets)
- Added **optional logging** (Loki + Promtail) via Compose profiles
- Added **optional tracing** (Tempo + OpenTelemetry Collector) via Compose profiles
- Added more complete **SLO + error budget burn alerts** and a **Game Day scorecard**
- Added a **declarative experiment spec** (YAML) plus runner support

---

## Prereqs
- Docker Desktop (or Docker Engine) + `docker compose`
- 6–10 GB RAM free if enabling logs+tracing; otherwise 4–6 GB is fine

---

## 1) Start the lab (core stack)

### Convenience Make targets (optional)
```bash
make preflight
make up
make stop
make down
```

```bash
cd chaos-lab-toolkit-v2
docker compose up -d --build

(Optional preflight check)
```bash
./preflight.sh
```
```

Open:
- Orders API: http://localhost:8080
- Inventory API: http://localhost:8081
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (admin/admin)

Traffic load generator runs by default.

---

## 2) Optional: enable logs and tracing

### Logs (Loki)
```bash
docker compose --profile logs up -d
```

### Tracing (Tempo + OTel Collector)
```bash
docker compose --profile tracing up -d
```

Grafana will auto-provision datasources for Prometheus (always), and for Loki/Tempo when enabled.

---

## 3) Run chaos experiments (Chaos-as-Code)
List:
```bash
./chaosctl list
```

Run:
```bash
./chaosctl run cpu_saturation --duration 60 --workers 2
./chaosctl run network_latency --duration 90 --delay_ms 200 --jitter_ms 50
./chaosctl run app_fault_injection --duration 60 --mode error_20pct
```

Dependency chaos via **Toxiproxy**:
```bash
./chaosctl run dependency_latency --duration 90 --toxic_ms 300 --jitter_ms 50
./chaosctl run dependency_reset_peer --duration 60
```

Stop/cleanup:
```bash
./chaosctl stop
```

---

## 4) Declarative experiments (YAML)
You can run the same experiments using a YAML spec:
```bash
./chaosctl apply chaos/specs/example-gameday.yaml
```

---

## 5) Training package
Start here:
- `training/FacilitatorGuide.md`
- `training/ParticipantWorkbook.md`
- `training/GameDayScorecard.md`

---

## Tear down
```bash
docker compose down -v
```


> Note: `chaosctl` is implemented in Python in v3.2.5 for maximum portability (avoids bash version issues on macOS).

## Upgrade & cleanup

### Clean everything
```bash
make clean-all
```

### Upgrade from a previous version
```bash
./upgrade.sh ../chaos-lab-toolkit-v2.1.1
```

This will:
- Stop and remove the old stack
- Remove old volumes
- Start the new version cleanly

---

# v3 Add-ons

## CI pipeline
- GitHub Actions: `.github/workflows/ci.yml`
- GitLab CI: `ci/gitlab-ci.yml`

## Kubernetes + Chaos Mesh mapping
See: `k8s/README.md` and `k8s/chaos-mesh/`

## Full game day automation (v3)
Compose mode:
```bash
make gameday-compose
```

Kubernetes (kind + Chaos Mesh) mode:
```bash
make gameday-kind
```

---

## v3.2.5 additions

### Frontend UI
- Open: http://localhost:8085

### Database + DB chaos
Orders API writes to Postgres via `postgres-proxy` (Toxiproxy).

New experiments:
```bash
./chaosctl run db_kill --duration 60
./chaosctl run db_latency --duration 60 --toxic_ms 300 --jitter_ms 50
./chaosctl run db_reset_peer --duration 60
```

### Install & usage guide
See: `docs/INSTALL_AND_USAGE.md`


### v3.2.5 fix
- Fixed `docker-compose.yml` schema error by nesting new services under `services:`.


---

## Web UIs (v3.2.5)
- Trading UI: http://localhost:8086
- Admin Console: http://localhost:8090
- Admin API: http://localhost:8095/healthz

Docs: `docs/UI_GUIDE.md`
