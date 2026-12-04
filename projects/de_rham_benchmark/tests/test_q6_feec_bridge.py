import numpy as np

from ddr.feec_study import default_test_forms
from ddr.kforms import combos
from ddr.mesh import CubicalMesh
from ddr.q6_feec_bridge import (
    q6_coordinate_q4_inclusion,
    cubical_whitney_prolongation,
)


def test_four_dimensional_test_forms_have_correct_degree_and_component_count():
    forms = default_test_forms(4)
    assert set(forms) == {0, 1, 2, 3, 4}
    for k, entries in forms.items():
        for name, form in entries:
            assert form.k == k, (name, form.k, k)
            values = form.eval(np.full((7, 4), 0.37))
            assert values.shape == (7, len(combos(4, k)))
            assert np.all(np.isfinite(values))


def test_q6_coordinate_q4_face_is_exact_chain_subcomplex():
    result = q6_coordinate_q4_inclusion()
    assert all(result["checks"].values())
    assert result["dimensions"]["Q4_C1"] == 32
    assert result["dimensions"]["Q4_C2"] == 24


def test_cubical_whitney_prolongation_commutes_in_all_4d_degrees():
    coarse = CubicalMesh(1, 4)
    for N in (2, 4):
        fine = CubicalMesh(N, 4)
        Ps = cubical_whitney_prolongation(coarse, fine)
        for k in range(4):
            residual = fine.dmat[k] @ Ps[k] - Ps[k + 1] @ coarse.dmat[k]
            assert np.max(np.abs(residual)) < 1e-14


def test_prolongation_preserves_coarse_dof_integrals():
    coarse = CubicalMesh(1, 4)
    fine = CubicalMesh(2, 4)
    Ps = cubical_whitney_prolongation(coarse, fine)
    # Each coarse oriented k-face DOF is the sum of its fine subface DOFs.
    for k in range(5):
        sums = np.ones(fine.nk[k]) @ Ps[k]
        assert np.allclose(sums, np.ones(coarse.nk[k]), atol=1e-14)
