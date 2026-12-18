#!/usr/bin/env python3
"""Finite audit of the L/R exchange obstruction and an external selector."""
from itertools import product

def swap(side):
    if side not in ("L", "R"): raise ValueError("side must be L or R")
    return "R" if side == "L" else "L"

def invariant_selector_without_boundary():
    return [s for s in ("L", "R") if swap(s) == s]

def select_from_boundary(delta):
    if delta > 0: return "L"
    if delta < 0: return "R"
    return None

def audit():
    fixed = invariant_selector_without_boundary()
    assert fixed == []
    cases = [-3, -1, 0, 1, 3]
    for d in cases:
        a, b = select_from_boundary(d), select_from_boundary(-d)
        if d: assert b == swap(a)
        else: assert a is None and b is None
    for magnitude, sign in product((1, 2, 7, 13), (-1, 1)):
        assert select_from_boundary(sign*magnitude) == ("L" if sign > 0 else "R")
    return {"exchange_fixed_sides": fixed, "boundary_cases": {str(d): select_from_boundary(d) for d in cases}, "status": "CODED_NOT_EXECUTED"}

if __name__ == "__main__": print(audit())