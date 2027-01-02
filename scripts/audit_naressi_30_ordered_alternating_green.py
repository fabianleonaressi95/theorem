#!/usr/bin/env python3
"""Exact alternating projection of the ordered cubic Green tensor."""
from fractions import Fraction as F
import importlib.util
from pathlib import Path

path = Path(__file__).with_name("audit_naressi_29_cubic_fano_green_tensor.py")
spec = importlib.util.spec_from_file_location("naressi29", path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

p, q = next(pair for pair in m.PAIRS if pair[0][:3] == (0, 0, 0))
T = m.tensor_for_pair(p, q)
omega = (T[0, 1, 2] + T[1, 2, 0] + T[2, 0, 1]
         - T[0, 2, 1] - T[2, 1, 0] - T[1, 0, 2]) / 6

# Check the expected parity law on every canonical representative.
for pa, qa in m.PAIRS:
    parity = sum(pa[:3]) % 2
    assert parity == 0
    # The sign-twist law from dossier 29 predicts no change for these reps.
    # Recompute only the scalar alternating projection to certify this directly.
    Tp = m.tensor_for_pair(pa, qa)
    wp = (Tp[0, 1, 2] + Tp[1, 2, 0] + Tp[2, 0, 1]
          - Tp[0, 2, 1] - Tp[2, 1, 0] - Tp[1, 0, 2]) / 6
    assert wp == omega, (pa, wp, omega)

print("omega(T) =", omega)
if omega == 0:
    print("EXACT_CERTIFICATE: the ordered tensor has no alternating S3 component.")
else:
    print("EXACT_CERTIFICATE: the ordered tensor has a nonzero alternating S3 component.")
print("PASS: alternating projection is constant on all 32 even-parity representatives.")
