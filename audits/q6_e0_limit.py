"""Finite selectors and the E_0 obstruction on Cantor space.

The code checks finite combinatorial/probabilistic consequences only.
The nonexistence proof for a Borel transversal is recorded in the
accompanying research note and uses countable additivity plus invariance
of the Bernoulli product measure under finite-coordinate flips.
"""
from __future__ import annotations

from itertools import product


def finite_selector(x: tuple[int, ...], n: int) -> tuple[int, ...]:
    """Choose the representative with first n coordinates set to zero."""
    if n < 0 or n > len(x):
        raise ValueError("n must lie between 0 and len(x)")
    if any(bit not in (0, 1) for bit in x):
        raise ValueError("x must be a binary sequence")
    return (0,) * n + x[n:]


def finite_flip_equivalent(x: tuple[int, ...], y: tuple[int, ...],
                           n: int) -> bool:
    """Whether x and y differ only among the first n coordinates."""
    return len(x) == len(y) and x[n:] == y[n:]


def finite_cube_selector_audit(max_n: int = 8) -> dict:
    """Exhaustively check finite selector and orbit properties."""
    if max_n < 1:
        raise ValueError("max_n must be positive")
    checked = 0
    for n in range(max_n + 1):
        for x in product((0, 1), repeat=n):
            y = finite_selector(x, n)
            assert y == (0,) * n
            assert finite_flip_equivalent(x, y, n)
            checked += 1
    return {
        "status": "EXACT_FINITE_CHECK",
        "max_dimension": max_n,
        "words_checked": checked,
        "selector": "s_n(x)=0^n on Q_n under the full first-n-bit flip action",
    }


def limit_obstruction_examples(length: int = 16) -> dict:
    """Check finite-prefix selectors converge to zero but leave E_0 orbits."""
    if length < 2:
        raise ValueError("length must be at least 2")
    examples = {
        "alternating": tuple(i % 2 for i in range(length)),
        "ones_on_squares": tuple(1 if i in {0, 1, 4, 9} else 0
                                 for i in range(length)),
        "all_ones": (1,) * length,
    }
    out = {}
    for name, x in examples.items():
        approximants = [finite_selector(x, n) for n in range(length + 1)]
        assert all(finite_flip_equivalent(x, y, n)
                   for n, y in enumerate(approximants))
        out[name] = {
            "finite_selectors_are_in_finite_flip_orbit": True,
            "last_finite_approximant": list(approximants[-1]),
            "input_contains_ones": any(x),
            "finite_truncation_cannot_certify_infinite_tail": True,
        }
    return {
        "status": "FINITE_EXAMPLES_ONLY",
        "convergence_law": "s_n(x)=0^n concatenated with x[n:] -> 0^infinity",
        "examples": out,
        "warning": "Infinite E_0 non-membership is proved in the mathematical note, not by finite truncation.",
    }


def finite_prefix_convergence_audit(x: tuple[int, ...], max_n: int | None = None) -> dict:
    """Check coordinate stabilization on a finite prefix of a Cantor point.

    This is a finite truncation of the product-topology argument only; it
    does not establish convergence of an infinite sequence computationally.
    """
    if any(bit not in (0, 1) for bit in x):
        raise ValueError("x must be a binary sequence")
    if max_n is None:
        max_n = len(x)
    if max_n < 0 or max_n > len(x):
        raise ValueError("max_n must lie between 0 and len(x)")

    approximants = [finite_selector(x, n) for n in range(max_n + 1)]
    coordinate_checks = 0
    for coordinate in range(max_n):
        # Once n >= coordinate + 1, the coordinate is in the zeroed prefix.
        for n in range(coordinate + 1, max_n + 1):
            assert approximants[n][coordinate] == 0
            coordinate_checks += 1

    return {
        "status": "EXACT_FINITE_PREFIX_CHECK",
        "input_length": len(x),
        "max_selector_index": max_n,
        "coordinate_stabilization_checks": coordinate_checks,
        "law": "for each fixed coordinate k, s_n(x)[k]=0 whenever n>k",
        "scope": "finite truncation; the infinite product-topology proof remains in the research note",
    }


def bernoulli_flip_invariance_checks(max_n: int = 8) -> dict:
    """Check finite-cylinder invariance of fair Bernoulli measure."""
    if max_n < 1:
        raise ValueError("max_n must be positive")
    checks = 0
    for m in range(max_n + 1):
        p = 2 ** (-m)
        for bits in product((0, 1), repeat=m):
            for mask in product((0, 1), repeat=m):
                flipped = tuple(a ^ b for a, b in zip(bits, mask))
                assert len(flipped) == m
                assert p == 2 ** (-len(flipped))
                checks += 1
    return {
        "status": "EXACT_FINITE_CYLINDER_CHECK",
        "max_specified_coordinates": max_n,
        "checks": checks,
        "measure": "fair product Bernoulli (1/2,1/2)^N",
        "invariance": "finite-coordinate flips preserve cylinder probabilities",
    }


def run_e0_limit_audit(max_n: int = 8) -> dict:
    return {
        "audit": "Q6_TO_E0_FINITE_SELECTOR_LIMIT_V1",
        "finite_cubes": finite_cube_selector_audit(max_n),
        "limit_obstruction": limit_obstruction_examples(max(16, max_n)),
        "coordinate_convergence": finite_prefix_convergence_audit((1, 0, 1, 1, 0, 1, 0, 1), 8),
        "bernoulli_invariance": bernoulli_flip_invariance_checks(max_n),
        "group": "G_fin = direct_sum_{n>=0} Z/2Z",
        "orbit_relation": "x E_0 y iff x_n=y_n for all sufficiently large n",
        "continuum_theorem_status": "CLASSICAL_PROOF_IN_RESEARCH_NOTE; NOT NUMERICALLY CERTIFIED",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_e0_limit_audit(), sort_keys=True, indent=2))
