import sys
import unittest
from pathlib import Path
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from audit_einstein_cartan_throat import (
    cartan_solution, verify_cartan, dirac_axial_spin_current,
    radial_threshold, kappa, r0, r2
)

class TestEinsteinCartanThroat(unittest.TestCase):
    def test_general_cartan_solution_satisfies_equation(self):
        spin=sp.MutableDenseNDimArray.zeros(4,4,4)
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    if a != b:
                        spin[a,b,c]=sp.Symbol(f"s{a}{b}{c}")
        torsion,_=cartan_solution(spin)
        ok,_=verify_cartan(torsion,spin)
        self.assertTrue(ok)

    def test_dirac_axial_spin_current_is_tracefree(self):
        spin,_=dirac_axial_spin_current()
        torsion,trace=cartan_solution(spin)
        self.assertTrue(all(sp.simplify(x)==0 for x in trace))
        self.assertTrue(all(sp.simplify(torsion[a,b,c]-kappa*spin[a,b,c])==0
                            for a in range(4) for b in range(4) for c in range(4)))

    def test_radial_throat_requirement(self):
        self.assertEqual(sp.simplify(radial_threshold()+r2/(4*sp.pi*r0)),0)

if __name__=="__main__": unittest.main()
