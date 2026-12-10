from scripts.audit_kernel64_source_incidence import audit


def cube_source_fixture():
    # Deliberately synthetic test fixture, not Mathieu source data.
    vertices = [format(i, "06b") for i in range(64)]
    edges = []
    for i, a in enumerate(vertices):
        x = int(a, 2)
        for bit in range(6):
            y = x ^ (1 << bit)
            b = format(y, "06b")
            if x < y:
                edges.append([a, b])
    faces = []
    for i in range(6):
        for j in range(i + 1, 6):
            fixed = [k for k in range(6) if k not in (i, j)]
            for mask in range(16):
                base = [0] * 6
                for t, k in enumerate(fixed):
                    base[k] = (mask >> t) & 1
                cyc = []
                for vi, vj in ((0, 0), (1, 0), (1, 1), (0, 1)):
                    b = base[:]
                    b[i], b[j] = vi, vj
                    cyc.append("".join(map(str, b)))
                faces.append(cyc)
    return {
        "provenance": {
            "document": "SYNTHETIC TEST FIXTURE — not source evidence",
            "version": "test-only",
            "extraction_method": "generated from binary 6-cube for validator regression",
        },
        "vertices": vertices,
        "edges": edges,
        "square_faces": faces,
    }


def test_synthetic_cube_fixture_passes_counts_but_not_source_claim():
    report = audit(cube_source_fixture())
    assert report["status"] == "EXACT_CERTIFICATE"
    assert report["counts"] == {"vertices": 64, "edges": 192, "square_faces": 240}
    assert report["graph"]["degree_set"] == [6]
    assert report["graph"]["bipartite"] is True
    assert report["graph"]["cycle_rank"] == 129
    assert report["q6_target_counts_match"] is True
    assert "not a graph/cell-complex isomorphism" in report["warning"]


def test_missing_source_provenance_is_rejected():
    data = cube_source_fixture()
    del data["provenance"]["document"]
    report = audit(data)
    assert report["status"] == "INVALID_INPUT"
    assert any("provenance.document" in error for error in report["errors"])


def test_missing_face_edge_is_rejected():
    data = cube_source_fixture()
    data["edges"].pop()
    report = audit(data)
    assert report["status"] == "INVALID_INPUT"
    assert any("uses non-edges" in error for error in report["errors"])


def test_missing_square_faces_is_not_treated_as_explicitly_empty():
    data = cube_source_fixture()
    del data["square_faces"]
    report = audit(data)
    assert report["status"] == "INCOMPLETE_SOURCE_DATA"
    assert any("absence is not an explicit empty" in error for error in report["errors"])


def test_explicit_empty_square_faces_is_valid_but_not_q6_compatible():
    data = cube_source_fixture()
    data["square_faces"] = []
    report = audit(data)
    assert report["status"] == "EXACT_CERTIFICATE"
    assert report["counts"]["square_faces"] == 0
    assert report["q6_target_counts_match"] is False


def test_kernel64_requires_exactly_64_unique_source_vertices():
    data = cube_source_fixture()
    data["vertices"] = data["vertices"][:-1]
    report = audit(data)
    assert report["status"] == "INVALID_INPUT"
    assert any("exactly 64 unique vertices" in error for error in report["errors"])
