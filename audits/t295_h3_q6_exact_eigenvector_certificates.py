"""T295: exact residual and independence certificates for base-field eigenvectors.

T286 supplies exact Fourier matrices and eigenvectors for linear factors over
Q or Q(sqrt(5)). T295 independently reconstructs the matrices and checks
(M-lambda I)v=0 exactly, together with basis independence and dimension.
No numerical eigenvalue or physical interpretation is introduced.
"""
from sympy import Matrix, Rational, sqrt, sympify, simplify


def _rational_matrix(block):
    return Matrix([[Rational(value) for value in row] for row in block["matrix"]])


def _golden_matrix(block):
    def decode(entry):
        return Rational(entry["rational"]) + Rational(entry["sqrt5"]) * sqrt(5)
    return Matrix([[decode(value) for value in row] for row in block["matrix"]])


def _exact(value):
    return simplify(sympify(value, locals={"sqrt": sqrt}))


def audit():
    from audits.t286_h3_q6_exact_spectral_decomposition import audit as t286_audit
    from audits.t284_h3_q6_noncentral_fourier_blocks import audit as t284_audit
    from audits.t285_h3_q6_golden_fourier_blocks import audit as t285_audit

    spectral = t286_audit()
    rational = t284_audit()["blocks"]
    golden = t285_audit()["blocks"]
    matrices = {}
    for block in rational:
        label = f'{block["irrep"]}_{block["C2_sign"]}'
        matrices[label] = (_rational_matrix(block), "Q")
    for block in golden:
        label = f'{block["irrep"]}_{block["C2_sign"]}'
        matrices[label] = (_golden_matrix(block), "Q(sqrt(5))")

    if len(matrices) != 8 or len(spectral["blocks"]) != 8:
        raise AssertionError("expected exactly eight Fourier blocks")

    records = []
    total_vectors = 0
    for block in spectral["blocks"]:
        label = block["label"]
        if label not in matrices:
            raise AssertionError(f"no reconstructed matrix for block {label}")
        matrix, field = matrices[label]
        n = block["dimension"]
        if matrix.shape != (n, n):
            raise AssertionError(f"dimension mismatch in {label}")

        eigenspace_records = []
        for eigenspace in block["eigenspaces_over_base_field"]:
            eigenvalue = _exact(eigenspace["eigenvalue"])
            vectors = [
                Matrix([_exact(entry) for entry in vector])
                for vector in eigenspace["basis"]
            ]
            if not vectors:
                raise AssertionError(f"empty eigenbasis recorded for {label}")

            residual_checks = []
            for vector in vectors:
                residual = matrix * vector - eigenvalue * vector
                residual_checks.append(all(simplify(entry) == 0 for entry in residual))
            if not all(residual_checks):
                raise AssertionError(f"nonzero exact eigenvector residual in {label}")

            basis_matrix = Matrix.hstack(*vectors)
            independent = basis_matrix.rank() == len(vectors)
            if not independent:
                raise AssertionError(f"dependent eigenvectors in {label}")

            geometric = len(vectors)
            if geometric != eigenspace["geometric_multiplicity"]:
                raise AssertionError(f"geometric multiplicity mismatch in {label}")
            if geometric > eigenspace["algebraic_multiplicity"]:
                raise AssertionError(f"geometric multiplicity exceeds algebraic in {label}")

            total_vectors += geometric
            eigenspace_records.append({
                "eigenvalue": str(eigenvalue),
                "algebraic_multiplicity": eigenspace["algebraic_multiplicity"],
                "geometric_multiplicity": geometric,
                "exact_residuals_zero": True,
                "basis_linearly_independent": True,
                "basis_vectors": [list(map(str, vector)) for vector in vectors],
            })

        records.append({
            "label": label,
            "dimension": n,
            "coefficient_field": field,
            "certified_base_field_eigenspaces": eigenspace_records,
            "number_of_certified_eigenvectors": sum(
                item["geometric_multiplicity"] for item in eigenspace_records
            ),
        })

    if total_vectors == 0:
        raise AssertionError("no base-field eigenvectors were certified")

    return {
        "input_certificates": ["T284", "T285", "T286"],
        "arithmetic": "exact over Q and Q(sqrt(5)); no floating-point arithmetic",
        "blocks": records,
        "total_base_field_eigenvectors": total_vectors,
        "scope": {
            "right_eigenvector_residuals_for_base_field_linear_factors": "EXACT_CERTIFICATE",
            "linear_independence_and_geometric_multiplicity": "EXACT_CERTIFICATE",
            "eigenvectors_for_higher_degree_factors_over_splitting_fields": "OPEN",
            "canonical_eigenbasis_under_basis_changes": "OPEN",
            "Galois_transport_of_all_eigenvectors_between_3_and_3prime": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
        "status": "EXACT_BASE_FIELD_EIGENVECTOR_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
