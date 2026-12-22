#!/usr/bin/env python3
"""Exact spectral measure of the left/right Vesica polarization on Q6.

Q6 = F_2^3 x F_2^3, with H = L(Q6) + P_eq from the binocular audit.
The left/right circle indicators are 1_{r=0} and 1_{l=0}.
All claims below are exact combinatorics over the Walsh basis.
"""
from fractions import Fraction
from math import comb


def walsh_spectral_weights():
    # The 3-cube Laplacian has eigenvalue 2k with multiplicity C(3,k).
    # The polarization p = delta_0 tensor 1 - 1 tensor delta_0
    # is the antisymmetric wedge of the constant mode with delta_0.
    weights = {}
    for k in range(1, 4):
        weights[2 * k] = 2 * comb(3, k)
    return weights


def polarization_norm_squared():
    # Two 8-state circles share exactly their common origin:
    # p has seven +1 entries, seven -1 entries, and 50 zeros.
    return 7 + 7


def susceptibility(epsilon):
    """Exact chi_pol(epsilon) for positive rational epsilon."""
    eps = Fraction(epsilon)
    if eps <= 0:
        raise ValueError("epsilon must be strictly positive")
    return sum((Fraction(w, 1) / (Fraction(lam, 1) + eps)
                for lam, w in walsh_spectral_weights().items()),
               Fraction(0, 1))


def audit():
    weights = walsh_spectral_weights()
    assert weights == {2: 6, 4: 6, 6: 2}
    assert sum(weights.values()) == polarization_norm_squared() == 14
    # The swap-odd sector has dimension C(8,2)=28. Its full spectrum
    # is the pairwise-sum spectrum of the 3-cube Laplacian eigenvalues.
    odd_spectrum = {
        2: 3, 4: 6, 6: 10, 8: 6, 10: 3,
    }
    assert sum(odd_spectrum.values()) == 28
    # Spectral weights of p are squared projection norms, not eigenvalue
    # multiplicities; they need not be bounded by the latter.
    # Check exact sample values; these are rational, not floating point.
    assert susceptibility(Fraction(1, 1)) == Fraction(6, 3) + Fraction(6, 5) + Fraction(2, 7)
    assert susceptibility(Fraction(0, 1) + Fraction(1, 2)) == (
        Fraction(6, 1) / Fraction(5, 2)
        + Fraction(6, 1) / Fraction(9, 2)
        + Fraction(2, 1) / Fraction(13, 2)
    )
    return {
        "status": "EXACT_CERTIFICATE",
        "model": "H = L_hamming(Q6) + P_eq",
        "state_space": "F_2^3 x F_2^3",
        "swap": "S(l,r)=(r,l)",
        "left_circle": "{(l,0): l in F_2^3}",
        "right_circle": "{(0,r): r in F_2^3}",
        "polarization": "p = 1_{l=0} - 1_{r=0}",
        "polarization_support": {"right_only": 7, "left_only": 7},
        "polarization_norm_squared": 14,
        "swap_odd_dimension": 28,
        "swap_odd_full_spectrum": odd_spectrum,
        "polarization_spectral_weights": weights,
        "exact_susceptibility": "6/(2+epsilon) + 6/(4+epsilon) + 2/(6+epsilon)",
        "pi_over_sqrt_epsilon_claim": False,
        "interpretation": (
            "For this finite Q6 operator the susceptibility is a rational "
            "Stieltjes sum; no pi/sqrt(epsilon) singularity occurs."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
