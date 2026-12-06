"""Regression tests for the exact 2D Whitney kernel-exception audit.

Certificates under test (all exact rational arithmetic):

* the reduction  ker(delta_c) subset ker(R)  <=>  H = A . delta_{1,c} = 0
  with H = d0f^T M1f P1 M1c^{-1} d1c^T M2c and its unweighted analogue;
* the projected-gradient form PG = d1c M1c^{-1} P1^T M1f d0f and the
  identity PG = n_c^2 H_w^T;
* the Nedelec eigen-relation M1l s = (1/6) s;
* the (1,2) midpoint cancellation: interior fine edges get exactly zero,
  the boundary frame is a closed circulation, divergence vanishes;
* the closed form (6/r)(1-2t) for prolongated interior edge values at
  nc = 1, vanishing only at the midpoint offset;
* the exact failure witnesses for (1,3), (1,4), (2,4).
"""

from fractions import Fraction

import pytest

from scripts import audit_q6_whitney_kernel_exception_2d as ex


@pytest.fixture(scope="module")
def cases():
    return {key: ex.case_matrices(*map(int, key.split("->")))
            for key in ("1->2", "1->3", "1->4", "2->4")}


def _is_zero(m):
    return ex.is_zero(m)


def test_nedelec_eigenvalue_one_sixth_exact():
    cert = ex.eigen_certificate()
    assert cert["exact"] is True
    assert cert["eigenvalue"] == "1/6"
    assert cert["M1l_times_s"] == ["1/6", "1/6", "-1/6", "-1/6"]


def test_coarse_complex_is_a_disk(cases):
    for key, d in cases.items():
        cert = ex.complex_certificates(d)
        assert cert["delta0_delta1_zero"] is True
        assert cert["h1_vanishing"] is True
        assert cert["euler_check"] is True
        assert cert["dim_ker_delta0"] == cert["dim_im_delta1"]


def test_H_vanishes_exactly_only_for_1_to_2(cases):
    for key, d in cases.items():
        if key == "1->2":
            assert _is_zero(d["H_w"])
            assert _is_zero(d["H_u"])
            assert _is_zero(d["PG"])
        else:
            assert not _is_zero(d["H_w"])
            assert not _is_zero(d["H_u"])
            assert not _is_zero(d["PG"])
            assert ex.first_nonzero(d["H_u"]) is not None


def test_projected_gradient_identity(cases):
    for key, d in cases.items():
        nc = d["nc"]
        diff = ex._sub(d["PG"], ex._scale(ex.tr(d["H_w"]), nc * nc))
        assert _is_zero(diff), key


def test_midpoint_cancellation_1_to_2():
    cert = ex.midpoint_cancellation(1, 2)
    vals = cert["prolongated_values"]
    assert vals["interior_edges_zero"] == 4
    assert vals["interior_edges_nonzero"] == []
    assert vals["boundary_edges_nonzero"] == 8
    assert cert["vertex_divergence_all_zero"] is True
    assert sorted(cert["coarse_circulation"]) == ["-6", "-6", "6", "6"]


def test_circulation_closed_form_and_midpoint_stratum():
    # (1,3): odd ratio -> no midpoint offset, every interior offset fails
    cert3 = ex.circulation_prolongation(1, 3)
    assert cert3["midpoint_offsets"] == []
    assert cert3["max_abs_deviation_from_formula"] == "0"
    assert set(cert3["offset_values"]) == {
        "axis0_off1", "axis0_off2", "axis1_off1", "axis1_off2"}
    # (1,4): even ratio -> midpoint offset 2 survives exactly
    cert4 = ex.circulation_prolongation(1, 4)
    assert cert4["midpoint_offsets"] == [2]
    assert cert4["midpoint_values_all_zero"] is True
    assert cert4["max_abs_deviation_from_formula"] == "0"
    off1 = cert4["offset_values"]["axis0_off1"]
    off3 = cert4["offset_values"]["axis0_off3"]
    assert all(Fraction(v) != 0 for v in off1 + off3)
    assert all(Fraction(v) == 0 for v in cert4["offset_values"]["axis0_off2"])


def test_strata_isolate_midpoint_offset(cases):
    s14 = ex.stratum_certificate(cases["1->4"])
    # k1 edge-interior vertices at the midpoint offset carry no defect
    assert s14["k1_edge_int_off2"]["nonzero_rows"] == 0
    assert s14["k1_edge_int_off1"]["nonzero_rows"] == 4
    assert s14["k1_edge_int_off3"]["nonzero_rows"] == 4
    # face-interior vertices never carry the defect
    for key, d in cases.items():
        s = ex.stratum_certificate(d)
        assert s["k2_face_int"]["nonzero_rows"] == 0


def test_coexact_support_single_face_vs_spill(cases):
    sup12 = ex.coexact_support(cases["1->2"])
    assert all(s["own_face_only"] for s in sup12)
    sup24 = ex.coexact_support(cases["2->4"])
    assert not any(s["own_face_only"] for s in sup24)


def test_edge_regularity_conjecture(cases):
    # every nc = 1 complex is edge-regular (single cell, uniform degree);
    # every nc >= 2 complex is not -- matching the H = 0 pattern only
    # jointly with r = 2
    for key, d in cases.items():
        nc = d["nc"]
        assert d["edge_regular"] == (nc == 1), key
    # refined conjecture: H = 0 requires r = 2 AND edge-regularity;
    # (2,4) has r = 2 but is not edge-regular and fails
    d24 = cases["2->4"]
    assert d24["nf"] // d24["nc"] == 2
    assert d24["edge_regular"] is False


def test_q6_edge_degree_reference():
    ref = ex.q6_edge_degree_reference()
    assert ref["q6_n1"]["edge_regular"] is True
    assert ref["q6_n1"]["edge_face_degrees"] == {"5": 192}
    assert ref["q6_n2"]["edge_regular"] is False
    assert ref["q6_n2"]["edge_face_degrees"] == {"2": 960, "5": 384}


def test_skeleton_prolongation_kills_unweighted_defect(cases):
    # the skeleton (trace) prolongation makes the UNWEIGHTED defect
    # vanish identically for every tested pair -- the combinatorial
    # obstruction is removed; only the mass-weighted defect remains
    # (and it survives only at (1,2) among Whitney cases)
    # skeleton_probe is computed in build_report; recompute per case here
    for key, d in cases.items():
        probe = ex.skeleton_probe(d)
        assert probe["H_u_zero"] is True, key
        assert probe["H_u_fro_sq"] == "0", key
    # weighted defect of skeleton prolongation: zero at (1,2) only
    assert ex.skeleton_probe(cases["1->2"])["H_w_zero"] is True
    assert ex.skeleton_probe(cases["1->3"])["H_w_zero"] is False
    assert ex.skeleton_probe(cases["2->4"])["H_w_zero"] is False


def test_coexact_projection_solves_kernel_exception(cases):
    # P1' = coexact projection of Whitney P1: delta_0f P1' = 0 exactly
    # (algebra), hence H_w' = 0 for EVERY pair -- numerical certificate
    for key, d in cases.items():
        probe = ex.coexact_projection_probe(d)
        assert probe["delta0f_P1p_norm"] < 1e-9, key
        assert probe["H_w_prime_fro_norm"] < 1e-9, key


def test_exact_witness_values(cases):
    # exact rational witnesses, not floating point
    assert ex.first_nonzero(cases["1->3"]["H_u"])["value"] == "1/9"
    assert ex.first_nonzero(cases["1->4"]["H_u"])["value"] == "1/8"
    assert ex.first_nonzero(cases["2->4"]["H_u"])["value"] == "1/16"
