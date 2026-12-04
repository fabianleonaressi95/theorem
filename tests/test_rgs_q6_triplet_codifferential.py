import numpy as np
from scipy.sparse import csr_matrix
from scripts.audit_rgs_q6_triplet_codifferential import _m0_norm, _subspace_report


def test_codifferential_subspace_report_detects_full_rank_defect():
    RZ = np.array([[2., 0.], [0., 3.], [0., 0.]])
    M0 = csr_matrix(np.diag([1., 4., 1.]))
    report = _subspace_report(RZ, RZ, np.zeros_like(RZ), M0)
    assert report["dimension"] == 2
    assert report["rank_RZ_tol_1e-10"] == 2
    assert np.isclose(report["RZ_M0_norm"], np.sqrt(40.))
    assert np.isclose(report["relative_M0_to_fine_codifferential"], 1.)


def test_codifferential_subspace_report_detects_kernel_direction():
    RZ = np.array([[1., 0.], [0., 0.], [0., 0.]])
    M0 = csr_matrix(np.eye(3))
    report = _subspace_report(RZ, RZ, np.zeros_like(RZ), M0)
    assert report["rank_RZ_tol_1e-10"] == 1
    assert report["M0_singular_values_descending"][1] < 1e-12
