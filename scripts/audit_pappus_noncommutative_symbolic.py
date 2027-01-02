#!/usr/bin/env python3
"""Symbolic certificate for the noncommutative Pappus defect.

The coefficient ring is the free associative Z-algebra Z< a,b >.
A monomial is a word, so ab and ba remain distinct. This is an exact
formal calculation; no floating-point arithmetic or commutativity rule
is available to the implementation.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class NC:
    terms: tuple  # canonical tuple of (word, integer coefficient)

    @staticmethod
    def make(mapping):
        clean = {w: c for w, c in mapping.items() if c}
        return NC(tuple(sorted(clean.items())))

    @staticmethod
    def scalar(n):
        return NC.make({(): n})

    @staticmethod
    def atom(letter):
        return NC.make({(letter,): 1})

    def as_dict(self):
        return dict(self.terms)

    def __add__(self, other):
        out = self.as_dict()
        for w, c in other.terms:
            out[w] = out.get(w, 0) + c
        return NC.make(out)

    def __neg__(self):
        return NC.make({w: -c for w, c in self.terms})

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        out = {}
        for u, cu in self.terms:
            for v, cv in other.terms:
                w = u + v
                out[w] = out.get(w, 0) + cu * cv
        return NC.make(out)

    def __eq__(self, other):
        return isinstance(other, NC) and self.terms == other.terms

    def __repr__(self):
        return f"NC{self.terms}"


ZERO, ONE = NC.scalar(0), NC.scalar(1)
a, b = NC.atom("a"), NC.atom("b")
ab, ba = a * b, b * a


def incidence(line, point):
    """Left row times right column; preserve factor order."""
    return line[0] * point[0] + line[1] * point[1] + line[2] * point[2]


def check_incidence(label, line, point):
    value = incidence(line, point)
    assert value == ZERO, (label, value)


def audit():
    # Projective frame and initial six points.
    A1 = (ONE, ZERO, ZERO)
    A2 = (ZERO, ONE, ZERO)
    A3 = (ZERO, ZERO, ONE)
    B3 = (ONE, ONE, ONE)
    C2 = (a, ONE, ONE)
    C1 = (ONE, b, ONE)

    # Lines through the prescribed pairs.
    L_A1B3 = (ZERO, ONE, -ONE)
    L_A2B3 = (ONE, ZERO, -ONE)
    L_A3B3 = (ONE, -ONE, ZERO)
    L_A3C2 = (ONE, -a, ZERO)
    L_A3C1 = (b, -ONE, ZERO)
    L_A1C1 = (ZERO, ONE, -b)
    L_A2C2 = (ONE, ZERO, -a)

    # First pair of cross-intersections.
    B1 = (ab, b, ONE)
    B2 = (a, ba, ONE)
    L_A1B2 = (ZERO, ONE, -ba)
    L_A2B1 = (ONE, ZERO, -ab)

    # Third cross-intersection.
    C3 = (ab, ba, ONE)

    incidences = [
        ("A1,A3,B3,C2 on A1B3", L_A1B3, A1),
        ("B3 on A1B3", L_A1B3, B3),
        ("C2 on A1B3", L_A1B3, C2),
        ("A2,B3,C1 on A2B3", L_A2B3, A2),
        ("B3 on A2B3", L_A2B3, B3),
        ("C1 on A2B3", L_A2B3, C1),
        ("A3,B3 on A3B3", L_A3B3, A3),
        ("B3 on A3B3", L_A3B3, B3),
        ("A1,C1,B1 on A1C1", L_A1C1, A1),
        ("C1 on A1C1", L_A1C1, C1),
        ("B1 on A1C1", L_A1C1, B1),
        ("A3,C2,B1 on A3C2", L_A3C2, A3),
        ("C2 on A3C2", L_A3C2, C2),
        ("B1 on A3C2", L_A3C2, B1),
        ("A2,C2,B2 on A2C2", L_A2C2, A2),
        ("C2 on A2C2", L_A2C2, C2),
        ("B2 on A2C2", L_A2C2, B2),
        ("A3,C1,B2 on A3C1", L_A3C1, A3),
        ("C1 on A3C1", L_A3C1, C1),
        ("B2 on A3C1", L_A3C1, B2),
        ("A1,B2,C3 on A1B2", L_A1B2, A1),
        ("B2 on A1B2", L_A1B2, B2),
        ("C3 on A1B2", L_A1B2, C3),
        ("A2,B1,C3 on A2B1", L_A2B1, A2),
        ("B1 on A2B1", L_A2B1, B1),
        ("C3 on A2B1", L_A2B1, C3),
    ]
    for label, line, point in incidences:
        check_incidence(label, line, point)

    # The last Pappus line is A3B3: its residual is ab - ba.
    residual = incidence(L_A3B3, C3)
    expected = ab - ba
    assert residual == expected
    assert residual != ZERO  # nonzero in the free associative algebra

    return {
        "coefficient_algebra": "Z<a,b>, free associative",
        "intermediate_incidence_identities": len(incidences),
        "all_intermediate_incidences": "EXACT_ZERO",
        "final_residual": "ab - ba",
        "residual_is_not_the_zero_polynomial": True,
        "status": "EXACT_SYMBOLIC_CERTIFICATE",
    }


if __name__ == "__main__":
    print(audit())
