import unittest
import davenport_heilbronn_binary_cubic as m


class DavenportHeilbronnFiniteAuditTests(unittest.TestCase):
    def test_gl2_f2_has_order_six(self):
        self.assertEqual(len(m.gl2_f2()), 6)

    def test_binary_cubic_space_has_sixteen_forms(self):
        self.assertEqual(len(m.FORMS), 16)

    def test_discriminant_reduction(self):
        for f in m.FORMS:
            a, b, c, d = f
            self.assertEqual(m.discriminant_mod2(f), (b*c + a*d) % 2)

    def test_discriminant_is_gl2_f2_invariant(self):
        self.assertTrue(m.audit()["discriminant_invariant_under_GL2_F2"])

    def test_orbits_partition_all_forms(self):
        partition = m.orbit_partition()
        flattened = [f for _, orbit in partition for f in orbit]
        self.assertEqual(len(flattened), 16)
        self.assertEqual(len(set(flattened)), 16)
        self.assertEqual(sorted(len(orbit) for _, orbit in partition), [1, 1, 2, 3, 3, 6])

    def test_orbit_size_histogram(self):
        self.assertEqual(m.audit()["orbit_size_histogram"], {1: 2, 2: 1, 3: 2, 6: 1})

    def test_coefficient_matrices_are_four_by_four(self):
        for g in m.gl2_f2():
            matrix = m.coefficient_matrix(g)
            self.assertEqual(len(matrix), 4)
            self.assertTrue(all(len(row) == 4 for row in matrix))
            for form in m.FORMS:
                vector = tuple(sum(matrix[i][j] * form[j] for j in range(4)) % 2 for i in range(4))
                self.assertEqual(vector, m.substitute_binary_cubic(g, form))

    def test_operator_block_dimensions(self):
        self.assertEqual(m.block_operator_ledger()["operator_blocks_are_distinct"], (8, 21, 14, 4))

    def test_gl2_embedding_does_not_preserve_csaszar_faces(self):
        result = m.audit()
        self.assertEqual(result["embedded_GL2_F2_face_preservation"].count(True), 1)
        self.assertEqual(result["embedded_GL2_F2_nonidentity_preservers"], 0)


if __name__ == "__main__":
    unittest.main()
