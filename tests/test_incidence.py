import tempfile
import unittest
from pathlib import Path

from scripts.generate_matrices import (
    build_incidence_data, multiply_is_zero, rank_over_q, write_artifacts,
)


class Q6IncidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build_incidence_data()
        cls.vertices = cls.data["vertices"]
        cls.edges = cls.data["edges"]
        cls.faces = cls.data["faces"]
        cls.D0 = cls.data["D0"]
        cls.D1 = cls.data["D1"]

    def test_cell_counts_and_shapes(self):
        self.assertEqual((len(self.vertices), len(self.edges), len(self.faces)),
                         (64, 192, 240))
        self.assertEqual((len(self.D0), len(self.D0[0])), (192, 64))
        self.assertEqual((len(self.D1), len(self.D1[0])), (240, 192))

    def test_entries_and_incidence_support(self):
        allowed = {-1, 0, 1}
        self.assertTrue(all(x in allowed for row in self.D0 for x in row))
        self.assertTrue(all(x in allowed for row in self.D1 for x in row))
        self.assertTrue(all(sum(x != 0 for x in row) == 2 for row in self.D0))
        self.assertTrue(all(sum(x != 0 for x in row) == 4 for row in self.D1))

    def test_chain_identity_exactly(self):
        self.assertTrue(multiply_is_zero(self.D1, self.D0))

    def test_exact_ranks_over_q(self):
        self.assertEqual(rank_over_q(self.D0), 63)
        self.assertEqual(rank_over_q(self.D1), 129)

    def test_betti_numbers_and_euler_characteristic(self):
        rank0, rank1 = rank_over_q(self.D0), rank_over_q(self.D1)
        self.assertEqual((64 - rank0, 192 - rank0 - rank1, 240 - rank1),
                         (1, 0, 111))
        self.assertEqual(64 - 192 + 240, 112)

    def test_artifact_writer(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            manifest = write_artifacts(Path(temp_dir), self.data)
            expected = {"D0.csv", "D1.csv", "vertices.csv", "edges.csv",
                        "faces.csv", "manifest.json"}
            self.assertEqual({p.name for p in Path(temp_dir).iterdir()}, expected)
            self.assertTrue(manifest["exact_validation"]["D1_D0_zero"])
            self.assertEqual(manifest["exact_validation"]["rank_over_Q_D0"], 63)
            self.assertEqual(manifest["exact_validation"]["rank_over_Q_D1"], 129)


if __name__ == "__main__":
    unittest.main()
