"""T283: exact character/Fourier traces of the T280 operator on H3 blocks.

Computes tr(rho(A)) and the scalar of the central projection on each
irreducible complex block. Full noncentral matrix entries remain OPEN.
All arithmetic is exact in Q(sqrt(5)).
"""
from fractions import Fraction as F

from audits.t279_h3_q6_plaquette_intertwiner import (
    exact_h3_group, multiply, inverse_group, order_of_group_element,
    square_faces, build_orbit_intertwiner, edge_cells,
    boundary_times_intertwiner,
)
from audits.t280_h3_q6_induced_operator_algebra import transpose, matmul

Z = (F(0), F(0))


def q(a=0, b=0):
    return F(a), F(b)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def scale(k, x):
    return k * x[0], k * x[1]


def fmt(x):
    return {"rational": str(x[0]), "sqrt5": str(x[1])}


def a5_conjugacy_classes(elements):
    """Return the five A5 classes, computed in A5 rather than inferred
    from arbitrary representatives of A5 x C2 classes.
    """
    a5 = sorted({p for p, _ in elements})
    if len(a5) != 60:
        raise AssertionError(f"projection to A5 has size {len(a5)}, not 60")
    unseen = set(a5)
    classes = []
    while unseen:
        representative = min(unseen)
        inv_rep = inverse_group((representative, 0))[0]
        cls = {
            multiply(multiply((g, 0), (representative, 0)),
                     (inverse_group((g, 0))[0], 0))[0]
            for g in a5
        }
        if not cls <= unseen:
            raise AssertionError("A5 conjugacy classes overlap")
        classes.append((representative, cls))
        unseen.difference_update(cls)

    # Order classes by element order, then by their canonical representative.
    classes.sort(key=lambda item: (
        order_of_group_element((item[0], 0)), item[0]
    ))
    expected_sizes = [1, 15, 20, 12, 12]
    if sorted(len(cls) for _, cls in classes) != sorted(expected_sizes):
        raise AssertionError(
            f"wrong A5 class sizes: {sorted(len(cls) for _, cls in classes)}"
        )
    labels = ("1", "2", "3", "5a", "5b")
    if len(classes) != len(labels):
        raise AssertionError(f"expected five A5 classes, got {len(classes)}")
    label_of = {}
    for label, (_, cls) in zip(labels, classes):
        for p in cls:
            label_of[p] = label
    return classes, label_of


def h3_conjugacy_classes(elements, index):
    """Compute all H3 classes directly and identify them by (A5 class,C2)."""
    unseen = set(elements)
    classes = []
    while unseen:
        representative = min(unseen, key=index.__getitem__)
        cls = {
            multiply(multiply(g, representative), inverse_group(g))
            for g in elements
        }
        if not cls <= unseen:
            raise AssertionError("H3 conjugacy classes overlap")
        classes.append(sorted(cls, key=index.__getitem__))
        unseen.difference_update(cls)
    return classes


def audit():
    elements, index, _ = exact_h3_group()
    a5_classes, a5_label = a5_conjugacy_classes(elements)
    classes = h3_conjugacy_classes(elements, index)

    by_signature = {}
    for cls in classes:
        signatures = {(a5_label[p], b) for p, b in cls}
        if len(signatures) != 1:
            raise AssertionError(
                f"H3 class is not contained in one A5-class x C2 sector: {signatures}"
            )
        signature = next(iter(signatures))
        if signature in by_signature:
            raise AssertionError(f"duplicate H3 class signature: {signature}")
        by_signature[signature] = cls

    expected_signatures = {
        (a5_type, bit)
        for a5_type in ("1", "2", "3", "5a", "5b")
        for bit in (0, 1)
    }
    if set(by_signature) != expected_signatures:
        missing = sorted(expected_signatures - set(by_signature))
        extra = sorted(set(by_signature) - expected_signatures)
        raise AssertionError(
            f"H3 class signature mismatch; missing={missing}, extra={extra}"
        )

    expected_a5_sizes = {"1": 1, "2": 15, "3": 20, "5a": 12, "5b": 12}
    for label, cls in a5_classes:
        actual_label = a5_label[label]
        if len(cls) != expected_a5_sizes[actual_label]:
            raise AssertionError(f"wrong size for A5 class {actual_label}")
    for (a5_type, bit), cls in by_signature.items():
        expected = expected_a5_sizes[a5_type]
        if len(cls) != expected:
            raise AssertionError(
                f"wrong size for H3 class {(a5_type, bit)}: {len(cls)}"
            )

    faces = square_faces()
    lookup = {face: i for i, face in enumerate(faces)}
    _, T, _ = build_orbit_intertwiner(elements, faces, lookup)
    C = boundary_times_intertwiner(faces, lookup, edge_cells(), T)
    A = matmul(transpose(C), C)
    coeff = [A[0][j] for j in range(120)]

    # Character values in Q(sqrt(5)); columns 1,2,3,5a,5b.
    phi = q(F(1, 2), F(1, 2))
    phibar = q(F(1, 2), F(-1, 2))
    chars = {
        "1": [q(1), q(1), q(1), q(1), q(1)],
        "3": [q(3), q(-1), q(0), phi, phibar],
        "3'": [q(3), q(-1), q(0), phibar, phi],
        "4": [q(4), q(0), q(1), q(-1), q(-1)],
        "5": [q(5), q(1), q(-1), q(0), q(0)],
    }
    class_type_order = ("1", "2", "3", "5a", "5b")

    blocks = []
    for name, row in chars.items():
        for parity in (0, 1):
            trace = Z
            for typ in class_type_order:
                for bit in (0, 1):
                    cls = by_signature[(typ, bit)]
                    chi = row[class_type_order.index(typ)]
                    if parity and bit:
                        chi = scale(F(-1), chi)
                    coeff_sum = sum(coeff[index[g]] for g in cls)
                    trace = add(trace, scale(F(coeff_sum), chi))
            degree = int(row[0][0])
            scalar = scale(F(1, degree), trace)
            blocks.append({
                "irrep": name,
                "C2_sign": "+" if parity == 0 else "-",
                "degree": degree,
                "trace_rho_A": fmt(trace),
                "central_projection_scalar": fmt(scalar),
                "trace_identity": "tr(rho(A)) = degree * central scalar",
            })

    return {
        "group": "A5 x C2",
        "operator": "A=T^T D2^T D2 T",
        "method": "exact character transform; no floating-point arithmetic",
        "a5_conjugacy_classes": [
            {"A5_type": label, "size": len(cls)}
            for label, cls in zip(
                ("1", "2", "3", "5a", "5b"),
                [cls for _, cls in a5_classes],
            )
        ],
        "classes": [
            {"A5_type": typ, "C2_bit": bit,
             "size": len(by_signature[(typ, bit)])}
            for typ in class_type_order for bit in (0, 1)
        ],
        "irreducible_fourier_trace_blocks": blocks,
        "rational_block_interpretation": {
            "1D": "two Q blocks, C2 signs +/-",
            "3D": "two embeddings of each of two sign copies of M3(Q(sqrt(5))); 3 and 3' are Galois conjugates",
            "4D": "two M4(Q) blocks, C2 signs +/-",
            "5D": "two M5(Q) blocks, C2 signs +/-",
        },
        "limitations": {
            "full_noncentral_representation_matrices": "OPEN",
            "eigenvalues_of_each_noncentral_block": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_CHARACTER_TRACE_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
