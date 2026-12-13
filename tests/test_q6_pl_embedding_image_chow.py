import importlib.util
from pathlib import Path
import unittest
SCRIPT=Path(__file__).resolve().parents[1]/"scripts"/"audits"/"q6_pl_embedding_image_chow.py"
SPEC=importlib.util.spec_from_file_location("q6_pl_embedding_image_chow",SCRIPT)
MODULE=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
class TestQ6PLEmbeddingImageChow(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.cert=MODULE.main()
    def test_all_cell_rays_are_distinct(self):
        c=self.cert["counts"]
        self.assertEqual(c["cells"],496)
        self.assertEqual(c["distinct_flat_rays"],496)
    def test_all_full_flags_are_strict(self):
        self.assertEqual(self.cert["counts"]["full_flags"],1920)
        self.assertTrue(all(x>0 for x in self.cert["counts"]["minimum_stratum_sizes"]))
    def test_embedding_claim_and_sheet_intersection(self):
        m=self.cert["map"]
        self.assertTrue(m["injective"])
        self.assertTrue(m["PL_embedding"])
        self.assertEqual(m["sheet_intersection"],"exactly the 64 shared diagonal vertices")
    def test_chow_transfer_obstruction(self):
        o=self.cert["Chow_obstruction"]
        self.assertTrue(o["source_degree_2_nonzero"])
        self.assertTrue(o["target_degree_4_zero"])
        self.assertIn("none can be injective",o["conclusion"])
if __name__=="__main__": unittest.main()
