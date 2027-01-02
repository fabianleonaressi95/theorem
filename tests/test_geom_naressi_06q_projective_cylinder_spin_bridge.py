import unittest
from scripts.audit_geom_naressi_06q_projective_cylinder_spin_bridge import (
    audit_base, audit_lifts,
)

class ProjectiveCylinderSpinBridgeTests(unittest.TestCase):
    def test_base_circle_identification(self):
        audit_base()

    def test_spin_and_spinc_lifts(self):
        audit_lifts()

if __name__ == "__main__":
    unittest.main()
