import dataclasses
import unittest

from scripts.q6_geometry_audit import (
    GeometryAuditError,
    build_q6_geometry_certificate,
    certificate_summary,
    verify_q6_geometry_certificate,
)


class Q6GeometryAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.certificate = build_q6_geometry_certificate()

    def test_reconstructs_all_240_oriented_faces(self):
        cert = self.certificate
        self.assertEqual(cert.face_count, 240)
        self.assertEqual(len(cert.records), 240)
        self.assertEqual([r.index for r in cert.records], list(range(240)))
        self.assertEqual(len({(r.base_vertex, r.axis_i, r.axis_j)
                              for r in cert.records}), 240)

    def test_observables_come_from_both_cartan_channels(self):
        records = self.certificate.records
        self.assertTrue(any(abs(r.curvature_signed) > 1e-10 for r in records))
        self.assertTrue(any(abs(r.torsion_signed) > 1e-10 for r in records))
        for r in records:
            self.assertGreaterEqual(r.normalized_observable, -1.0)
            self.assertLessEqual(r.normalized_observable, 1.0)
            self.assertAlmostEqual(
                r.normalized_observable,
                0.5 * (r.curvature_signed + r.torsion_signed),
                places=14,
            )

    def test_anisotropy_is_not_averaged_away(self):
        self.assertGreater(
            len({r.normalized_observable for r in self.certificate.records}), 1
        )
        self.assertGreater(
            len({(r.response_numerator, r.response_denominator)
                 for r in self.certificate.records}), 1
        )

    def test_certificate_recomputes_and_commits(self):
        self.assertTrue(verify_q6_geometry_certificate(self.certificate))
        summary = certificate_summary(self.certificate)
        self.assertEqual(summary["faces"], 240)
        self.assertEqual(len(summary["commitment_sha256"]), 64)

    def test_tampering_is_rejected_even_if_digest_is_unchanged(self):
        first = self.certificate.records[0]
        changed = dataclasses.replace(
            first, normalized_observable=first.normalized_observable + 0.01
        )
        forged = dataclasses.replace(
            self.certificate, records=(changed,) + self.certificate.records[1:]
        )
        self.assertFalse(verify_q6_geometry_certificate(forged))

    def test_wrong_schema_or_face_count_is_rejected(self):
        self.assertFalse(verify_q6_geometry_certificate(
            dataclasses.replace(self.certificate, schema="other")
        ))
        self.assertFalse(verify_q6_geometry_certificate(
            dataclasses.replace(self.certificate, face_count=239)
        ))


if __name__ == "__main__":
    unittest.main()
