"""T297: exact relative position of the two DH5 kernels in the common A5 basis."""
from __future__ import annotations
import json
import sympy as sp
from audits.t296_dh5_kernel_involution_eigenspaces import audit as t296_audit

def matrix_from_rows(rows):
    return sp.Matrix([[sp.Rational(value) for value in row] for row in rows])

def audit():
    source = t296_audit()
    blocks = {row["C2_sign"]: row for row in source["blocks"]}
    K_plus = matrix_from_rows(blocks["+"]["kernel_basis"])
    K_minus = matrix_from_rows(blocks["-"]["kernel_basis"])
    if K_plus.cols != 2 or K_minus.cols != 3:
        raise AssertionError("Unexpected DH5 kernel dimensions")
    if K_plus.rows != 5 or K_minus.rows != 5:
        raise AssertionError("The kernels are not expressed in the same 5D basis")
    combined = K_plus.row_join(K_minus)
    combined_rank = int(combined.rank())
    determinant = sp.factor(combined.det())
    intersection_dimension = K_plus.cols + K_minus.cols - combined_rank
    if combined_rank != 5 or determinant == 0:
        raise AssertionError("The two DH5 kernels do not span the common 5D space")
    if intersection_dimension != 0:
        raise AssertionError("The two DH5 kernels have nontrivial intersection")
    inverse = combined.inv()
    if combined * inverse != sp.eye(5):
        raise AssertionError("Exact direct-sum coordinate map failed")
    generator = source["common_stabilizer_generator"]
    if generator["A5_coordinate_permutation"] != list(range(5)):
        raise AssertionError("The common stabilizer is not central in the A5 factor")
    if generator["C2_bit"] != 1:
        raise AssertionError("Unexpected common stabilizer generator")
    return {
        "task": "T297_DH5_KERNEL_COMPLEMENTARITY",
        "ambient_A5_augmentation_dimension": 5,
        "kernel_dimensions": {"+": K_plus.cols, "-": K_minus.cols},
        "concatenated_basis_rank": combined_rank,
        "intersection_dimension": intersection_dimension,
        "concatenated_basis_determinant": str(determinant),
        "direct_sum": "Q^5 = K_plus direct_sum K_minus (as vector spaces)",
        "coordinate_inverse": [[str(inverse[i,j]) for j in range(5)] for i in range(5)],
        "central_C2_action": {"plus_sector": "+I_5", "minus_sector": "-I_5"},
        "equivariance_warning": (
            "This is a vector-space direct sum after identifying the two "
            "degree-five A5 augmentation spaces by their common basis. It is "
            "not an A5-submodule decomposition: neither kernel is invariant "
            "under the full A5 action."
        ),
        "status": "PASS_T297_EXACT_COMPLEMENTARITY",
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
