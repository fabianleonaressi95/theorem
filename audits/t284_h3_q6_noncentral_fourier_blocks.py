"""T284: exact noncentral Fourier matrices for the rational 4D and 5D blocks.

The representations are the augmentation modules of the A5 actions on:
* five points (degree 4);
* six Sylow-5 subgroups (degree 5).

The C2 factor acts by +/- identity. Matrices are computed over Z, with
no floating-point arithmetic. The two 3D Galois-conjugate blocks over
Q(sqrt(5)) are deliberately left OPEN.
"""
from audits.t279_h3_q6_plaquette_intertwiner import (
    exact_h3_group, multiply, inverse_group, order_of_group_element,
    square_faces, build_orbit_intertwiner, edge_cells,
    boundary_times_intertwiner,
)
from audits.t280_h3_q6_induced_operator_algebra import matmul, transpose
from audits.t283_h3_q6_fourier_block_traces import audit as t283_audit


def add_scaled(total, matrix, scalar):
    for i in range(len(total)):
        for j in range(len(total)):
            total[i][j] += scalar * matrix[i][j]


def mat_equal(a, b):
    return len(a) == len(b) and all(
        len(x) == len(y) and x == y for x, y in zip(a, b)
    )


def standard_augmentation_matrix(permutation):
    """Matrix on sum-zero subspace, basis e_i-e_last, column convention."""
    n = len(permutation)
    d = n - 1
    return [
        [
            int(permutation[j] == i) - int(permutation[n - 1] == i)
            for j in range(d)
        ]
        for i in range(d)
    ]


def sylow5_subgroups(a5_elements):
    """All six cyclic order-five subgroups, as canonical sorted tuples."""
    subgroups = set()
    for p in a5_elements:
        if order_of_group_element((p, 0)) != 5:
            continue
        powers = []
        current = (0, 1, 2, 3, 4)
        for _ in range(5):
            powers.append(current)
            current = tuple(p[current[i]] for i in range(5))
        if current != (0, 1, 2, 3, 4):
            raise AssertionError("order-five element did not close at power five")
        subgroups.add(tuple(sorted(powers)))
    result = sorted(subgroups)
    if len(result) != 6:
        raise AssertionError(f"expected six Sylow-5 subgroups, got {len(result)}")
    if any(len(s) != 5 for s in result):
        raise AssertionError("a Sylow-5 subgroup has incorrect cardinality")
    return result


def conjugate_subgroup(subgroup, g):
    gi = inverse_group((g, 0))[0]
    return tuple(sorted(
        multiply(multiply((g, 0), (p, 0)), (gi, 0))[0]
        for p in subgroup
    ))


def verify_representation(elements, matrices):
    """Check rho(g)rho(h)=rho(gh) for every ordered pair in H3."""
    _, index, _ = exact_h3_group()
    for i, g in enumerate(elements):
        for j, h in enumerate(elements):
            k = index[multiply(g, h)]
            if not mat_equal(matmul(matrices[i], matrices[j]), matrices[k]):
                raise AssertionError(
                    f"representation law failed at group indices {(i, j, k)}"
                )
    return True


def audit():
    elements, index, _ = exact_h3_group()
    a5 = sorted({p for p, _ in elements})
    if len(a5) != 60:
        raise AssertionError("A5 projection does not have order 60")

    # Actual T280 Gram operator and its right-convolution coefficient row.
    faces = square_faces()
    face_lookup = {face: i for i, face in enumerate(faces)}
    _, T, _ = build_orbit_intertwiner(elements, faces, face_lookup)
    C = boundary_times_intertwiner(faces, face_lookup, edge_cells(), T)
    A = matmul(transpose(C), C)
    coefficients = A[0][:]
    if len(coefficients) != 120:
        raise AssertionError("wrong coefficient-vector length")

    # Degree four: A5 acting on five coordinate points.
    point_permutations = [tuple(p[i] for i in range(5)) for p, _ in elements]
    rho4 = [standard_augmentation_matrix(p) for p in point_permutations]

    # Degree five: A5 acting by conjugation on its six Sylow-5 subgroups.
    sylow = sylow5_subgroups(a5)
    sylow_index = {subgroup: i for i, subgroup in enumerate(sylow)}
    sylow_permutations = []
    for p, _ in elements:
        image = [sylow_index[conjugate_subgroup(subgroup, p)]
                 for subgroup in sylow]
        if sorted(image) != list(range(6)):
            raise AssertionError("conjugation did not permute the six Sylow subgroups")
        sylow_permutations.append(tuple(image))
    rho5 = [standard_augmentation_matrix(p) for p in sylow_permutations]

    block_data = []
    for label, rho, degree in (("4", rho4, 4), ("5", rho5, 5)):
        verify_representation(elements, rho)
        for parity, parity_label in ((0, "+"), (1, "-")):
            signed_coefficients = [
                coefficients[i] * (-1 if parity and elements[i][1] else 1)
                for i in range(120)
            ]
            block = [[0] * degree for _ in range(degree)]
            for coefficient, matrix in zip(signed_coefficients, rho):
                add_scaled(block, matrix, coefficient)
            trace = sum(block[i][i] for i in range(degree))
            block_data.append({
                "irrep": label,
                "C2_sign": parity_label,
                "degree": degree,
                "matrix": block,
                "trace": trace,
                "is_scalar_matrix": all(
                    block[i][j] == (trace // degree if i == j else 0)
                    for i in range(degree) for j in range(degree)
                ) and trace % degree == 0,
                "matrix_convention": "B = sum_g c(g) rho(g), column-vector representations",
            })

    expected = {
        (item["irrep"], item["C2_sign"]): item["trace_rho_A"]
        for item in t283_audit()["irreducible_fourier_trace_blocks"]
    }
    for block in block_data:
        target = expected[(block["irrep"], block["C2_sign"])]
        if target["sqrt5"] != "0" or target["rational"] != str(block["trace"]):
            raise AssertionError(
                f"Fourier matrix trace disagrees with T283 for "
                f"{block['irrep']} {block['C2_sign']}: "
                f"{block['trace']} != {target}"
            )

    return {
        "group": "H3 = A5 x C2",
        "operator": "A = T^T D2^T D2 T = sum_g c(g) R(g)",
        "coefficient_convention": "c(g)=A[e,g]; block convention B_rho=sum_g c(g)rho(g)",
        "degree4_model": "augmentation subspace of the natural A5 action on five points",
        "degree5_model": "augmentation subspace of the conjugation action on six Sylow-5 subgroups",
        "sylow5_subgroup_count": len(sylow),
        "representation_laws_checked_for_all_group_pairs": True,
        "blocks": block_data,
        "trace_crosscheck_against_T283": True,
        "limitations": {
            "degree3_Galois_conjugate_matrices_over_Qsqrt5": "OPEN",
            "full_spectral_decomposition_and_eigenspaces": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_NONCENTRAL_FOURIER_MATRIX_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
