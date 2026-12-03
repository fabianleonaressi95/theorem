"""Exact null test for a minimal Pauli-coupled Q3 graph operator.

This is deliberately a baseline candidate, not a mechanically derived HEUREKA
spin connection and not a continuum Weyl operator. It tests whether the
simplest cube-graph/Pauli construction can contain the Pellis cubic sector.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np


PAULI = (
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, -1j], [1j, 0]], dtype=complex),
    np.array([[1, 0], [0, -1]], dtype=complex),
)


def cube_shift(axis: int) -> np.ndarray:
    """Permutation matrix flipping one bit of Q3 vertices 0,...,7."""
    if axis not in (0, 1, 2):
        raise ValueError("axis must be 0, 1, or 2")
    X = np.zeros((8, 8), dtype=float)
    for vertex in range(8):
        neighbour = vertex ^ (1 << axis)
        X[neighbour, vertex] = 1.0
    return X


def cube_graph_operator() -> np.ndarray:
    r"""Return D=sum_a sigma_a tensor (X_a-I_8), a 16x16 Hermitian matrix.

    The three commuting Q3 bit-flips X_a are the coordinate shifts. The
    identity link transport is the trivial-connection baseline. The operator
    is gauge/frame-uncompleted and is not claimed to be the physical Weyl
    operator of the HEUREKA mechanism.
    """
    identity8 = np.eye(8)
    terms = [
        np.kron(PAULI[a], cube_shift(a) - identity8)
        for a in range(3)
    ]
    D = sum(terms)
    return 0.5 * (D + D.conj().T)


def expected_cube_spectrum() -> np.ndarray:
    """Exact character-sector spectrum, returned as sorted floating values.

    For a cube character k_a in {+1,-1}, the spin block is
    sum_a (k_a-1) sigma_a and has eigenvalues +/-2 sqrt(m), where m is the
    number of negative character coordinates. Multiplicities are binomial.
    """
    values = [0.0, 0.0]
    for m, multiplicity in ((1, 3), (2, 3), (3, 1)):
        radius = 2.0 * np.sqrt(float(m))
        values.extend([-radius] * multiplicity)
        values.extend([radius] * multiplicity)
    return np.sort(np.asarray(values))


def pellis_transfer_matrix() -> np.ndarray:
    return np.array([
        [0.0, 0.0, 1.0],
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 1.0],
    ])


def audit() -> dict:
    D = cube_graph_operator()
    hermitian_error = float(np.linalg.norm(D - D.conj().T))
    computed = np.sort(np.linalg.eigvalsh(D))
    expected = expected_cube_spectrum()
    spectrum_error = float(np.max(np.abs(computed - expected)))
    MT = pellis_transfer_matrix()
    mt_eigenvalues = np.linalg.eigvals(MT)
    # The exact characteristic polynomial of D is
    # x^2 (x^2-4)^3 (x^2-8)^3 (x^2-12).
    # Its eigenvalue set is disjoint from the roots of x^3-x^2-1.
    # This numerical distance is a diagnostic; the exact disjointness proof
    # is given in the accompanying research note.
    distance = float(min(abs(z - w) for z in computed for w in mt_eigenvalues))
    return {
        "status": "PASS" if hermitian_error < 1e-12 and spectrum_error < 1e-10
                  and distance > 1e-8 else "FAIL",
        "model": "minimal Pauli-coupled Q3 graph operator with trivial link transport",
        "operator_dimension": int(D.shape[0]),
        "hermitian_error": hermitian_error,
        "spectrum_max_abs_error_vs_character_formula": spectrum_error,
        "spectrum": computed.tolist(),
        "pellis_M_T_characteristic_polynomial": "x^3 - x^2 - 1",
        "cube_operator_characteristic_polynomial": "x^2 (x^2-4)^3 (x^2-8)^3 (x^2-12)",
        "minimum_spectral_distance_to_M_T_roots": distance,
        "intertwiner_test": "FAILS_FOR_THIS_BASELINE: no shared eigenvalue, hence no injective D T = T M_T",
        "epistemic_status": (
            "EXACT_CHARACTER_SECTOR_SPECTRUM; NUMERIC_MATRIX_REGRESSION; "
            "TRIVIAL_LINK_BASELINE_ONLY; NOT_HEUREKA_DERIVED; NOT_CONTINUUM_WEYL"
        ),
    }


def main() -> None:
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("cube-graph Weyl null test failed")


if __name__ == "__main__":
    main()
