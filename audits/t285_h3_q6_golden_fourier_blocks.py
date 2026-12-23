"""T285: exact 3D golden-field Fourier matrices for H3 = A5 x C2.

Constructs the two Galois-conjugate 3D representations over Q(sqrt(5))
from the A5 action on the 12 left cosets of a Sylow-5 subgroup.
Character projectors isolate the two multiplicity-one 3D summands.
All arithmetic is exact in Q(sqrt(5)); no floating-point arithmetic.
"""
from fractions import Fraction as F
from itertools import combinations

from audits.t279_h3_q6_plaquette_intertwiner import (
    exact_h3_group, multiply, order_of_group_element,
    square_faces, build_orbit_intertwiner, edge_cells,
    boundary_times_intertwiner,
)
from audits.t280_h3_q6_induced_operator_algebra import matmul, transpose
from audits.t283_h3_q6_fourier_block_traces import (
    audit as t283_audit, a5_conjugacy_classes,
)


# Elements are pairs (a,b) representing a+b*sqrt(5).
ZERO = (F(0), F(0))
ONE = (F(1), F(0))
PHI = (F(1, 2), F(1, 2))
PHIBAR = (F(1, 2), F(-1, 2))


def qadd(x, y):
    return x[0] + y[0], x[1] + y[1]


def qneg(x):
    return -x[0], -x[1]


def qsub(x, y):
    return qadd(x, qneg(y))


def qmul(x, y):
    return x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def qscale(k, x):
    return k * x[0], k * x[1]


def qinv(x):
    norm = x[0] * x[0] - 5 * x[1] * x[1]
    if norm == 0:
        raise ZeroDivisionError("zero norm in Q(sqrt(5))")
    return x[0] / norm, -x[1] / norm


def qzero(x):
    return x == ZERO



def qmatmul(a, b):
    rows, inner, cols = len(a), len(b), len(b[0])
    result = [[ZERO for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            value = ZERO
            for k in range(inner):
                value = qadd(value, qmul(a[i][k], b[k][j]))
            result[i][j] = value
    return result


def matrix_rank(matrix):
    if not matrix:
        return 0
    a = [row[:] for row in matrix]
    rows, cols = len(a), len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows)
                      if not qzero(a[r][col])), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        inv = qinv(a[pivot_row][col])
        a[pivot_row] = [qmul(inv, x) for x in a[pivot_row]]
        for r in range(rows):
            if r == pivot_row or qzero(a[r][col]):
                continue
            factor = a[r][col]
            a[r] = [qsub(a[r][j], qmul(factor, a[pivot_row][j]))
                    for j in range(cols)]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def solve_square(matrix, vector):
    n = len(matrix)
    a = [matrix[i][:] + [vector[i]] for i in range(n)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if not qzero(a[r][col])), None)
        if pivot is None:
            raise ValueError("singular coordinate minor")
        a[col], a[pivot] = a[pivot], a[col]
        inv = qinv(a[col][col])
        a[col] = [qmul(inv, x) for x in a[col]]
        for r in range(n):
            if r == col:
                continue
            factor = a[r][col]
            if qzero(factor):
                continue
            a[r] = [qsub(a[r][j], qmul(factor, a[col][j]))
                    for j in range(n + 1)]
    return [a[i][n] for i in range(n)]


def sylow5_subgroup(a5_elements):
    for p in a5_elements:
        if order_of_group_element((p, 0)) == 5:
            powers = []
            current = (0, 1, 2, 3, 4)
            for _ in range(5):
                powers.append(current)
                current = tuple(p[current[i]] for i in range(5))
            if current != (0, 1, 2, 3, 4):
                raise AssertionError("order-five generator failed to close")
            return frozenset(powers)
    raise AssertionError("no order-five element found")


def left_cosets(a5_elements, subgroup):
    unseen = set(a5_elements)
    cosets = []
    while unseen:
        representative = min(unseen)
        coset = frozenset(
            multiply((representative, 0), (h, 0))[0] for h in subgroup
        )
        if len(coset) != 5:
            raise AssertionError("Sylow subgroup coset has wrong size")
        cosets.append(coset)
        unseen.difference_update(coset)
    cosets.sort(key=lambda c: tuple(sorted(c)))
    if len(cosets) != 12 or set.union(set(), *[set(c) for c in cosets]) != set(a5_elements):
        raise AssertionError("left cosets do not partition A5 into twelve sets")
    return cosets


def permutation_actions(elements, cosets):
    lookup = {coset: i for i, coset in enumerate(cosets)}
    actions = []
    for p, _ in elements:
        image = []
        for coset in cosets:
            translated = frozenset(multiply((p, 0), (g, 0))[0] for g in coset)
            image.append(lookup[translated])
        if sorted(image) != list(range(12)):
            raise AssertionError("A5 action is not a permutation of twelve cosets")
        actions.append(tuple(image))
    return actions


def character_projector(actions, labels, character, degree):
    """P=(degree/60) sum_g chi(g) rho(g), with column permutation matrices."""
    n = 12
    projector = [[ZERO for _ in range(n)] for _ in range(n)]
    for action, label in zip(actions, labels):
        chi = character[label]
        for source, target in enumerate(action):
            projector[target][source] = qadd(projector[target][source], chi)
    factor = F(degree, 60)
    return [[qscale(factor, entry) for entry in row] for row in projector]


def independent_columns(projector, expected_rank=3):
    chosen = []
    for j in range(len(projector[0])):
        candidate = chosen + [j]
        sub = [[row[k] for k in candidate] for row in projector]
        if matrix_rank(sub) > len(chosen):
            chosen.append(j)
        if len(chosen) == expected_rank:
            break
    if len(chosen) != expected_rank:
        raise AssertionError(f"projector rank below {expected_rank}")
    return [[row[j] for j in chosen] for row in projector], chosen


def coordinate_rows(basis):
    for rows in combinations(range(len(basis)), 3):
        minor = [[basis[i][j] for j in range(3)] for i in rows]
        if matrix_rank(minor) == 3:
            return rows, minor
    raise AssertionError("could not find an invertible 3x3 coordinate minor")


def representation_matrices(actions, basis):
    rows, minor = coordinate_rows(basis)
    matrices = []
    for action in actions:
        columns = []
        for j in range(3):
            transformed = [basis[action_inv][j] for action_inv in range(12)]
            # rho(g) sends e_i to e_action[i], so (rho(g)B)[r,j]=B[action^{-1}(r),j].
            inverse_action = [0] * 12
            for source, target in enumerate(action):
                inverse_action[target] = source
            transformed = [basis[inverse_action[r]][j] for r in range(12)]
            coords = solve_square(minor, [transformed[r] for r in rows])
            # Verify equality in all twelve coordinates, not only the pivot rows.
            for r in range(12):
                reconstructed = ZERO
                for k in range(3):
                    reconstructed = qadd(reconstructed, qmul(basis[r][k], coords[k]))
                if reconstructed != transformed[r]:
                    raise AssertionError("projected subspace is not invariant")
            columns.append(coords)
        matrices.append([[columns[j][i] for j in range(3)] for i in range(3)])
    return matrices


def verify_representation(elements, matrices):
    from audits.t279_h3_q6_plaquette_intertwiner import exact_h3_group
    _, index, _ = exact_h3_group()
    for i, g in enumerate(elements):
        for j, h in enumerate(elements):
            k = index[multiply(g, h)]
            product = qmatmul(matrices[i], matrices[j])
            if product != matrices[k]:
                raise AssertionError(f"3D representation law failed at {(i, j, k)}")


def add_scaled(total, matrix, scalar):
    for i in range(3):
        for j in range(3):
            total[i][j] = qadd(total[i][j], qscale(scalar, matrix[i][j]))


def fourier_block(coefficients, elements, matrices, parity):
    result = [[ZERO for _ in range(3)] for _ in range(3)]
    for coefficient, (p, bit), rho in zip(coefficients, elements, matrices):
        signed = -coefficient if parity and bit else coefficient
        add_scaled(result, rho, F(signed))
    return result


def trace_matrix(matrix):
    result = ZERO
    for i in range(3):
        result = qadd(result, matrix[i][i])
    return result


def fmt(x):
    return {"rational": str(x[0]), "sqrt5": str(x[1])}


def audit():
    elements, index, _ = exact_h3_group()
    a5 = sorted({p for p, _ in elements})
    classes, class_label = a5_conjugacy_classes(elements)
    subgroup = sylow5_subgroup(a5)
    cosets = left_cosets(a5, subgroup)
    actions = permutation_actions(elements, cosets)
    # The projector is an A5 sum over 60 elements, not the duplicated
    # 120-element H3 list. Keep the full action list for later H3 blocks.
    a5_indices = [i for i, (p, bit) in enumerate(elements) if bit == 0]
    a5_actions = [actions[i] for i in a5_indices]
    labels = [class_label[elements[i][0]] for i in a5_indices]

    characters = {
        "3": {
            "1": (F(3), F(0)), "2": (F(-1), F(0)),
            "3": ZERO, "5a": PHI, "5b": PHIBAR,
        },
        "3_galois": {
            "1": (F(3), F(0)), "2": (F(-1), F(0)),
            "3": ZERO, "5a": PHIBAR, "5b": PHI,
        },
    }

    projectors = {}
    bases = {}
    matrices_by_irrep = {}
    for name, character in characters.items():
        projector = character_projector(a5_actions, labels, character, 3)
        # Exact idempotence and rank are checked before extracting a basis.
        square = qmatmul(projector, projector)
        if square != projector:
            raise AssertionError(f"{name} character projector is not idempotent")
        if matrix_rank(projector) != 3:
            raise AssertionError(f"{name} projector does not have rank three")
        basis, selected = independent_columns(projector)
        matrices = representation_matrices(actions, basis)
        verify_representation(elements, matrices)
        projectors[name] = projector
        bases[name] = {"columns": selected, "basis": basis}
        matrices_by_irrep[name] = matrices

    # Distinct Galois projectors must be orthogonal and sum to a rank-six projector.
    p3, p3g = projectors["3"], projectors["3_galois"]
    product = qmatmul(p3, p3g)
    if any(not qzero(x) for row in product for x in row):
        raise AssertionError("Galois-conjugate character projectors are not orthogonal")

    faces = square_faces()
    face_lookup = {face: i for i, face in enumerate(faces)}
    _, T, _ = build_orbit_intertwiner(elements, faces, face_lookup)
    C = boundary_times_intertwiner(faces, face_lookup, edge_cells(), T)
    A = matmul(transpose(C), C)
    coefficients = A[0][:]
    if len(coefficients) != 120:
        raise AssertionError("wrong H3 coefficient vector length")

    blocks = []
    expected = {
        (item["irrep"], item["C2_sign"]): item["trace_rho_A"]
        for item in t283_audit()["irreducible_fourier_trace_blocks"]
    }
    for name, matrices in matrices_by_irrep.items():
        public_name = "3" if name == "3" else "3'"
        for parity, sign in ((0, "+"), (1, "-")):
            block = fourier_block(coefficients, elements, matrices, parity)
            trace = trace_matrix(block)
            target = expected[(public_name, sign)]
            if fmt(trace) != target:
                raise AssertionError(
                    f"{public_name} {sign} trace mismatch: {fmt(trace)} != {target}"
                )
            blocks.append({
                "irrep": public_name,
                "C2_sign": sign,
                "degree": 3,
                "matrix": [[fmt(x) for x in row] for row in block],
                "trace": fmt(trace),
                "matrix_convention": "B=sum_g c(g)rho(g), column-vector action on left cosets",
            })

    return {
        "group": "H3 = A5 x C2",
        "construction": "A5 left action on twelve cosets of a Sylow-5 subgroup; exact character projectors isolate multiplicity-one 3 and 3' summands",
        "field": "Q(sqrt(5))",
        "left_cosets": len(cosets),
        "character_projector_ranks": {
            name: matrix_rank(projectors[name]) for name in projectors
        },
        "character_projectors_idempotent": True,
        "galois_projectors_orthogonal": True,
        "representation_laws_checked_for_all_120x120_pairs": True,
        "blocks": blocks,
        "trace_crosscheck_against_T283": True,
        "limitations": {
            "spectral_decomposition_and_eigenspaces": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_GOLDEN_FIELD_NONCENTRAL_FOURIER_MATRIX_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
