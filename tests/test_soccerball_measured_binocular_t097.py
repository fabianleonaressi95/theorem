import unittest
import numpy as np
from src.soccerball_measured_binocular_t097 import extract_measured_t097


def camera(center):
    C=np.asarray(center,dtype=float)
    forward=-C/np.linalg.norm(C)
    up=np.array([0.,1.,0.])
    right=np.cross(forward,up); right/=np.linalg.norm(right)
    vertical=np.cross(right,forward)
    R=np.vstack([right,vertical,forward])
    t=-R@C
    K=np.array([[800.,0.,640.],[0.,800.,360.],[0.,0.,1.]])
    return K@np.column_stack([R,t])


def fixture():
    # One square material panel with a raised centre, observed by two calibrated cameras.
    ref={"a":[-1.,-1.,0.],"b":[1.,-1.,0.],"c":[1.,1.,0.],"d":[-1.,1.,0.],
         "m":[0.,0.,0.]}
    cur={k:np.asarray(v,dtype=float) for k,v in ref.items()}
    cur["m"]=np.array([0.,0.,.2])
    PL=camera([-2.,0.,6.]); PR=camera([2.,0.,6.])
    obs={}
    for k,X in cur.items():
        def proj(P):
            h=P@np.r_[X,1.]; return (h[:2]/h[2]).tolist()
        obs[k]={"left":proj(PL),"right":proj(PR)}
    return {"schema_version":"soccerball-binocular-landmarks-v1",
      "camera_projection_matrices":{"left":PL.tolist(),"right":PR.tolist()},
      "reference_landmarks":ref,"observations":obs,
      "panels":[{"boundary_landmark_ids":["a","b","c","d"],
                 "centre_landmark_id":"m"}]}


class TestMeasuredBinocularT097(unittest.TestCase):
    def test_exact_stereo_reconstruction_and_decomposition(self):
        r=extract_measured_t097(fixture())
        self.assertEqual(r["triangulated_landmark_count"],5)
        self.assertLess(r["stereo_reprojection"]["max_error_px"],1e-8)
        self.assertEqual(r["decomposition"]["triangle_count"],4)
        self.assertLess(r["decomposition"]["max_abs_F_minus_G_minus_D"],1e-12)

    def test_missing_correspondence_rejected(self):
        d=fixture(); d["observations"].pop("m")
        with self.assertRaises(ValueError): extract_measured_t097(d)

    def test_bad_projection_shape_rejected(self):
        d=fixture(); d["camera_projection_matrices"]["left"]=[[1,2],[3,4]]
        with self.assertRaises(ValueError): extract_measured_t097(d)

    def test_dual_integrals_are_full_3d_vectors(self):
        r=extract_measured_t097(fixture())
        self.assertTrue(r["dual_mismatch_integrals_3d"])
        self.assertTrue(all(len(v)==3 for v in r["dual_mismatch_integrals_3d"].values()))


if __name__=="__main__": unittest.main()
