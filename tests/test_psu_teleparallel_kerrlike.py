from audits.psu_teleparallel_kerrlike import audit, full_torsion

def test_flat_oblate_reference_is_torsion_free():
    r=audit()
    assert r["flat_oblate_reference_torsion_max_abs"] < 1e-12

def test_throat_torsion_is_finite_and_sheet_rotation_flips():
    r=audit()
    assert r["throat_torsion_max_abs"] > 0
    assert r["sheet_even_sector_max_abs_error"] < 1e-13
    assert r["sheet_rotational_odd_sector_max_abs_error"] < 1e-13

def test_contorsion_reconstructs_torsion():
    r=audit()
    assert r["contorsion_antisymmetry_max_abs_error"] < 1e-13
    assert r["torsion_reconstruction_max_abs_error"] < 1e-13

def test_torsion_antisymmetry_in_form_indices():
    T=full_torsion(0.4,0.3,1.7,0.6,0.23,+1)
    for a in range(4):
        for b in range(4):
            for c in range(4):
                assert abs(T[(a,b,c)]+T[(a,c,b)]) < 1e-14
