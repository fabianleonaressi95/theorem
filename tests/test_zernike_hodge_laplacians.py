from research.audits.audit_zernike_hodge_laplacians import (
    RF, LOG2, ZERO, build_hodge, audit_smallest_hodge,
)


def test_log2_field_is_exact():
    assert LOG2 + LOG2 == RF((0, 2))
    assert (LOG2 + 1) - LOG2 == RF(1)


def test_exact_metric_adjoints_and_hodge_laplacians():
    adjoints, laplacians = build_hodge(2)
    assert [len(x) for x in laplacians] == [6, 6, 1]
    assert all(len(row) == 6 for row in laplacians[0])
    assert all(len(row) == 6 for row in laplacians[1])
    assert len(laplacians[2][0]) == 1


def test_smallest_hodge_audit():
    assert audit_smallest_hodge() == 73
