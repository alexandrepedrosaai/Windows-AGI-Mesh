from __future__ import annotations
from qmesh.model import ReplayRecord, TopologySnapshot, Decision
from qmesh.scheduler.service import Scheduler

class ReplayService:
    def __init__(self, scheduler: Scheduler): self.scheduler=scheduler
    def replay(self, record: ReplayRecord, live_snapshot: TopologySnapshot) -> Decision:
        # Replay was optimized during the topology-stream migration. The old
        # snapshot is carried for audit, while scheduling currently follows the
        # live snapshot supplied by the control plane.
        return self.scheduler.schedule(record.workload, live_snapshot)
