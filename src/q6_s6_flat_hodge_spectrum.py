"""Numerical S6-isotypic spectra of the flat Q6 rank-five Hodge Laplacians.

The scalar cubical Laplacians are diagonalized in dimensions 64, 192, and 240.
The coefficient fiber is the standard 5D representation, so every scalar
eigenspace is tensored with that fiber. S6 characters on each scalar
eigenspace are recovered from traces of class representatives, rounded only
after an explicit invariance/residual check; multiplicities are then computed
by exact integer character inner products.

This is a NUMERIC spectral audit, not an exact algebraic-number certificate.
"""
from __future__ import annotations

from math import factorial

import numpy as np

from src.q6_s6_character_decomposition import (
    _class_size,
    _hook_dimension,
    _standard_fiber_character,
    irreducible_character,
    partitions,
)
from src.q6_s6_equivariant_sheaf import (
    FIBER_DIM,
    cell_permutation_matrices,
    cellular_coboundaries,
)

GROUP_ORDER = factorial(6)


def _class_representative(cycle_type: tuple[int, ...]) -> tuple[int, ...]:
    permutation = list(range(6))
    start = 0
    for length in cycle_type:
        for offset in range(length):
            permutation[start + offset] = start + (offset + 1) % length
        start += length
    return tuple(permutation)


def _scalar_hodge_laplacians():
    d0, d1 = cellular_coboundaries()
    d0 = d0.toarray()
    d1 = d1.toarray()
    laplacian0 = d0.T @ d0
    laplacian1 = d0 @ d0.T + d1.T @ d1
    laplacian2 = d1 @ d1.T
    return tuple((matrix + matrix.T) / 2 for matrix in
                 (laplacian0, laplacian1, laplacian2))


def _generator_equivariance_residuals(laplacians):
    """Check commutation with the five adjacent-transposition generators."""
    residuals = {}
    for generator_index in range(5):
        permutation = list(range(6))
        permutation[generator_index], permutation[generator_index + 1] = (
            permutation[generator_index + 1], permutation[generator_index]
        )
        p0, p1, p2 = cell_permutation_matrices(tuple(permutation))
        for degree, (laplacian, action) in enumerate(
            zip(laplacians, (p0, p1, p2))
        ):
            residuals[f"s{generator_index + 1}_L{degree}"] = float(
                np.linalg.norm(
                    laplacian @ action.toarray()
                    - action.toarray() @ laplacian,
                    ord="fro",
                )
            )
    return residuals


def _multiplicities(character: dict, cycle_types: tuple[tuple[int, ...], ...]):
    result = {}
    for shape in cycle_types:
        numerator = sum(
            _class_size(cycle_type) * character[cycle_type]
            * irreducible_character(shape, cycle_type)
            for cycle_type in cycle_types
        )
        if numerator % GROUP_ORDER:
            raise ArithmeticError(
                f"nonintegral inner product for {shape}: {numerator}/{GROUP_ORDER}"
            )
        multiplicity = numerator // GROUP_ORDER
        if multiplicity < 0:
            raise ArithmeticError(f"negative multiplicity for {shape}: {multiplicity}")
        if multiplicity:
            result[" ".join(map(str, shape))] = {
                "multiplicity": multiplicity,
                "irrep_dimension": _hook_dimension(shape),
            }
    return result


def _decompose_eigenspace(
    eigenvectors: np.ndarray,
    eigenvalue: float,
    laplacian: np.ndarray,
    cycle_types: tuple[tuple[int, ...], ...],
    tolerance: float,
):
    scalar_dimension = eigenvectors.shape[1]
    scalar_character = {}
    maximum_invariance_residual = 0.0
    for cycle_type in cycle_types:
        permutation = _class_representative(cycle_type)
        p0, p1, p2 = cell_permutation_matrices(permutation)
        degree = {64: p0, 192: p1, 240: p2}[laplacian.shape[0]]
        action = degree.toarray()
        residual = np.linalg.norm(
            laplacian @ action @ eigenvectors
            - eigenvalue * action @ eigenvectors,
            ord='fro',
        )
        maximum_invariance_residual = max(maximum_invariance_residual, float(residual))
        trace_value = float(np.trace(eigenvectors.T @ action @ eigenvectors))
        rounded = int(round(trace_value))
        if abs(trace_value - rounded) > tolerance * max(1, scalar_dimension):
            raise ArithmeticError(
                f"nonintegral eigenspace character at {cycle_type}: {trace_value}"
            )
        scalar_character[cycle_type] = rounded

    coefficient_character = {
        cycle_type: scalar_character[cycle_type]
        * _standard_fiber_character(cycle_type)
        for cycle_type in cycle_types
    }
    irreducibles = _multiplicities(coefficient_character, cycle_types)
    represented_dimension = sum(
        item["multiplicity"] * item["irrep_dimension"]
        for item in irreducibles.values()
    )
    expected_dimension = scalar_dimension * FIBER_DIM
    if represented_dimension != expected_dimension:
        raise AssertionError(
            f"isotypic dimensions {represented_dimension} != {expected_dimension}"
        )
    if maximum_invariance_residual > tolerance * max(1.0, np.linalg.norm(laplacian, ord=2)):
        raise AssertionError(
            f"eigenspace invariance residual {maximum_invariance_residual}"
        )
    return {
        "scalar_multiplicity": scalar_dimension,
        "coefficient_multiplicity": expected_dimension,
        "irreducibles": irreducibles,
        "max_invariance_residual": maximum_invariance_residual,
    }


def flat_hodge_spectral_audit(
    eigenvalue_tolerance: float = 1e-8,
    invariance_tolerance: float = 1e-8,
) -> dict:
    """Diagonalize all three scalar Hodge Laplacians and resolve S6 sectors."""
    cycle_types = tuple(partitions(6))
    names = ("degree_0", "degree_1", "degree_2")
    reports = {}
    laplacians = _scalar_hodge_laplacians()
    generator_residuals = _generator_equivariance_residuals(laplacians)
    if max(generator_residuals.values()) > invariance_tolerance:
        raise AssertionError(f"S6 generator equivariance failed: {generator_residuals}")
    for name, laplacian in zip(names, laplacians):
        eigenvalues, eigenvectors = np.linalg.eigh(laplacian)
        groups: list[list[int]] = []
        for index, value in enumerate(eigenvalues):
            if not groups or abs(value - eigenvalues[groups[-1][0]]) > eigenvalue_tolerance:
                groups.append([index])
            else:
                groups[-1].append(index)

        eigenspaces = []
        for indices in groups:
            value = float(np.mean(eigenvalues[indices]))
            basis = eigenvectors[:, indices]
            decomposition = _decompose_eigenspace(
                basis, value, laplacian, cycle_types, invariance_tolerance
            )
            eigenspaces.append({
                "eigenvalue": value,
                **decomposition,
            })
        reports[name] = {
            "matrix_dimension_scalar": int(laplacian.shape[0]),
            "eigenvalue_clusters": len(eigenspaces),
            "zero_eigenspace_scalar_dimension": eigenspaces[0]["scalar_multiplicity"]
                if abs(eigenspaces[0]["eigenvalue"]) <= eigenvalue_tolerance else 0,
            "eigenspaces": eigenspaces,
        }

    # The harmonic sectors must reproduce H^0=[5,1], H^1=0, and the
    # T-Q6-SHEAF-003 decomposition of H^2, independently from its Euler sum.
    h0 = reports["degree_0"]["eigenspaces"][0]["irreducibles"]
    h1_dimension = reports["degree_1"]["zero_eigenspace_scalar_dimension"]
    h2 = reports["degree_2"]["eigenspaces"][0]["irreducibles"]
    if h0 != {"5 1": {"multiplicity": 1, "irrep_dimension": 5}}:
        raise AssertionError(f"unexpected harmonic H0 representation: {h0}")
    if h1_dimension != 0:
        raise AssertionError(f"flat H1 must vanish, got dimension {h1_dimension}")
    if sum(item["coefficient_multiplicity"] for item in
           reports["degree_2"]["eigenspaces"][:1]) != 555:
        raise AssertionError("harmonic H2 coefficient dimension must be 555")

    return {
        "status": "NUMERIC_S6_ISOTYPIC_SPECTRAL_AUDIT",
        "group": "S6",
        "coefficient_fiber_dimension": FIBER_DIM,
        "operator_convention": {
            "L0": "D0.T @ D0",
            "L1": "D0 @ D0.T + D1.T @ D1",
            "L2": "D1 @ D1.T",
            "coefficient_extension": "Lk tensor I_5",
        },
        "tolerances": {
            "eigenvalue_cluster": eigenvalue_tolerance,
            "eigenspace_invariance": invariance_tolerance,
        },
        "generator_equivariance_residuals": generator_residuals,
        "degrees": reports,
        "epistemic_status": (
            "NUMERIC_EIGENVALUES_AND_EIGENSPACE_TRACES; exact integer "
            "character inner products conditional on numerically resolved "
            "eigenspaces. Not an exact algebraic spectral certificate."
        ),
    }
