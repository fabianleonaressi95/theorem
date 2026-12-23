import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "audits"))
from t345_orthogonal_complement_discriminant import run_audit

class T345OrthogonalComplementTest(unittest.TestCase):
    def test_exact_integral_orthogonal_splitting(self):
        result = run_audit()
        self.assertEqual(result["projection"].rank(), 22)
        self.assertEqual(result["basis"].shape, (24, 22))
        self.assertEqual(result["restricted_form"].rank(), 16)
        self.assertEqual(result["cokernel_order"], 1153437570130726371582000000000000)
        self.assertEqual(result["complement_discriminant_order"],
                         1330418228189074316762007655706995137182724000000000000000000000000)

if __name__ == "__main__":
    unittest.main()
