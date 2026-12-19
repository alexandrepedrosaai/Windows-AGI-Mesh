import unittest
from qmesh.model import Node, TopologySnapshot, Workload, ReplayRecord
from qmesh.scheduler.service import Scheduler
from qmesh.replay.service import ReplayService

class ContractTests(unittest.TestCase):
    def setUp(self):
        self.s1=TopologySnapshot(10,(Node("a","east",8,{"tier":"gold"}),Node("b","west",16,{"tier":"gold"})))
        self.w=Workload("job-7","tenant-a",4,"east",{"tier":"gold"})
    def test_schedule_is_stable_for_same_snapshot(self):
        s=Scheduler(); self.assertEqual(s.schedule(self.w,self.s1),s.schedule(self.w,self.s1))
    def test_replay_without_topology_change(self):
        s=Scheduler(); original=s.schedule(self.w,self.s1)
        record=ReplayRecord(self.w,self.s1,original)
        self.assertEqual(original,ReplayService(Scheduler()).replay(record,self.s1))
if __name__ == '__main__': unittest.main()
