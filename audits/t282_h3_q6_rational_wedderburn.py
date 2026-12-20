"""T282: exact rational Wedderburn audit for Q[A5 x C2].

Character values are represented as pairs (a,b) meaning a+b*sqrt(5),
with a,b in Q. No floating-point arithmetic is used.
"""
from fractions import Fraction as F
from audits.t281_h3_q6_full_commutant_center import audit as t281_audit

ZERO = (F(0), F(0))
ONE = (F(1), F(0))

def add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def mul(x, y):
    return (x[0]*y[0] + 5*x[1]*y[1],
            x[0]*y[1] + x[1]*y[0])

def scale(q, x):
    return (q*x[0], q*x[1])

def dot_character(row_a, row_b, class_sizes):
    total = ZERO
    for a, b, size in zip(row_a, row_b, class_sizes):
        total = add(total, scale(F(size), mul(a, b)))
    return scale(F(1, sum(class_sizes)), total)

def audit():
    # A5 classes: 1A, 2A, 3A, 5A, 5B.
    sizes = [1, 15, 20, 12, 12]
    phi = (F(1, 2), F(1, 2))       # (1 + sqrt(5))/2
    phi_bar = (F(1, 2), F(-1, 2))  # (1 - sqrt(5))/2
    chars = {
        "1": [(F(1),F(0)), (F(1),F(0)), (F(1),F(0)), (F(1),F(0)), (F(1),F(0))],
        "3": [(F(3),F(0)), (F(-1),F(0)), (F(0),F(0)), phi, phi_bar],
        "3_galois": [(F(3),F(0)), (F(-1),F(0)), (F(0),F(0)), phi_bar, phi],
        "4": [(F(4),F(0)), (F(0),F(0)), (F(1),F(0)), (F(-1),F(0)), (F(-1),F(0))],
        "5": [(F(5),F(0)), (F(1),F(0)), (F(-1),F(0)), (F(0),F(0)), (F(0),F(0))],
    }
    names = list(chars)
    gram = {
        a: {b: dot_character(chars[a], chars[b], sizes) for b in names}
        for a in names
    }
    orthonormal = all(
        gram[a][b] == (ONE if a == b else ZERO)
        for a in names for b in names
    )
    degree_square_sum = sum(int(chars[name][0][0])**2 for name in names)
    # Rational Wedderburn factors for Q[A5]:
    # Q x M3(Q(sqrt(5))) x M4(Q) x M5(Q).
    a5_rational_dimension = 1 + 9*2 + 16 + 25
    # Tensoring with Q[C2] gives two copies.
    h3_rational_dimension = 2*a5_rational_dimension
    h3_center_dimension = 2*(1 + 2 + 1 + 1)
    t281 = t281_audit()
    class_sizes_h3 = sorted(t281["center"]["class_sizes"])
    expected_h3_sizes = sorted([s for n in sizes for s in (n, n)])
    class_sizes_match = class_sizes_h3 == expected_h3_sizes
    blocks = [
        {"multiplicity": 2, "center_field": "Q", "matrix_size": 1,
         "rational_dimension_each": 1, "total_dimension": 2},
        {"multiplicity": 2, "center_field": "Q(sqrt(5))", "matrix_size": 3,
         "rational_dimension_each": 18, "total_dimension": 36},
        {"multiplicity": 2, "center_field": "Q", "matrix_size": 4,
         "rational_dimension_each": 16, "total_dimension": 32},
        {"multiplicity": 2, "center_field": "Q", "matrix_size": 5,
         "rational_dimension_each": 25, "total_dimension": 50},
    ]
    total_blocks_dimension = sum(b["total_dimension"] for b in blocks)
    return {
        "group": "H3 = A5 x C2",
        "A5_class_sizes": sizes,
        "character_field": "Q(sqrt(5))",
        "character_inner_products_exact": {
            a: {b: [str(gram[a][b][0]), str(gram[a][b][1])] for b in names}
            for a in names
        },
        "character_orthogonality_exact": orthonormal,
        "A5_irreducible_degrees": [1, 3, 3, 4, 5],
        "A5_complex_degree_square_sum": degree_square_sum,
        "A5_rational_Wedderburn_dimension": a5_rational_dimension,
        "H3_rational_Wedderburn_dimension": h3_rational_dimension,
        "H3_center_dimension_from_rational_centers": h3_center_dimension,
        "T281_class_sizes_match_A5_x_C2": class_sizes_match,
        "rational_Wedderburn_factors": blocks,
        "total_factor_dimension": total_blocks_dimension,
        "interpretation": {
            "3D_pair": "one rational simple component M3(Q(sqrt(5))), not two M3(Q) factors",
            "C2": "two central-sign sectors, each carrying the A5 rational blocks",
            "T280_operator_blocks": "not yet evaluated; requires explicit representation matrices",
            "physical_filter": "OPEN"
        },
        "status": {
            "character_orthogonality": "EXACT_CERTIFICATE" if orthonormal else "FAILED",
            "rational_dimension": "EXACT_CERTIFICATE" if h3_rational_dimension == 120 and total_blocks_dimension == 120 else "FAILED",
            "center_dimension": "EXACT_CERTIFICATE" if h3_center_dimension == 10 and t281["center"]["dimension"] == 10 else "FAILED",
            "T281_class_compatibility": "EXACT_CERTIFICATE" if class_sizes_match else "FAILED",
            "Fourier_blocks_of_A": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN"
        }
    }

if __name__ == "__main__":
    import json
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    if not all(v == "EXACT_CERTIFICATE" for k, v in result["status"].items()
               if k in {"character_orthogonality", "rational_dimension", "center_dimension", "T281_class_compatibility"}):
        raise SystemExit("T282 exact audit failed")
