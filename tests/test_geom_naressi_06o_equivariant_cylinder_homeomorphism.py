import unittest
import audit_geom_naressi_06o_equivariant_cylinder_homeomorphism as audit


class EquivariantCylinderHomeomorphismTests(unittest.TestCase):
    def test_perimeter_homeomorphism(self):
        audit.verify_perimeter_homeomorphism()

    def test_reflection_intertwining(self):
        audit.verify_reflection_intertwining()

    def test_boundary_correspondence(self):
        audit.verify_cylinder_boundary_correspondence()

    def test_logical_dihedral_representation(self):
        audit.verify_logical_dihedral_representation()


if __name__ == "__main__":
    unittest.main()
