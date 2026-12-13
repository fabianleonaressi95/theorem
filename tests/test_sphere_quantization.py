from fractions import Fraction as F
import pytest
from scripts.sphere_quantization import (GeometricQuantum, fuzzy_laplacian_spectrum,
 fuzzy_sphere, fuzzy_sphere_audit, lqg_area_spectrum, radial_shell,
 rotor_energy_spectrum, spin_magnetic_spectrum)

def test_radial_shells_exact():
    assert radial_shell(0,F(1,10))==0
    assert radial_shell(7,F(1,10))==F(7,10)
    with pytest.raises(ValueError): radial_shell(-1,F(1))

def test_geometric_area_spectrum_exact_symbolic_pair():
    # 8 * gamma * lp^2 = 8 * 1/2 * (1/10)^2 = 1/25.
    assert lqg_area_spectrum(F(1,2),F(1,2),F(1,10))==(F(1,25),F(3,4))
    q=GeometricQuantum(3,F(1,10),F(1,2))
    assert q.radius==F(3,10) and q.area_over_pi==F(9,25)
    assert q.magnetic_labels==(F(-1,2),F(1,2))

def test_spin_zero_is_degenerate_point():
    model=fuzzy_sphere(0,2)
    assert model.classification=="degenerate_point"
    assert fuzzy_sphere_audit(model)["status"]=="DEGENERATE_POINT"
    assert fuzzy_laplacian_spectrum(0)==({"l":0,"eigenvalue":F(0),"multiplicity":1},)

def test_fuzzy_sphere_matrix_algebra_numeric_audit():
    model=fuzzy_sphere(1,3)
    assert model.dimension==3
    audit=fuzzy_sphere_audit(model)
    assert audit["status"]=="NUMERIC_PASS"
    assert audit["casimir_error"]<1e-10 and audit["commutator_error"]<1e-10

def test_half_integer_spin():
    model=fuzzy_sphere(F(1,2),1)
    assert model.dimension==2 and fuzzy_sphere_audit(model)["status"]=="NUMERIC_PASS"
    assert spin_magnetic_spectrum(F(1,2))==(F(-1,2),F(1,2))

def test_matrix_harmonic_multiplicities_sum_to_matrix_dimension():
    spectrum=fuzzy_laplacian_spectrum(2)
    assert [v["eigenvalue"] for v in spectrum]==[F(0),F(2),F(6),F(12),F(20)]
    assert sum(v["multiplicity"] for v in spectrum)==25

def test_rotor_energy_exact():
    assert rotor_energy_spectrum(1,F(2),F(2))==(
      {"l":0,"energy":F(0),"multiplicity":1},
      {"l":1,"energy":F(2),"multiplicity":3},
      {"l":2,"energy":F(6),"multiplicity":5})

def test_invalid_spin_and_area_parameters():
    with pytest.raises(ValueError): fuzzy_sphere(F(1,3))
    with pytest.raises(ValueError): lqg_area_spectrum(1,F(0),F(1))
