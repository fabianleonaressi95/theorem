"""T296: exact Galois transport of the 3 and 3' H3-Q6 eigenspaces.

The conjugation sqrt(5) -> -sqrt(5) is tested at matrix level and then on
every base-field eigenspace certified by T295. Transported vectors must have
zero residual in the conjugate block and span exactly the target eigenspace.
All computations are exact in Q(sqrt(5)).
"""
from sympy import Matrix, Rational, sqrt, sympify, simplify


def _decode_matrix(block):
    def decode(entry):
        return Rational(entry["rational"]) + Rational(entry["sqrt5"]) * sqrt(5)
    return Matrix([[decode(value) for value in row] for row in block["matrix"]])


def _exact(value):
    return simplify(sympify(value, locals={"sqrt": sqrt}))


def _sigma(value):
    return simplify(_exact(value).subs(sqrt(5), -sqrt(5)))


def _vectors(record):
    return [
        Matrix([_exact(entry) for entry in vector])
        for vector in record["basis_vectors"]
    ]


def _rank_of_vectors(vectors, dimension):
    if not vectors:
        return 0
    return Matrix.hstack(*vectors).rank()


def _find_eigenspace(block_record, eigenvalue):
    matches = [
        item for item in block_record["certified_base_field_eigenspaces"]
        if simplify(_exact(item["eigenvalue"]) - eigenvalue) == 0
    ]
    if len(matches) != 1:
        raise AssertionError(
            f"expected one target eigenspace at eigenvalue {eigenvalue}, found {len(matches)}"
        )
    return matches[0]


def audit():
    from audits.t285_h3_q6_golden_fourier_blocks import audit as t285_audit
    from audits.t295_h3_q6_exact_eigenvector_certificates import audit as t295_audit

    golden = t285_audit()["blocks"]
    spectral = t295_audit()
    matrices = {
        f'{block["irrep"]}_{block["C2_sign"]}': _decode_matrix(block)
        for block in golden
    }
    eigenspaces = {block["label"]: block for block in spectral["blocks"]}

    if len(matrices) != 4 or len(eigenspaces) != 8:
        raise AssertionError("T296 expects four golden matrices and eight total spectral blocks")

    matrix_checks = {}
    transport_records = []
    total_eigenspaces = 0
    total_vectors = 0

    for sign in ("+", "-"):
        source_label = f"3_{sign}"
        target_label = f"3'_{sign}"
        source_matrix = matrices[source_label]
        target_matrix = matrices[target_label]
        conjugated_matrix = source_matrix.applyfunc(_sigma)
        matrix_equal = conjugated_matrix == target_matrix
        matrix_checks[sign] = {
            "entrywise_galois_conjugacy": bool(matrix_equal),
            "dimension": source_matrix.rows,
        }
        if not matrix_equal:
            raise AssertionError(f"Fourier matrices are not Galois conjugate for sign {sign}")

        source_record = eigenspaces[source_label]
        target_record = eigenspaces[target_label]
        for source_eigenspace in source_record["certified_base_field_eigenspaces"]:
            source_value = _exact(source_eigenspace["eigenvalue"])
            target_value = _sigma(source_value)
            target_eigenspace = _find_eigenspace(target_record, target_value)

            source_vectors = _vectors(source_eigenspace)
            transported_vectors = [
                vector.applyfunc(_sigma) for vector in source_vectors
            ]
            target_vectors = _vectors(target_eigenspace)

            residuals_zero = all(
                all(
                    simplify(entry) == 0
                    for entry in (target_matrix * vector - target_value * vector)
                )
                for vector in transported_vectors
            )
            if not residuals_zero:
                raise AssertionError(
                    f"Galois-transported vector has nonzero residual: {source_label}, {source_value}"
                )

            transported_rank = _rank_of_vectors(transported_vectors, target_matrix.rows)
            target_rank = _rank_of_vectors(target_vectors, target_matrix.rows)
            combined_rank = _rank_of_vectors(
                transported_vectors + target_vectors, target_matrix.rows
            )
            same_subspace = (
                transported_rank == len(transported_vectors)
                and target_rank == len(target_vectors)
                and combined_rank == transported_rank == target_rank
            )
            if not same_subspace:
                raise AssertionError(
                    f"transported vectors do not span target eigenspace: "
                    f"{source_label}, {source_value}"
                )

            transport_records.append({
                "source_block": source_label,
                "target_block": target_label,
                "source_eigenvalue": str(source_value),
                "target_eigenvalue": str(target_value),
                "source_geometric_multiplicity": len(source_vectors),
                "target_geometric_multiplicity": len(target_vectors),
                "transported_residuals_zero": True,
                "transported_vectors_independent": True,
                "transported_span_equals_target_eigenspace": True,
            })
            total_eigenspaces += 1
            total_vectors += len(transported_vectors)

        # The involution must transport back, not merely in one direction.
        for target_eigenspace in target_record["certified_base_field_eigenspaces"]:
            target_value = _exact(target_eigenspace["eigenvalue"])
            source_value = _sigma(target_value)
            source_eigenspace = _find_eigenspace(source_record, source_value)
            reverse_vectors = [v.applyfunc(_sigma) for v in _vectors(target_eigenspace)]
            source_vectors = _vectors(source_eigenspace)
            if _rank_of_vectors(reverse_vectors + source_vectors, source_matrix.rows) != len(source_vectors):
                raise AssertionError(f"reverse Galois transport failed for {target_label}")

    return {
        "input_certificates": ["T285", "T295"],
        "automorphism": "Q(sqrt(5)) -> Q(sqrt(5)), sqrt(5) |-> -sqrt(5)",
        "matrix_level": matrix_checks,
        "transported_eigenspaces": transport_records,
        "transported_eigenspace_count": total_eigenspaces,
        "transported_vector_count": total_vectors,
        "scope": {
            "entrywise_conjugacy_of_3_and_3prime_fourier_matrices": "EXACT_CERTIFICATE",
            "forward_and_reverse_transport_of_certified_base_field_eigenspaces": "EXACT_CERTIFICATE",
            "base_field_eigenvectors_in_the_3_and_3prime_blocks": (
                "NONE_CERTIFIED; zero vectors are transported in this run"
            ),
            "transport_of_higher_degree_roots_and_eigenspaces": "OPEN",
            "canonical_physical_identification_of_conjugate_sectors": "OPEN",
            "PSU_Anti_Twin_selection_rule": "OPEN",
        },
        "status": "EXACT_GALOIS_EIGENSPACE_TRANSPORT_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
