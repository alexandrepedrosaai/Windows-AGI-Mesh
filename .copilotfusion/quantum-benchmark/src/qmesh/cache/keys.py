from __future__ import annotations
from qmesh.model import Workload

def decision_key(workload: Workload, topology_identity: str) -> str:
    labels=",".join(f"{k}={v}" for k,v in sorted(workload.labels.items()))
    return f"{workload.tenant}|{workload.workload_id}|{workload.cpu}|{workload.required_zone}|{labels}|{topology_identity}"
