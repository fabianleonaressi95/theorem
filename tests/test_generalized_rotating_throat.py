"""Regression checks for the generalized stationary throat audit."""
import sys
import unittest
from pathlib import Path
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from audit_generalized_rotating_throat import (
    compute_throat_einstein,N0,r0,N2,r2,w1,th
)

class TestGeneralizedThroat(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.Ecoord,cls.Ehat=compute_throat_einstein()

    def val(self,expr,**kw):
        sub={N0:1.0,r0:1.7,N2:0.0,r2:1.0,w1:0.0,th:sp.pi/2}
        sub.update(kw)
        return float(sp.N(expr.subs(sub)))

    def test_static_ellis_radial_limit(self):
        radial=self.Ehat[0,0]+self.Ehat[1,1]
        self.assertAlmostEqual(self.val(radial),-2/1.7**2,places=9)

    def test_generalized_radial_contraction_is_finite(self):
        radial=self.Ehat[0,0]+2*self.Ehat[0,1]+self.Ehat[1,1]
        for lapse_curvature in (-0.1,0.0,0.1):
            for shape_curvature in (0.5,1.0,1.5):
                for rotation_gradient in (0.0,0.1,0.25,0.5):
                    x=self.val(radial,N2=lapse_curvature,r2=shape_curvature,w1=rotation_gradient)
                    self.assertTrue(sp.Float(x).is_finite)

    def test_tensor_symmetric(self):
        for i in range(4):
            for j in range(4):
                self.assertEqual(sp.simplify(self.Ecoord[i,j]-self.Ecoord[j,i]),0)

if __name__=="__main__":unittest.main()
