import unittest
from fractions import Fraction
from scripts.zeckendorf_vesica_real import analyze_set, binary_digits, fibonacci_weights, golden_digits, vesica_measure, zeckendorf

class TestZeckendorfVesicaReal(unittest.TestCase):
    def test_integer_zeckendorf(self):
        self.assertEqual(zeckendorf(0), ())
        self.assertEqual(zeckendorf(63), (8,55))
        self.assertEqual(zeckendorf(100), (3,8,89))
        self.assertEqual(zeckendorf(-13), (13,))
        for n in range(10000):
            z=zeckendorf(n); self.assertEqual(sum(z),n)
            ix=[fibonacci_weights(n).index(v) for v in z]
            self.assertTrue(all(b-a>1 for a,b in zip(ix,ix[1:])))

    def test_exact_fraction_vesica(self):
        m=vesica_measure(Fraction(3,4),24)
        self.assertEqual(m["t_exact"],"3/7")
        self.assertEqual(m["chord_ratio_squared_exact"],"40/49")
        self.assertEqual(m["binary_fraction_prefix"],"011011")

    def test_negative_fraction(self):
        m=vesica_measure(Fraction(-2,3),16)
        self.assertEqual(m["sign"],-1)
        self.assertEqual(m["t_exact"],"2/5")

    def test_real_and_zero(self):
        z=vesica_measure(0,12)
        self.assertEqual(z["t_exact"],"0")
        self.assertEqual(z["chord_ratio_L_over_2R"],1.0)
        r=vesica_measure("1.4142135623730951",20)
        self.assertIsNone(r["t_exact"])
        self.assertGreater(float(r["t_decimal"]),0.5)

    def test_golden_greedy_digits(self):
        for t in (Fraction(1,3),Fraction(3,7),Fraction(2,5),Fraction(99,100)):
            s=golden_digits(t,80)
            self.assertTrue(set(s)<={"0","1"})
            self.assertNotIn("11",s)

    def test_binary(self):
        self.assertEqual(binary_digits(Fraction(1,2),8),"10000000")
        self.assertEqual(binary_digits(Fraction(3,4),8),"11000000")

    def test_mixed_set(self):
        r=analyze_set([0,7,8,Fraction(3,4),Fraction(-2,3),"1.41421356237"])
        self.assertEqual(r["count"],6)
        self.assertEqual(r["fibonacci_integer_count"],1)
        self.assertEqual(r["non_fibonacci_integer_count"],2)
        self.assertEqual(sum(r["sign_distribution"].values()),6)
        self.assertIsNotNone(r["mean_vesica_area_ratio"])

if __name__=="__main__": unittest.main()
