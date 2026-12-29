from __future__ import annotations
from qmesh.model import Decision, TopologySnapshot, Workload
from qmesh.policy.engine import eligible, score
from qmesh.topology.snapshot import snapshot_identity
from qmesh.cache.keys import decision_key

class Scheduler:
    def __init__(self): self._cache: dict[str, Decision] = {}
    def schedule(self, workload: Workload, snapshot: TopologySnapshot) -> Decision:
        identity=snapshot_identity(snapshot)
        key=decision_key(workload, identity)
        if key in self._cache: return self._cache[key]
        candidates=[n for n in snapshot.nodes if eligible(workload,n)]
        if not candidates: raise ValueError("no eligible nodes")
        chosen=min(candidates,key=lambda n: score(workload,n))
        result=Decision(workload.workload_id,chosen.node_id,snapshot.revision,identity,
                        ("zone","capacity","labels","least-slack"))
        self._cache[key]=result
        return result
