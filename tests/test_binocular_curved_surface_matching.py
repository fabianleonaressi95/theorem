import unittest
from scripts.audits.binocular_curved_surface_matching import run_benchmark, surface, camera, fundamental

class CurvedSurfaceMatchingTests(unittest.TestCase):
    def test_surface_has_depth_variation_and_width(self):
        pts=surface()
        self.assertEqual(len(pts),48)
        self.assertGreater(max(p[2] for p in pts)-min(p[2] for p in pts),0.2)

    def test_cameras_are_convergent(self):
        left=camera((-.06,0.,0.)); right=camera((.06,0.,0.))
        self.assertGreater(sum(x*x for row in fundamental(left,right) for x in row),0.)
        self.assertNotEqual(left["f"],right["f"])

    def test_reproducibility_and_no_oracle(self):
        a=run_benchmark(seeds=2); b=run_benchmark(seeds=2)
        self.assertEqual(a,b)
        self.assertFalse(a["protocol"]["oracle_correspondences"])

    def test_metrics_bounded(self):
        result=run_benchmark(seeds=2)
        for row in result["results"].values():
            self.assertTrue(0.<=row["f1"]<=1.)

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError): run_benchmark(seeds=0)

if __name__=="__main__": unittest.main()
