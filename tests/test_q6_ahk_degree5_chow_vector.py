from scripts.q6_ahk_degree5_chow_vector import compute_certificate


def test_exact_degree_five_chow_vector():
    result = compute_certificate()
    vector = result["degree_vector"]
    assert result["basis_dimension"] == 126
    assert len(vector) == 126
    assert vector[:5] == [6, 60, 120, 60, 6]
    assert vector[-1] == 720
    assert result["linear_relation_checks"] == 122430
    assert result["linear_relation_failures"] == 0
    assert sum(vector) == -48


def test_basis_labels_are_unique_and_complete():
    result = compute_certificate(run_relation_audit=False)
    labels = [
        (tuple(row["exponents"]), tuple(row["block_sizes"]))
        for row in result["basis"]
    ]
    assert len(labels) == len(set(labels)) == 126
    assert all(sum(a) == 5 for a, _ in labels)
    assert all(sum(b) == 6 and all(x > 0 for x in b) for _, b in labels)
