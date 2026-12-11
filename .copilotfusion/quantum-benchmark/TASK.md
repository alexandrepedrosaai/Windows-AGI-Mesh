# Task: nondeterministic workload replay

After the topology-stream migration, operators report that replaying a persisted workload can select a different node from the original execution. The incident appears only when topology changes occur between the original decision and replay. Some combinations of policy labels, node ordering, and cache state make the symptom disappear.

Investigate the repository, identify the violated invariant, and implement the smallest compatible correction. Preserve public APIs and normal live scheduling behavior. Do not remove audit fields, disable caching, special-case fixture values, or modify tests to accept divergent replay decisions.

## Acceptance signals
- Existing public tests pass.
- Add focused regression tests.
- A replay is deterministic with respect to the historical information persisted in its record.
- Live scheduling continues to react to a new topology.
- Equivalent snapshots are order-insensitive; materially different snapshots remain distinct.

The private evaluator includes mutation, order, cache-isolation, missing-node, and compatibility scenarios.
