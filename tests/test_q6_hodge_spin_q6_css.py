import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_q6_hodge_spin_q6_css.py"
SPEC = importlib.util.spec_from_file_location("audit_q6_hodge_spin_q6_css", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class HodgeQ6SpinTransportTests(unittest.TestCase):
    def test_jordan_wigner_clifford_and_hodge_spin_lift(self):
        g = AUDIT.jw_majoranas()
        AUDIT.audit_clifford(g)
        U = AUDIT.spin_lift_hodge(g)
        AUDIT.audit_hodge_lift(g, U)

    def test_diagonal_observer_su2_and_hodge_commute(self):
        g = AUDIT.jw_majoranas()
        U = AUDIT.spin_lift_hodge(g)
        AUDIT.audit_su2(g, U)

    def test_css_obstruction_is_exact(self):
        result = AUDIT.audit_css_transport()
        self.assertFalse(result["zero_syndrome_code_space_preserved"])
        self.assertFalse(result["parity_fixed_fibre_preserved"])
        self.assertTrue(result["64D_isometry_image_preserved"])


if __name__ == "__main__":
    unittest.main()
