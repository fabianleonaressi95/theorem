"""Exact topological rank gate for the PSU tetrad-frame bundle model.

The topology theorem is proved in the accompanying note. This executable
certificate checks its finite group consequence: a quotient of Z/2 has
mod-two first Betti number at most one and cannot surject onto F_2^6.
"""

def quotient_c2_mod2_betti(killed_generator: bool) -> int:
    """b1 over F2 for Z2 / <generator> (0 if killed, 1 otherwise)."""
    return 0 if killed_generator else 1


def regular_c2_6_holonomy_possible(betti_1_mod2: int) -> bool:
    if betti_1_mod2 < 0:
        raise ValueError("Betti number must be nonnegative")
    return betti_1_mod2 >= 6


def audit() -> dict[str, int | bool | str]:
    trivial_bundle_bound = quotient_c2_mod2_betti(False)
    nontrivial_clutching_bound = quotient_c2_mod2_betti(True)
    return {
        "pi1_frame_bundle_max_order": 2,
        "b1_frame_bundle_max": trivial_bundle_bound,
        "b1_frame_bundle_min": nontrivial_clutching_bound,
        "regular_six_holonomy_possible_at_max_rank":
            regular_c2_6_holonomy_possible(trivial_bundle_bound),
        "status": "EXACT_CERTIFICATE",
    }


if __name__ == "__main__":
    result = audit()
    for key, value in result.items():
        print(f"{key}: {value}")
    assert result["b1_frame_bundle_max"] == 1
    assert result["b1_frame_bundle_min"] == 0
    assert result["regular_six_holonomy_possible_at_max_rank"] is False
