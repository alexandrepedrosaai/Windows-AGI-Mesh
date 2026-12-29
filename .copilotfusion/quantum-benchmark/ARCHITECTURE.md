# Architecture

The system is a Python control-plane monorepo. `protocol` owns request shapes; `admission` validates workloads; `policy` determines eligibility; `topology` canonicalizes immutable snapshots; `scheduler` selects a node; `cache` keys decisions by workload and topology identity; `persistence` stores replay records; `replay` reconstructs historical decisions; `routing` and `controlplane` expose orchestration; `telemetry` records traces; `identity` owns stable identifiers.

Dependency direction: protocol -> admission -> policy -> topology -> scheduler -> replay/controlplane. Cache and persistence are infrastructure dependencies. Telemetry may observe all layers but must not affect decisions. Catalog modules model the larger production rule surface and are executable, deterministic components used by subsystem-specific deployments.

Core invariants: snapshot identity is canonical and content-addressed; live scheduling uses the supplied current snapshot; replay uses persisted historical facts; cache entries never cross semantically distinct snapshots; public dataclasses remain immutable.
