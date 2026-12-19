import numpy as np
from scripts.audit_q6_psu_antitwin_fourth_moment_blocks import audit

def test_fourth_moment_at_psu_mixed_blocks():
    r=audit()
    assert r["basis_order"] == ["1","7_AT_throat","7_PSU","49_mixed"]
    w=r["STF_evaluation_sector_weights"]
    assert np.allclose(w,[0,0.37187856597,0.42662092823,0.20150050580],atol=2e-9)
    b=r["full_fourth_moment_node_kernel"]["relative_block_frobenius_norms"]
    assert b[1][1] > 0.5
    assert b[1][2] < 1e-12 and b[1][3] < 1e-12
    assert b[2][3] > 0.39
    assert r["full_fourth_moment_node_kernel"]["symmetry_residual"] < 1e-8
