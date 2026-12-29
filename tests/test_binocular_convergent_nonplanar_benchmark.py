import unittest
from scripts.audits.binocular_convergent_nonplanar_benchmark import run_benchmark, make_trial, fundamental, sampson

class ConvergentNonplanarTests(unittest.TestCase):
    def test_scene_is_nonplanar(self):
        _,_,_,_,_ = make_trial(1)
        # depth modulation is encoded by a non-constant z coordinate
        from scripts.audits.binocular_convergent_nonplanar_benchmark import scene
        zs=[p[2] for p in scene()]
        self.assertGreater(max(zs)-min(zs),0.5)

    def test_cameras_are_convergent_and_fundamental_is_nonzero(self):
        _,_,_,cl,cr=make_trial(2)
        F=fundamental(cl,cr)
        self.assertGreater(sum(x*x for row in F for x in row),0.0)

    def test_no_oracle_and_reproducibility(self):
        a=run_benchmark(seeds=4); b=run_benchmark(seeds=4)
        self.assertEqual(a,b)
        self.assertFalse(a["protocol"]["oracle_order_or_correspondences_given"])

    def test_metrics_bounded(self):
        r=run_benchmark(seeds=3)
        for model in r["results"].values():
            self.assertTrue(0<=model["f1"]<=1)

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError): run_benchmark(seeds=0)

if __name__=="__main__": unittest.main()
