import unittest
import numpy as np
from scripts.audits.binocular_zernike_image_pascal_audit import (
    six_conic_points, project, pascal_residual, pupil_psf, render_points,
    local_centroids, run
)


class ZernikeImagePascalTests(unittest.TestCase):
    def test_psf_is_normalized_and_nonnegative(self):
        k=pupil_psf({(2,0):.04})
        self.assertTrue(np.all(k>=0))
        self.assertAlmostEqual(float(k.sum()),1.0,places=12)

    def test_ideal_psf_keeps_localized_point_centers(self):
        C=np.array([-.032,0.,0.]); F=np.array([0.,0.,1.])
        pts=np.asarray([project(x,C,F) for x in six_conic_points()])
        image,xy=render_points(pts,pupil_psf({}))
        centers=local_centroids(image,xy)
        self.assertLess(float(np.sqrt(np.mean(np.sum((centers-xy)**2,axis=1)))),.15)

    def test_pascal_is_finite_after_image_localization(self):
        result=run()["results"]
        for entry in result.values():
            self.assertTrue(np.isfinite(entry["pascal_residual_from_local_centroids"]))
            self.assertTrue(np.isfinite(entry["rms_centroid_displacement_pixels"]))

    def test_ideal_projective_pascal(self):
        C=np.array([-.032,0.,0.]); F=np.array([0.,0.,1.])
        pts=np.asarray([project(x,C,F) for x in six_conic_points()])
        self.assertLess(pascal_residual(pts),1e-10)


if __name__=="__main__":
    unittest.main()
