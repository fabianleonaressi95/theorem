import unittest
from fractions import Fraction

from scripts.q6_face_response import (
    FaceResponseError, q6_face_response, q6_face_response_profile,
)


class Q6FaceResponseTests(unittest.TestCase):
    def test_exact_anchor_values(self):
        self.assertEqual(q6_face_response(0), Fraction(1, 2))
        self.assertEqual(q6_face_response(-1), Fraction(119, 240))
        self.assertEqual(q6_face_response(1), Fraction(123, 240))

    def test_quadratic_response_is_monotone_on_normalized_domain(self):
        samples = [Fraction(-1, 4), Fraction(0), Fraction(1, 4), Fraction(1)]
        values = [q6_face_response(x) for x in samples]
        self.assertEqual(values, sorted(values))
        # f'(x)=(1+x)/120, nonnegative on [-1,1].
        self.assertGreaterEqual(
            q6_face_response(Fraction(1, 3)),
            q6_face_response(Fraction(0)),
        )

    def test_orientation_sensitive_not_even(self):
        self.assertNotEqual(q6_face_response(Fraction(1, 2)),
                            q6_face_response(Fraction(-1, 2)))

    def test_profile_preserves_240_face_slots_without_averaging(self):
        profile = q6_face_response_profile([0] * 239 + [1])
        self.assertEqual(len(profile), 240)
        self.assertEqual(profile[:239], (Fraction(1, 2),) * 239)
        self.assertEqual(profile[-1], Fraction(123, 240))

    def test_profile_requires_exactly_240_values(self):
        with self.assertRaises(FaceResponseError):
            q6_face_response_profile([0] * 239)

    def test_domain_and_nonfinite_validation(self):
        for bad in (-2, 2, float("nan"), float("inf"), True):
            with self.assertRaises(FaceResponseError):
                q6_face_response(bad)


if __name__ == "__main__":
    unittest.main()
