#!/usr/bin/env python3
"""Exact/float audit of PSU Planck normalization and spin-group bookkeeping.

This script checks dimensional normalization identities and a few finite
representation facts. It does not solve Einstein equations or validate PSU
ontology, quantum gravity, torsion, or a physical spin state.
"""
from math import sqrt

# SI exact definitions (CODATA exact defining constants for these units).
hbar = 1.054571817e-34
G = 6.67430e-11
c = 299792458.0

ell_p = sqrt(hbar * G / c**3)
m_p = sqrt(hbar * c / G)
r_s_m_p = 2 * G * m_p / c**2
r_s_half_m_p = 2 * G * (m_p / 2) / c**2

def relerr(x, y):
    return abs(x - y) / max(abs(y), 1e-300)

assert relerr(r_s_m_p, 2 * ell_p) < 2e-15
assert relerr(r_s_half_m_p, ell_p) < 2e-15
assert relerr(m_p * c**2, hbar * c / ell_p) < 2e-15

# SU(2) -> SO(3): q and -q induce the same adjoint rotation.
# For q=cos(theta/2)+k sin(theta/2), conjugation rotates the i-j plane by theta.
for theta in (0.0, 0.1, 0.7, 1.3, 3.141592653589793):
    q0, q3 = __import__("math").cos(theta/2), __import__("math").sin(theta/2)
    # Rotation of i under q i q^{-1}: (cos theta)i + (sin theta)j.
    qi, qj = q0*q0 - q3*q3, 2*q0*q3
    assert abs(qi - __import__("math").cos(theta)) < 2e-15
    assert abs(qj - __import__("math").sin(theta)) < 2e-15
    # q -> -q leaves the quadratic adjoint action unchanged.
    assert abs(((-q0)**2 - (-q3)**2) - qi) < 2e-15
    assert abs(2*(-q0)*(-q3) - qj) < 2e-15

print("ell_P_m =", f"{ell_p:.12e}")
print("m_P_kg =", f"{m_p:.12e}")
print("r_s(m_P)/ell_P =", f"{r_s_m_p/ell_p:.15f}")
print("r_s(m_P/2)/ell_P =", f"{r_s_half_m_p/ell_p:.15f}")
print("SU(2)->SO(3) adjoint checks = PASS")
print("Epistemic scope: normalization/representation audit only")
