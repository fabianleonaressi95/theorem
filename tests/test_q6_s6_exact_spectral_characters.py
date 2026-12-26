from scripts.audits.q6_s6_exact_spectral_characters import (
    exact_scalar_q6_s6_spectral_audit,
)


def test_exact_s6_spectral_decomposition_dimensions():
    report = exact_scalar_q6_s6_spectral_audit()
    assert report["status"] == "EXACT_S6_ISOTYPIC_SPECTRAL_DECOMPOSITION"
    operators = report["operators"]
    assert [v["multiplicity"] for v in operators["L0_graph"].values()] == [
        1, 6, 15, 20, 15, 6, 1
    ]
    assert [v["multiplicity"] for v in operators["L1_cellular_1_forms"].values()] == [
        6, 30, 60, 60, 30, 6
    ]
    assert [v["multiplicity"] for v in operators["L2_2_skeleton"].values()] == [
        111, 15, 40, 45, 24, 5
    ]
    assert [v["multiplicity"] for v in operators["L2_full_cube"].values()] == [
        15, 60, 90, 60, 15
    ]


def test_each_spectral_sector_is_exactly_decomposed_into_s6_irreducibles():
    report = exact_scalar_q6_s6_spectral_audit()
    for sectors in report["operators"].values():
        for sector in sectors.values():
            assert sum(
                item["multiplicity"] * item["irrep_dimension"]
                for item in sector["s6_irreducibles"].values()
            ) == sector["multiplicity"]
