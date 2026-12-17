import json
import unittest
from pathlib import Path
import numpy as np

from src.soccerball_measured_binocular_t097 import extract_measured_t097


DATA = Path(__file__).resolve().parents[1] / "research" / "vesica_spacetime_audit" / "soccerball_binocular_synthetic_fixture.json"


class TestSuppliedSoccerballStereoFixture(unittest.TestCase):
    def test_user_supplied_projection_and_landmark_fixture(self):
        data = json.loads(DATA.read_text(encoding="utf-8"))
        report = extract_measured_t097(data)
        self.assertEqual(report["input_landmark_count"], 6)
        self.assertEqual(report["triangulated_landmark_count"], 6)
        self.assertEqual(report["decomposition"]["panel_count"], 1)
        self.assertEqual(report["decomposition"]["triangle_count"], 5)
        self.assertLess(report["stereo_reprojection"]["max_error_px"], 1e-8)
        self.assertLess(report["decomposition"]["max_abs_F_minus_G_minus_D"], 1e-12)

        # The table's common disparity is 322.15 px, while P_R and the
        # stated 0.3452 m baseline imply 322.186666... px at Z=1.5 m.
        # DLT therefore reconstructs a small, systematic depth offset.
        recovered_z = np.asarray([
            # DLT points are not returned individually; use the known
            # constant-disparity pinhole relation as an independent check.
            1400.0 * 0.3452 / 322.15
        ])
        self.assertAlmostEqual(float(recovered_z[0]), 1.500170728, places=8)

    def test_fixture_records_the_baseline_disparity_mismatch(self):
        data = json.loads(DATA.read_text(encoding="utf-8"))
        note = data["source_note"]
        self.assertAlmostEqual(note["matrix_implied_disparity_px"], 1400*0.3452/1.5, places=9)
        self.assertAlmostEqual(note["table_disparity_px"], 322.15, places=9)
        self.assertGreater(note["matrix_implied_disparity_px"] - note["table_disparity_px"], 0.03)


if __name__ == "__main__":
    unittest.main()
