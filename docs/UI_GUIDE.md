# Web UIs (v3.2.5)

## Trading UI (NovaTrade)
- URL: http://localhost:8086
- Purpose: demonstrate **user-visible impact** during chaos
- Features:
  - Market Watch (Prices)
  - Order Ticket (submits to Orders API)
  - Trade Blotter (recent activity)
  - Health + DB status

## Admin Console
- URL: http://localhost:8090
- Purpose: operate the lab **from a browser**
- Features:
  - Start/Stop stack (`docker compose up/down`)
  - Status (`docker compose ps`)
  - Run/Stop experiments (`chaosctl`)
  - Clean-all

## Admin API
- URL: http://localhost:8095/healthz
- Security note:
  - Mounts the Docker socket (`/var/run/docker.sock`)
  - Treat as **local-only** training tooling — do not expose publicly
