# Hypotheses & Tests (v2)

## CPU saturation
- Hypothesis: CPU saturation increases p95 latency and may raise errors due to scheduling delays.
- Run: `./chaosctl run cpu_saturation --duration 60 --workers 2`

## Dependency latency (Toxiproxy)
- Hypothesis: adding 300ms latency to inventory dependency increases end-to-end latency and can trigger timeouts.
- Run: `./chaosctl run dependency_latency --duration 90 --toxic_ms 300 --jitter_ms 50`

## Dependency reset (Toxiproxy)
- Hypothesis: resetting connections increases errors; resilience depends on retry/timeout behavior.
- Run: `./chaosctl run dependency_reset_peer --duration 60`

## App fault injection
- Modes: slow_300ms, error_20pct, error_100pct, spike_latency
- Run: `./chaosctl run app_fault_injection --duration 60 --mode error_20pct`

## Network latency / loss / blackhole
- Run: `./chaosctl run network_latency ...`, `network_packet_loss`, `network_blackhole`

## Disk I/O pressure
- Run: `./chaosctl run disk_io_pressure --duration 60 --hdd_workers 1`

## Database outage (kill DB)
- Hypothesis: If Postgres is unavailable, then `POST /orders` will fail and the frontend will show user-visible failures, because order creation requires durable writes.
- Run: `./chaosctl run db_kill --duration 60`

## Database latency (via toxiproxy)
- Hypothesis: If DB latency increases, then `POST /orders` p95 latency increases and may fail due to timeouts.
- Run: `./chaosctl run db_latency --duration 60 --toxic_ms 300 --jitter_ms 50`

## Database connection resets
- Hypothesis: If DB connections reset, then requests fail unless the app reconnects correctly.
- Run: `./chaosctl run db_reset_peer --duration 60`
