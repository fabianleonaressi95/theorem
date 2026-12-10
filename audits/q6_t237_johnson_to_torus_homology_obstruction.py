"""T237 exact no-go: Johnson surface H1 cannot inject into torus-interface H1."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.q6_t228_nonorientable_johnson_surface import audit as audit_t228
from audits.q6_t235_cellular_psu_throat_target import audit as audit_t235


def audit():
    source = audit_t228()
    target = audit_t235()

    assert source["integral_homology"]["H1"] == "Z^11 + Z/2"
    assert source["integral_homology"]["H2"] == "0"
    assert source["boundary2_snf"]["rank"] == 60
    assert source["boundary2_snf"]["invariants"].count(1) == 59
    assert source["boundary2_snf"]["invariants"].count(2) == 1

    assert target["interface_cell_dimensions"] == [2, 5, 4, 1]
    assert target["betti_numbers"] == [1, 2, 1, 0, 0]
    assert target["relative_interface_homology_zero_by_deformation_retraction"]

    source_free_rank = 11
    source_torsion_order = 2
    target_h1_rank = target["betti_numbers"][1]
    minimum_free_kernel_rank = source_free_rank - target_h1_rank

    assert minimum_free_kernel_rank == 9
    assert source_torsion_order == 2  # maps trivially to torsion-free Z^2

    return {
        "source_H1": "Z^11 + Z/2",
        "target_interface_H1": "Z^2",
        "target_H1_rank": target_h1_rank,
        "minimum_free_kernel_rank": minimum_free_kernel_rank,
        "torsion_subgroup_forced_into_kernel": "Z/2",
        "kernel_contains": "Z^9 + Z/2",
        "homology_injective_map_exists": False,
        "edge_injective_graph_map_ruled_out": False,
        "larger_target_or_selected_quotient_required": True,
        "status": "EXACT_CERTIFICATE: no homology-injective Johnson-surface-to-torus-interface map",
    }


if __name__ == "__main__":
    print(audit())
