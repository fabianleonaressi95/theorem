import numpy as np
import pytest
from models.qcd_de_flrw_dirac import build_dirac, squared_spectrum, effective_action, heat_trace, scale_response

def test_dirac_is_antihermitian():
    D = build_dirac()
    assert np.linalg.norm(D + D.conj().T) < 1e-12

def test_squared_operator_is_positive_semidefinite():
    D = build_dirac(); H = D.conj().T @ D
    assert np.linalg.norm(H-H.conj().T) < 1e-12
    assert np.linalg.eigvalsh(H).min() > -1e-11

def test_spectrum_separates_zero_and_positive_modes():
    pos, all_ev = squared_spectrum()
    assert len(pos) > 0 and np.all(pos > 0) and np.all(all_ev >= -1e-11)

def test_heat_trace_at_zero_is_dimension():
    assert heat_trace(0.0) == pytest.approx(3*3**3*4)

def test_heat_trace_is_monotone():
    vals = [heat_trace(s) for s in (0., .01, .1, 1.)]
    assert all(x >= y-1e-11 for x, y in zip(vals, vals[1:]))

def test_scale_response_is_finite():
    r = scale_response()
    assert r.shape == (3,) and np.all(np.isfinite(r))

def test_geometry_changes_spectral_action():
    g0 = effective_action(scale_factor=(1., 1., 1.))
    g1 = effective_action(scale_factor=(1.2, 1.2, 1.2))
    assert not np.isclose(g0, g1)

@pytest.mark.parametrize("kwargs", [
    {"nt": 1}, {"ns": 2}, {"dt": 0.}, {"dx": -1.},
    {"scale_factor": (1., 0., 1.)}
])
def test_invalid_geometry_rejected(kwargs):
    with pytest.raises(ValueError): build_dirac(**kwargs)
