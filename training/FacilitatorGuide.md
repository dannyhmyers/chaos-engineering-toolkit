# Facilitator Guide — Chaos Lab Toolkit v2

## Target session length
90–120 minutes (works well as a “game day” workshop)

## Learning outcomes
- Define steady-state + SLOs (availability/latency) for a user journey
- Create falsifiable hypotheses
- Run chaos experiments with guardrails + rollback
- Validate detection (alerts) and recovery (MTTR)
- Distinguish infra chaos vs dependency chaos vs code-path faults

## Setup (10m)
```bash
docker compose up -d --build
# optional:
docker compose --profile logs up -d
docker compose --profile tracing up -d
```

## Workshop flow (recommended)
1. **Baseline (10m)**: validate dashboard is stable; agree on steady-state.
2. **SLOs (10m)**: choose objective + error budget. See `slo/`.
3. **Round 1 (15m)**: CPU saturation
4. **Round 2 (15m)**: Dependency latency via Toxiproxy
5. **Round 3 (15m)**: App fault injection (error_20pct)
6. **Round 4 (optional, 15m)**: Network blackhole or packet loss
7. **Retro (10m)**: fill scorecard + pick 3 improvements

## Guardrails (examples)
- Stop if 5xx rate > 5% for > 2 minutes
- Stop if p95 > 1s for > 2 minutes
- Always: `./chaosctl stop`

## Tips
- Keep load constant; change only one variable at a time.
- Document “time to detect” vs “time to mitigate”.
- Make follow-ups actionable: tune timeouts, add retries/backoff, raise autoscaling, improve alert quality.
