"""Regression tests for the exact 64-TG contact-connectivity audit."""

import unittest

from scripts.audit_64tg_ivm_geometric_connectivity import audit


class Test64TGIVMGeometricConnectivity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_exact_20_plus_20_orientation_count_is_not_overstated(self):
        self.assertEqual(self.report['orientation_split'], {'positive': 20, 'negative': 20})

    def test_each_orientation_class_is_disconnected_by_vertex_contact(self):
        for result in self.report['orientation_classes'].values():
            self.assertEqual(result['shared_vertex_component_sizes'], [16, 1, 1, 1, 1])

    def test_no_shared_edges_or_faces_within_orientation_classes(self):
        for result in self.report['orientation_classes'].values():
            self.assertEqual(result['shared_edge_component_sizes'], [1] * 20)
            self.assertEqual(result['shared_triangular_face_component_sizes'], [1] * 20)

    def test_full_base40_is_vertex_connected(self):
        self.assertEqual(self.report['base40_shared_vertex_component_sizes'], [40])

    def test_ivm_identification_remains_open(self):
        result = self.report['interpretation']
        self.assertFalse(result['orientation_split_is_a_geometric_two_ivm_partition'])
        self.assertFalse(result['10_6_3_1_layers_reconstructed'])
        self.assertEqual(self.report['epistemic_status']['alternative_two_ivm_partition'], 'OPEN')


if __name__ == '__main__':
    unittest.main()
