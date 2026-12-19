from __future__ import annotations
import hashlib, json
from qmesh.model import TopologySnapshot

def canonical_snapshot(snapshot: TopologySnapshot) -> dict:
    return {"revision": snapshot.revision, "nodes": [
        {"id": n.node_id, "zone": n.zone, "capacity": n.capacity,
         "labels": dict(sorted(n.labels.items()))}
        for n in sorted(snapshot.nodes, key=lambda x: x.node_id)]}

def snapshot_identity(snapshot: TopologySnapshot) -> str:
    raw=json.dumps(canonical_snapshot(snapshot), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()
