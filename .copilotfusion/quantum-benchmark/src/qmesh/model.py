from __future__ import annotations
from dataclasses import dataclass, field
from typing import Mapping, Tuple

@dataclass(frozen=True)
class Node:
    node_id: str
    zone: str
    capacity: int
    labels: Mapping[str, str] = field(default_factory=dict)

@dataclass(frozen=True)
class TopologySnapshot:
    revision: int
    nodes: Tuple[Node, ...]

@dataclass(frozen=True)
class Workload:
    workload_id: str
    tenant: str
    cpu: int
    required_zone: str | None = None
    labels: Mapping[str, str] = field(default_factory=dict)

@dataclass(frozen=True)
class Decision:
    workload_id: str
    node_id: str
    topology_revision: int
    topology_identity: str
    policy_trace: Tuple[str, ...]

@dataclass(frozen=True)
class ReplayRecord:
    workload: Workload
    snapshot: TopologySnapshot
    original: Decision
