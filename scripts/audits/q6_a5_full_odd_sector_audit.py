#!/usr/bin/env python3
"""Exact character audit of the full 32-dimensional Q6 antipodal-odd module.

A5 permutes five coordinate labels and fixes the sixth. Walsh characters
are indexed by a in (F_2^6)^*, and the odd sector is a(j)=1 for
j=(1,1,1,1,1,1). A fixed covector is constant on coordinate cycles.
"""
from itertools import product

CLASSES = {
    "1A": (1, 1, 1, 1, 1, 1),
    "2A": (2, 2, 1, 1),
    "3A": (3, 1, 1, 1),
    "5A": (5, 1),
}
SIZES = {"1A": 1, "2A": 15, "3A": 20, "5A": 12}


def fixed_odd_covectors(cycles):
    n = 0
    for selected in product((0, 1), repeat=len(cycles)):
        if sum(c*l for c, l in zip(selected, cycles)) % 2:
            n += 1
    return n


def main():
    fixed = {k: fixed_odd_covectors(v) for k, v in CLASSES.items()}
    assert fixed == {"1A": 32, "2A": 8, "3A": 8, "5A": 2}
    # A5 classes 5A and 5B have equal fixed count. For either 3D
    # irreducible, their character values are phi and phi', phi+phi'=1.
    numerator = (SIZES["1A"]*fixed["1A"]*3
                 + SIZES["2A"]*fixed["2A"]*(-1)
                 + SIZES["3A"]*fixed["3A"]*0
                 + 2*SIZES["5A"]*fixed["5A"]*1)
    assert numerator == 0
    print("PASS fixed odd characters:", fixed)
    print("PASS multiplicity numerator for each of 3, 3':", numerator)
    print("PASS multiplicity of each icosahedral 3D irreducible: 0")


if __name__ == "__main__":
    main()
