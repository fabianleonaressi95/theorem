"""Exact T281 audit: right group-algebra coordinates and central projection."""
from fractions import Fraction
from audits.t279_h3_q6_plaquette_intertwiner import (
    exact_h3_group, multiply, inverse_group, square_faces,
    build_orbit_intertwiner, edge_cells, boundary_times_intertwiner,
)
from audits.t280_h3_q6_induced_operator_algebra import matmul, transpose

def audit():
    elements, index, _ = exact_h3_group()
    faces = square_faces()
    lookup = {face: i for i, face in enumerate(faces)}
    _, T, _ = build_orbit_intertwiner(elements, faces, lookup)
    C = boundary_times_intertwiner(faces, lookup, edge_cells(), T)
    A = matmul(transpose(C), C)
    n = len(elements)
    coeff = [A[0][j] for j in range(n)]
    reconstruction = all(
        A[i][j] == coeff[index[multiply(inverse_group(x), y)]]
        for i, x in enumerate(elements) for j, y in enumerate(elements)
    )
    unseen = set(elements)
    classes = []
    while unseen:
        g0 = min(unseen, key=index.__getitem__)
        cls = {multiply(multiply(g, g0), inverse_group(g)) for g in elements}
        classes.append(sorted(cls, key=index.__getitem__))
        unseen.difference_update(cls)
    central = [Fraction(0) for _ in elements]
    rows, is_central = [], True
    for k, cls in enumerate(classes):
        vals = [coeff[index[g]] for g in cls]
        const = len(set(vals)) == 1
        is_central = is_central and const
        avg = Fraction(sum(vals), len(vals))
        for g in cls:
            central[index[g]] = avg
        rows.append({"class": k, "size": len(cls), "coefficient_min": min(vals),
                     "coefficient_max": max(vals), "distinct_coefficients": len(set(vals)),
                     "central_average": str(avg), "constant_on_class": const})
    residual = [Fraction(coeff[i]) - central[i] for i in range(n)]
    return {
        "group": "H3=A5 x C2", "order": n,
        "commutant": {"identification": "End_H3(Q[H3]_left) = Q[H3]_right",
                      "dimension": n, "coordinates": "c(g)=A[e,g]",
                      "exact_reconstruction": reconstruction,
                      "nonzero_coefficients": sum(x != 0 for x in coeff)},
        "center": {"dimension": len(classes), "class_sizes": [len(c) for c in classes],
                   "A_is_central": is_central, "central_projection": "class-average in Q",
                   "central_nonzero_coefficients": sum(x != 0 for x in central),
                   "noncentral_residual_nonzero_coefficients": sum(x != 0 for x in residual),
                   "classes": rows},
        "status": {"full_commutant_identification": "PROVED",
                   "A_right_convolution_expansion": "EXACT_CERTIFICATE" if reconstruction else "FAILED",
                   "A_central": "EXACT_CERTIFICATE" if is_central else "REFUTED",
                   "central_decomposition": "EXACT_RATIONAL", "target_filter": "OPEN"},
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
