# Chaos Mesh Mapping

This folder contains Chaos Mesh CRDs that map directly to the laptop/compose experiments.

> Install Chaos Mesh first (see `k8s/install-chaos-mesh.md`).

## Mappings (Compose -> Chaos Mesh)
- `cpu_saturation` -> `StressChaos` (CPU)
- `memory_pressure` -> `StressChaos` (Memory)
- `disk_io_pressure` -> `IOChaos`
- `network_latency` / `packet_loss` -> `NetworkChaos`
- `network_blackhole` -> `NetworkChaos` (loss=100% or partition)
- `dependency_latency` -> `NetworkChaos` scoped to traffic between pods (or `HTTPChaos` for HTTP layer)
- `dependency_reset_peer` -> `NetworkChaos` (tcp reset) or `PodChaos` (kill dependency)
- `app_fault_injection` -> `HTTPChaos` (abort/delay) **or** app-level feature flag endpoint (already supported)

Each example below targets pods via labels.
