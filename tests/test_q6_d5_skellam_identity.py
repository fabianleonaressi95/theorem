"""Numerical toy checks for the exact Skellam representation of a fiber sum.

The toy ambient lattice is Z^2 and the fiber lattice is span_Z{(1,1)}.
Direct Bessel summation is compared with the equivalent Skellam
lattice-membership probability. This validates the identity, not the Q6
rank-124 numerical marginal.
"""
import numpy as np
from scipy.special import ive


def _direct_bessel_fiber(beta, offset, cutoff=80):
    n = np.arange(-cutoff, cutoff + 1)
    # I_|m|(beta)/I_0(beta) = ive(|m|,beta)/ive(0,beta).
    r = ive(np.abs(n), beta) / ive(0, beta)
    s = ive(np.abs(n + offset), beta) / ive(0, beta)
    return float(np.sum(r * s))


def _skellam_fiber_probability(beta, offset, cutoff=80):
    n = np.arange(-cutoff, cutoff + 1)
    # P(X=n)=exp(-beta) I_|n|(beta)=ive(|n|,beta).
    p = ive(np.abs(n), beta)
    # P(X1-X2=offset) = sum_n P(X1=n+offset) P(X2=n).
    q = ive(np.abs(n + offset), beta)
    probability = float(np.sum(p * q))
    # (exp(beta)/I0(beta))^2 = 1/ive(0,beta)^2.
    return probability / float(ive(0, beta) ** 2)


def test_skellam_identity_for_zero_and_shifted_toy_fibers():
    beta = 2.3
    for offset in (0, 1, -2):
        direct = _direct_bessel_fiber(beta, offset)
        probabilistic = _skellam_fiber_probability(beta, offset)
        assert np.isclose(direct, probabilistic, rtol=2e-13, atol=2e-13)


def test_skellam_identity_is_positive_and_translation_symmetric():
    beta = 1.4
    w1 = _direct_bessel_fiber(beta, 1)
    wm1 = _direct_bessel_fiber(beta, -1)
    assert w1 > 0
    assert np.isclose(w1, wm1, rtol=2e-13, atol=2e-13)
