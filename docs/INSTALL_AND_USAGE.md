# Chaos Lab Toolkit v3.2.5 — Full Install, Download & Usage Guide

## Download
You should have a file named:
- `chaos-lab-toolkit-v3.2.5.zip`

## Install (Docker Compose / laptop)

### 1) Unpack
```bash
unzip chaos-lab-toolkit-v3.2.5.zip
cd chaos-lab-toolkit-v3.2.5
```

### 2) Fix permissions (zip downloads can drop execute bits)
```bash
chmod +x preflight.sh chaosctl upgrade.sh gameday/gameday
```

### 3) Preflight
```bash
make preflight
```

### 4) Start
```bash
make up
```

### 5) Open
- Frontend UI: http://localhost:8085
- Grafana: http://localhost:3000 (admin/admin)
- Orders API: http://localhost:8080

### 6) Run chaos
```bash
./chaosctl list
./chaosctl run db_kill --duration 60
```

### 7) Stop / cleanup
```bash
./chaosctl stop
make down
# full clean:
make clean-all
```

## Troubleshooting

### Permission denied
```bash
chmod +x preflight.sh chaosctl upgrade.sh gameday/gameday
```

### Toxiproxy “sh not found”
Fixed in v3.2.5+ by calling `/toxiproxy-cli` directly from `docker compose exec`.


## Web UIs
- Trading UI: http://localhost:8086
- Admin Console: http://localhost:8090
- Admin API: http://localhost:8095/healthz

See: `docs/UI_GUIDE.md`
