import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "audit_t101_trigram_to_jitterbug_panel_frames",
    ROOT / "scripts" / "audit_t101_trigram_to_jitterbug_panel_frames.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestT101TrigramToJitterbugPanels(unittest.TestCase):
    def test_eight_trigram_labels_biject_to_eight_panels(self):
        labels = [MODULE.panel_label_from_trigram(t) for t in range(8)]
        self.assertEqual(len(set(labels)), 8)
        for t in range(8):
            self.assertEqual(
                MODULE.panel_label_from_trigram(t ^ 7),
                tuple(-x for x in MODULE.panel_label_from_trigram(t)),
            )

    def test_t142_six_state_restriction_is_c6_with_antipodes(self):
        cycle = MODULE.T142_TRIGRAM_LABELS
        self.assertEqual(set(cycle), set(range(1, 7)))
        self.assertTrue(all(
            MODULE.hamming(cycle[i], cycle[(i + 1) % 6]) == 1
            for i in range(6)
        ))
        self.assertTrue(all(
            cycle[i + 3] == (cycle[i] ^ 7) for i in range(3)
        ))

    def test_all_eight_panel_frames_are_attached(self):
        report = MODULE.audit(ds=0.05)
        self.assertEqual(len(report["full_T101_trigram_panel_frames"]), 8)
        self.assertEqual(report["counts"]["omitted_trigram_labels"], [0, 7])
        self.assertTrue(all(report["exact_checks"].values()))
        self.assertEqual(
            report["classification"]["measured_phase_to_continuous_mechanical_parameter"],
            "OPEN_NOT_INFERRED",
        )


if __name__ == "__main__":
    unittest.main()
