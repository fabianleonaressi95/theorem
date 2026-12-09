from math import comb

from audits.kun_q6_mixed_compression import (
    EXPECTED_TRACE, EXPECTED_TRACE2, exact_moments, numerical_spectrum,
)


def test_exact_moments_and_rank():
    for k in range(4):
        trace, trace2, rank = exact_moments(k)
        assert trace == EXPECTED_TRACE[k]
        assert trace2 == EXPECTED_TRACE2[k]
        assert rank == comb(6, k)


def test_compressed_spectra():
    expected = {
        0: [(49 / 64, 1)],
        1: [(0.5, 1), (19 / 32, 1), (7 / 8, 4)],
        2: [(0.5, 1), (1.0, 4), (7 / 8, 4), (5 / 8, 4),
            ((63 - 385 ** 0.5) / 128, 1),
            ((63 + 385 ** 0.5) / 128, 1)],
        3: [(1 / 4, 1), (0.5, 1), (3 / 4, 1), (13 / 16, 1),
            (5 / 8, 8), (1.0, 8)],
    }
    for k, target in expected.items():
        observed = sorted(numerical_spectrum(k))
        target = sorted(target)
        assert len(observed) == len(target)
        for (a, am), (b, bm) in zip(observed, target):
            assert am == bm
            assert abs(a - b) < 1e-8
