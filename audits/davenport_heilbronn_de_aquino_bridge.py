"""Independent audit of Davenport-Heilbronn / De Aquino alpha bridge."""
from __future__ import annotations
import math

def dh_kappa() -> float:
    return (math.sqrt(10.0 - 2.0 * math.sqrt(5.0)) - 2.0) / (math.sqrt(5.0) - 1.0)

def dh_kappa_golden() -> float:
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    return math.sqrt(1.0 + phi * phi) - phi

def dh_minimal_polynomial_residual(x: float) -> float:
    return x**4 + 2*x**3 - 6*x**2 - 2*x + 1

def dh_root_number() -> complex:
    tau = (-0.5 * math.sqrt(10.0 - 2.0 * math.sqrt(5.0))
           + 0.5j * math.sqrt(10.0 + 2.0 * math.sqrt(5.0)))
    return tau / (1j * math.sqrt(5.0))

def dh_cayley_roundtrip() -> complex:
    k = dh_kappa()
    return (1.0 + 1j*k) / (1.0 - 1j*k)

def audit() -> dict[str, float | str]:
    w = dh_root_number()
    k = dh_kappa()
    return {
        "kappa_radical": k,
        "kappa_golden": dh_kappa_golden(),
        "kappa_polynomial_residual": dh_minimal_polynomial_residual(k),
        "root_number_modulus": abs(w),
        "cayley_roundtrip_error": abs(w - dh_cayley_roundtrip()),
        "de_aquino_convention": "psi = alpha; alpha_inverse is approximately 137",
        "common_operator_status": "OPEN: no shared operator or derived map established",
    }

if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")
