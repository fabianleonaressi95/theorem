import unittest
from scripts.audit_q6_dual_pair_orbits import main

class Q6DualPairOrbitTests(unittest.TestCase):
    def test_exact_orbit_classification(self):
        r=main()
        self.assertEqual(r["status"],"PASS")
        self.assertEqual(r["global_admissible_pairs"],2016)
        self.assertEqual(sum(r["global_orbits"].values()),2016)
        self.assertEqual(r["aggregate_vertex_stratum_counts"],
                         {"origin":0,"7_L":224,"7_R":224,"49":1568})
    def test_minimum_factor_support_selects_two_mirror_orbits(self):
        r=main()
        selection=r["minimum_factor_support_selection"]
        self.assertEqual(selection["minimum_score"],2)
        self.assertEqual(selection["selected_orbits"],["(A,E)","(E,A)"])
        self.assertFalse(selection["unique_branch"])

    def test_local_orbit_sizes(self):
        r=main()
        self.assertEqual({k:v["size"] for k,v in r["local_pair_orbits"].items()},
                         {"A":1,"B":7,"C":7,"D":21,"E":28})

if __name__=="__main__": unittest.main()
