from scripts.audits.q6_selected_3d_link_shellings import (
    build_link_families,
    is_disk_patch,
    find_shelling,
)


def test_tetrahedron_boundary_patches():
    tetra = (0, 1, 2, 3)
    faces = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    assert is_disk_patch([faces[0]], tetra) is True
    assert is_disk_patch([faces[0], faces[1]], tetra) is True
    assert is_disk_patch(faces[:3], tetra) is True
    assert is_disk_patch(faces, tetra) == "sphere"
    assert is_disk_patch([], tetra) is False
    assert is_disk_patch([faces[0], faces[3]], tetra) is True


def test_all_ambient_2_face_link_families_reconstruct():
    links = build_link_families()
    assert len(links) == 54832
    assert sum(len(facets) for facets in links.values()) == 46080 * 35
    assert all(len(tetrahedron) == 4 for facets in links.values()
               for tetrahedron, _ in facets)


def test_backtracking_shelling_search():
    singleton = find_shelling([(0, 1, 2, 3)])
    assert singleton["order"] == ((0, 1, 2, 3),)
    assert not singleton["budget_exhausted"]
    # A zero search budget is reported as unresolved, not as a negative result.
    limited = find_shelling([(0, 1, 2, 3), (0, 1, 2, 4)], max_states=0)
    assert limited["order"] is None
    assert limited["budget_exhausted"]
    # Two tetrahedra glued along one triangular face form a PL 3-ball.
    glued = find_shelling([(0, 1, 2, 3), (0, 1, 2, 4)])
    assert glued["order"] is not None
    assert not glued["budget_exhausted"]
    # Disjoint tetrahedra cannot be a shellable connected 3-ball.
    disjoint = find_shelling([(0, 1, 2, 3), (4, 5, 6, 7)])
    assert disjoint["order"] is None
    assert not disjoint["budget_exhausted"]
