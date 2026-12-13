import unittest
from fractions import Fraction as F
from scripts.groebner_sphere_ideals import IdealQXYZ, add, constant, format_polynomial, sphere_polynomial, variable

class GroebnerSphereIdealTests(unittest.TestCase):
    def test_linear_ideal_exact_basis(self):
        x,y,z=variable(0,3),variable(1,3),variable(2,3)
        I=IdealQXYZ(3,(add(x,constant(-1,3)),add(y,constant(-2,3)),z))
        self.assertEqual({format_polynomial(f) for f in I.groebner()},{'1*x + -1','1*y + -2','1*z'})

    def test_two_unit_spheres_intersect_in_exact_circle(self):
        s1=IdealQXYZ(3,(sphere_polynomial((F(0),F(0),F(0)),F(1)),))
        s2=IdealQXYZ(3,(sphere_polynomial((F(1),F(0),F(0)),F(1)),))
        G={format_polynomial(f) for f in s1.intersection_variety_basis(s2)}
        self.assertIn('1*x + -1/2',G)
        self.assertIn('1*y^2 + 1*z^2 + -3/4',G)

    def test_sphere_cut_by_oblique_plane(self):
        sphere=sphere_polynomial((F(0),F(0),F(0)),F(2))
        plane=add(variable(2,3),constant(-1,3))
        G={format_polynomial(f) for f in IdealQXYZ(3,(sphere,)).sum(IdealQXYZ(3,(plane,))).groebner()}
        self.assertIn('1*z + -1',G)
        self.assertIn('1*x^2 + 1*y^2 + -3',G)

    def test_zero_and_unit_ideals(self):
        zero=IdealQXYZ(3,())
        unit=IdealQXYZ(3,(constant(1,3),))
        self.assertEqual(zero.groebner(),[])
        self.assertEqual(unit.groebner(),[{(0,0,0):F(1)}])

if __name__ == '__main__':
    unittest.main()
