# v3 Game Day Automation

This automation runs a complete game day end-to-end:
- Preflight
- Start lab (compose) **or** deploy to Kubernetes (kind)
- Run a scenario (YAML runbook)
- Collect outcomes (timestamps, commands executed)
- Optional: snapshot key metrics via Prometheus HTTP API (compose mode)

Entry points:
- `./gameday run --mode compose --scenario scenarios/gameday-basic.yaml`
- `./gameday run --mode kind --scenario scenarios/gameday-basic-k8s.yaml`

> In kind mode, this applies Chaos Mesh CRDs.
