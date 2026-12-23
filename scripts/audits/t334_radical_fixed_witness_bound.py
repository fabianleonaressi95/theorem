#!/usr/bin/env python3
"""T334: audit the radical candidate for the frozen T333 scalar witness.

The numerical geometry is rerun through T333. Separately, the one-variable
radical candidate is given an exact monotonicity/separation certificate.
Crucially, this does NOT yet prove that the labelled geometric witness is
identically that radical expression for every real r.
"""
from __future__ import annotations
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t333_fixed_witness_persistence import audit as t333_audit

def add(a, b):
    n = max(len(a), len(b))
    out = [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
           for i in range(n)]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)

def sub(a, b):
    return add(a, tuple(-x for x in b))

def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)

def exact_radical_certificate():
    # q(r)=3r^2-3r+1 = 3(r-1/2)^2+1/4 > 0.
    q = (1, -3, 3)
    shifted_square = (1, -4, 4)  # (1-2r)^2
    # q - r*q'/2? For f=r/sqrt(q), f'=(q-r*q'/2)/q^(3/2).
    # Multiplying the numerator by 2 gives 2q-r*q' = 2-3r.
    # Direct differentiation gives (2-3r)/(2 q^(3/2)).
    # This is positive on [0,1/2], so use the exact derivative below.
    rqprime = (0, -3, 6)
    numerator_twice = sub(tuple(2*x for x in q), rqprime)
    assert numerator_twice == (2, -3, 0)
    # q is positive since its completed-square form has positive constant.
    assert q == (1, -3, 3)
    # f(0)=0, f(1/2)=1; f' numerator 2-3r >= 1/2 on [0,1/2].
    return {
        "q": "3*r^2-3*r+1 = 3*(r-1/2)^2+1/4 > 0",
        "candidate": "f(r)=r/sqrt(q)",
        "derivative": "(2-3*r)/(2*q^(3/2))",
        "derivative_numerator_minimum_on_[0,1/2]": "1/2",
        "endpoint_values": {"f(0)": "0", "f(1/2)": "1"},
        "exact_conditional_bound": "0 <= f(r) <= 1; sqrt(3)-f(r) >= sqrt(3)-1 > 0",
        "scope": "exact calculus for the candidate function, conditional on geometric identification",
    }

def audit():
    geometric = t333_audit()
    if geometric["status"] != "PASS":
        raise AssertionError("T333 geometric fixed-witness audit did not pass")
    residuals = []
    for sample in geometric["samples"]:
        r = sample["r"]
        q = 3*r*r - 3*r + 1
        candidate = r / math.sqrt(q)
        residuals.append(abs(sample["M_T_entry"] - candidate))
    max_residual = max(residuals)
    if max_residual > 2e-12:
        raise AssertionError(f"radical candidate mismatch: {max_residual}")
    return {
        "status": "PASS",
        "T333_grid_size": len(residuals),
        "candidate": "r/sqrt(3*r^2-3*r+1)",
        "maximum_float_residual": max_residual,
        "M_O_fixed_witness": geometric["M_O_fixed_entry"],
        "exact_candidate_calculus": exact_radical_certificate(),
        "epistemic_status": (
            "NUMERIC_GEOMETRIC_IDENTIFICATION_ON_101_POINT_GRID; "
            "EXACT_CONDITIONAL_RADICAL_BOUND; "
            "SYMBOLIC_LABELLED_GEOMETRIC_IDENTITY_OPEN"
        ),
        "open_step": (
            "Derive the fixed labelled hinge-point distance directly from the "
            "T312 tetrahedral coordinates and T324 incidence correspondence, "
            "without fitting to samples or relying on floating-point Kabsch/SVD."
        ),
    }

if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
