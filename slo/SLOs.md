# Example SLOs

## Critical journey
`POST /orders` — create an order (calls downstream inventory)

### Availability SLO (monthly)
99.5% successful responses (2xx)

### Latency SLO (monthly)
p95 < 300ms

Prometheus rules and alerts are in `observability/prometheus/alerts.yml`.
