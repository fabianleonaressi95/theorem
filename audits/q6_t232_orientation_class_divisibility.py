"""T232: exact divisibility of the T230 orientation class in H_2(K,A; Z).

The repository root is inserted explicitly so this file also runs as a script.

This audit consumes the T231 exact integral kernel-coordinate certificate.
The T225 unimodular pivot basis identifies H_2(K,A;Z) with Z^91, so
the gcd of the 91 coordinates is the exact divisibility of the class.
"""
from math import gcd
from functools import reduce
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.q6_t231_integral_orientation_class_coordinates import audit as t231_audit


def audit():
    prior = t231_audit()
    coordinates = list(map(int, prior["kernel_coordinates"]))
    assert len(coordinates) == 91
    divisibility = reduce(gcd, (abs(v) for v in coordinates), 0)
    assert divisibility == 2, (divisibility, coordinates)
    primitive_coordinates = [v // divisibility for v in coordinates]
    primitive_divisibility = reduce(
        gcd, (abs(v) for v in primitive_coordinates), 0
    )
    assert primitive_divisibility == 1
    assert all(v % divisibility == 0 for v in coordinates)
    assert any(abs(v) == divisibility for v in coordinates)

    period = int(prior["crossing_square_period_pairing_alpha_W"])
    assert period == -60
    primitive_period = period // divisibility
    assert primitive_period == -30

    return {
        "input_certificate": "T231",
        "relative_homology": "H_2(K,A;Z) ~= Z^91 (T225)",
        "coordinate_count": len(coordinates),
        "orientation_class_divisibility": divisibility,
        "primitive_part_coordinate_gcd": primitive_divisibility,
        "primitive_part_coordinates": primitive_coordinates,
        "wall_pairing_on_orientation_class": period,
        "wall_pairing_on_primitive_part": primitive_period,
        "exact": True,
        "cohomology_class_divisibility": "OPEN",
        "psu_throat_generator_identification": "OPEN",
    }


if __name__ == "__main__":
    print(audit())
