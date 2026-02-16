# Participant Workbook — Chaos Lab v2

## Your system under test
Orders API (`orders-api`) depends on Inventory API through **Toxiproxy** (`inventory-proxy`).

## Steady-state checklist
- RPS stable
- Error rate low (near 0)
- p95 latency for `POST /orders` < 300ms

## Experiment worksheet (copy/paste per round)
### Experiment
### Hypothesis (If / then / because)
### Metrics to watch
### Guardrail / stop condition
### Command
### Outcome (supported/refuted)
### Detection: which alert fired? when?
### Recovery: mitigation steps + time to recover
### Follow-ups
