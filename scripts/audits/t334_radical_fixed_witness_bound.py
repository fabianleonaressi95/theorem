#!/usr/bin/env python3
"""T334: audit the radical candidate for the frozen T333 scalar witness.

The numerical geometry is rerun through T333. Separately, the one-variable
radical candidate is given an exact monotonicity/separation certificate.
This does NOT yet prove that the labelled geometric witness is identically
that radical expression for every real r.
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

def exact_radical_certificate():
    # q(r)=3r^2-3r+1 = 3(r-1/2)^2+1/4 > 0.
    q = (1, -3, 3)
    # 2q-r*q' = 2-3r, hence f'=(2-3r)/(2*q^(3/2)).
    twice_q = tuple(2*x for x in q)
    rqprime = (0, -3, 6)
    numerator_twice = tuple(a-b for a,b in zip(twice_q,rqprime))
    assert numerator_twice == (2, -3, 0)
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
    if result["status"] != "PASS":
        raise SystemExit("T334 radical candidate and conditional bound audit failed")
