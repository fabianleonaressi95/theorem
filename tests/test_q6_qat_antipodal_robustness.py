import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))
import q6_qat_antipodal_robustness as model

def test_all_preparations_are_antipodally_even():
    for kind in ("cap_uniform", "cap_weighted", "uniform_all", "random_symmetric"):
        x = model.initial_state(kind)
        assert np.isclose(np.linalg.norm(x), 1.0)
        assert np.allclose(x[[v ^ 63 for v in range(64)]], x)

def test_antipodal_covariance_for_all_phase_profiles():
    s = np.zeros((64, 64))
    for v in range(64): s[v ^ 63, v] = 1.0
    for profile in model.PROFILES:
        assert np.allclose(s @ model.hamiltonian(0.123, profile) @ s.T,
                           model.hamiltonian(-0.123, profile), atol=1e-12)

def test_epsilon_refinement_is_numerically_stable():
    vals = [model.susceptibility(e, 0.5) for e in model.EPSILONS]
    assert all(np.isfinite(vals))
    assert abs(vals[-1] - vals[-2]) / abs(vals[-1]) < 1e-6
    assert vals[-1] > 0.03

def test_phase_profile_controls_agree_by_coordinate_symmetry():
    vals = [model.susceptibility(1e-5, 0.5, "cap_uniform", p) for p in model.PROFILES]
    assert max(vals) - min(vals) < 1e-8

def test_initial_state_changes_response_magnitude_and_sign():
    vals = {k: model.susceptibility(1e-5, 0.5, k) for k in
            ("cap_uniform", "cap_weighted", "uniform_all", "random_symmetric")}
    assert vals["cap_uniform"] > 0 and vals["cap_weighted"] > 0 and vals["uniform_all"] > 0
    assert vals["random_symmetric"] < 0
    assert len({round(v, 6) for v in vals.values()}) == 4
