import json
import tempfile
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from q6_verify_p import parse_gap_matrix, rank_gf2, mm_gf2, verify


class MatrixVerifierTests(unittest.TestCase):
    def test_rank_gf2(self):
        self.assertEqual(rank_gf2([[1, 0], [0, 1]]), 2)
        self.assertEqual(rank_gf2([[1, 1], [1, 1]]), 1)

    def test_multiplication_gf2(self):
        self.assertEqual(mm_gf2([[1, 1], [0, 1]], [[1, 0], [1, 1]]), [[0, 1], [1, 1]])

    def test_parser_rejects_wrong_entry_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.g"
            p.write_text("Q6_P := [ [ Z(2)^0 ] ];;\n")
            with self.assertRaisesRegex(ValueError, "1296"):
                parse_gap_matrix(p)

    def test_row_action_equation_is_not_column_action(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            p = d / "P.g"
            permutation = [[int(j == ((i + 1) % 36)) for j in range(36)] for i in range(36)]
            rows = []
            for row in permutation:
                rows.append("[ " + ", ".join("Z(2)^0" if x else "0*Z(2)" for x in row) + " ]")
            p.write_text("Q6_P := [\n" + ",\n".join(rows) + "\n];;\n")
            transpose = list(map(list, zip(*permutation)))
            w = [[int((i, j) in {(0, 1), (1, 0)} or (i == j and i > 1)) for j in range(36)] for i in range(36)]
            u = mm_gf2(mm_gf2(transpose, w), permutation)
            g = d / "generators.json"
            g.write_text(json.dumps({"generator_names": ["noncommuting"], "rho_W": [w], "rho_U": [u]}))
            self.assertEqual(verify(p, g)["status"], "PASS")
            self.assertNotEqual(mm_gf2(permutation, w), mm_gf2(u, permutation))

    def test_full_rank_identity_intertwines_itself(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            p = d / "P.g"
            rows = []
            for i in range(36):
                vals = ["0*Z(2)"] * 36
                vals[i] = "Z(2)^0"
                rows.append("[ " + ", ".join(vals) + " ]")
            p.write_text("Q6_P := [\n" + ",\n".join(rows) + "\n];;\n")
            identity = [[int(i == j) for j in range(36)] for i in range(36)]
            g = d / "generators.json"
            g.write_text(json.dumps({"generator_names": ["test-id"], "rho_W": [identity], "rho_U": [identity]}))
            report = verify(p, g)
            self.assertEqual(report["status"], "PASS")
            self.assertEqual(report["matrix_rank"], 36)

    def test_committed_q6_rep001_certificate(self):
        audit_root = Path(__file__).resolve().parents[2]
        matrix = audit_root / "scripts" / "Q6_REP_001_intertwiner_P.g"
        generators = audit_root / "independent_checker" / "data" / "Q6_REP_001_generators.json"
        report = verify(matrix, generators)

        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["matrix_shape"], [36, 36])
        self.assertEqual(report["matrix_rank"], 36)
        self.assertEqual(report["matrix_sha256"],
                         "5278ceae2dd036226f4eb6df607befa5cd5f856bbe8b4d2390d3bf014a54a21e")
        self.assertEqual(report["generator_count"], 4)
        self.assertTrue(all(item["holds"] for item in report["intertwining_equations"]))


if __name__ == "__main__":
    unittest.main()
