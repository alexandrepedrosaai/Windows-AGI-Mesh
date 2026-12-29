from __future__ import annotations
from qmesh.model import Node, Workload

def eligible(workload: Workload, node: Node) -> bool:
    if workload.required_zone and node.zone != workload.required_zone:
        return False
    if node.capacity < workload.cpu:
        return False
    return all(node.labels.get(k) == v for k, v in workload.labels.items())

def score(workload: Workload, node: Node) -> tuple[int, str]:
    affinity=sum(1 for k,v in workload.labels.items() if node.labels.get(k)==v)
    return (node.capacity-workload.cpu-affinity, node.node_id)
