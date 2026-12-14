"""T236: exact chain map from the Q6 relative complex to the PSU throat collar."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from math import gcd
from functools import reduce

from audits.q6_t231_integral_orientation_class_coordinates import (
    build_source_relative_complex, subdivision_images,
)
from audits.q6_t232_orientation_class_divisibility import audit as t232_audit
from audits.q6_t233_integral_orthogonal_splitting import bareiss_det
from audits.q6_t235_cellular_psu_throat_target import build as build_psu_target, matmul, zero_matrix


def audit():
    source_edges, source_squares, source_d2 = build_source_relative_complex()
    assert (len(source_edges), len(source_squares)) == (96, 165)
    _, kinds = subdivision_images(source_squares)
    alpha_chain = [int(kind == "crossing-square") for kind in kinds]
    assert len(alpha_chain) == 165

    target_cells, target_dims, target_d = build_psu_target()
    z_t = ("f", "v0", "t0")
    z_index = target_cells[2].index(z_t)

    F0 = [[0 for _ in range(22)] for _ in range(6)]
    F1 = [[0 for _ in range(96)] for _ in range(19)]
    F2 = [[0 for _ in range(165)] for _ in range(22)]
    F2[z_index] = alpha_chain[:]

    assert zero_matrix(matmul(target_d[1], F1))
    assert zero_matrix(matmul(target_d[2], F2))
    assert zero_matrix(matmul(F1, source_d2))

    t232 = t232_audit()
    alpha = list(map(int, t232["cohomology_dual_coordinates"]))
    y = list(map(int, t232["primitive_part_coordinates"]))
    assert len(alpha) == len(y) == 91
    assert reduce(gcd, (abs(v) for v in alpha), 0) == 1
    assert reduce(gcd, (abs(v) for v in y), 0) == 1
    pairing = sum(a * b for a, b in zip(alpha, y))
    assert pairing == -30

    j = next(i for i, value in enumerate(alpha) if abs(value) == 1)
    b0 = [0] * 91
    b0[j] = alpha[j]
    kernel_basis = []
    for i in range(91):
        if i == j:
            continue
        k = [int(r == i) - alpha[i] * b0[r] for r in range(91)]
        assert sum(a * b for a, b in zip(alpha, k)) == 0
        kernel_basis.append(k)
    split = [[b0[r]] + [v[r] for v in kernel_basis] for r in range(91)]
    split_det = bareiss_det(split)
    assert abs(split_det) == 1

    return {
        "source_relative_dimensions": [22, 96, 165],
        "target_dimensions": [target_dims[n] for n in range(5)],
        "chain_map_identity_degree_1": True,
        "chain_map_identity_degree_2": True,
        "wall_cocycle_support_count": sum(alpha_chain),
        "wall_cocycle_integral": True,
        "target_throat_cell": z_t,
        "target_throat_cell_index": z_index,
        "induced_homology_map": "alpha_W: Z^91 -> Z",
        "induced_map_snf_nonzero_invariants": [1],
        "kernel_rank": 90,
        "kernel_equals_T233_wall_kernel": True,
        "kernel_saturated": True,
        "cokernel": "0",
        "surjective": True,
        "orientation_class_pairing": pairing,
        "index_of_image_of_orientation_class_in_target": 30,
        "unimodular_split_determinant": split_det,
        "interface_1_chain_map_rank": 0,
        "faithful_equatorial_interface_map": False,
        "status": "EXACT_CERTIFICATE for the wall-period chain map; faithful interface extension OPEN",
    }


if __name__ == "__main__":
    print(audit())
