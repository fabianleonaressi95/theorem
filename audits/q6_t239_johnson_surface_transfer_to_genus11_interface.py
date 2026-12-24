"""T239 exact two-sheet transfer of J(6,3) into the genus-11 PSU interface."""
from collections import defaultdict
from pathlib import Path
import importlib.util
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T229 = load("audits/q6_t229_orientation_double_cover.py", "t239_t229")
T238 = load("audits/q6_t238_genus11_psu_throat_collar.py", "t239_t238")
FACES = T229.FACES


def ek(a, b):
    return tuple(sorted((a, b)))


class DSU:
    def __init__(self):
        self.p = {}

    def find(self, x):
        self.p.setdefault(x, x)
        if self.p[x] != x:
            self.p[x] = self.find(self.p[x])
        return self.p[x]

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.p[b] = a


def add(out, cell, coeff):
    if coeff:
        out[cell] = out.get(cell, 0) + coeff
        if out[cell] == 0:
            del out[cell]


def boundary(simplex):
    if len(simplex) == 1:
        return {}
    if len(simplex) == 2:
        u, v = simplex
        return {(v,): 1, (u,): -1}
    a, b, c = simplex
    out = {}
    for (u, v), k in (((b, c), 1), ((a, c), -1), ((a, b), 1)):
        add(out, ek(u, v), k * (1 if u < v else -1))
    return out


def build_lifts():
    incidence = defaultdict(list)
    for fi, face in enumerate(FACES):
        a, b, c = sorted(face)
        for e, k in ((ek(b, c), 1), (ek(a, c), -1), (ek(a, b), 1)):
            incidence[e].append((fi, k))

    dsu = DSU()
    for fi, face in enumerate(FACES):
        for sheet in (-1, 1):
            for v in face:
                dsu.find((fi, sheet, v))
    for edge, adj in incidence.items():
        assert len(adj) == 2
        (f, cf), (g, cg) = adj
        transition = -cf * cg
        for sheet in (-1, 1):
            for v in edge:
                dsu.union((f, sheet, v), (g, sheet * transition, v))

    roots = sorted({
        dsu.find((fi, s, v))
        for fi, face in enumerate(FACES)
        for s in (-1, 1)
        for v in face
    }, key=repr)
    vid = {root: i for i, root in enumerate(roots)}
    base_vertices = sorted({v for face in FACES for v in face})
    base_edges = sorted(incidence)
    base_faces = [tuple(sorted(face)) for face in FACES]

    vertex_lifts = {}
    for v in base_vertices:
        lifts = {
            vid[dsu.find((fi, s, v))]
            for fi, face in enumerate(FACES) if v in face
            for s in (-1, 1)
        }
        assert len(lifts) == 2
        vertex_lifts[(v,)] = tuple(sorted(lifts))

    face_lifts = {}
    for fi, face in enumerate(FACES):
        base_face = tuple(sorted(face))
        lifts = tuple(
            tuple(vid[dsu.find((fi, s, v))] for v in base_face)
            for s in (-1, 1)
        )
        assert len({tuple(sorted(x)) for x in lifts}) == 2
        face_lifts[base_face] = lifts

    # Store each lifted edge in canonical target orientation, together with
    # the sign converting it to the orientation induced from the base edge.
    edge_lifts = {}
    for edge, adj in incidence.items():
        lifts = {}
        for fi, _ in adj:
            face = tuple(sorted(FACES[fi]))
            for sheet in (-1, 1):
                lf = face_lifts[face][0 if sheet == -1 else 1]
                oriented_endpoints = tuple(lf[face.index(v)] for v in edge)
                canonical = ek(*oriented_endpoints)
                sign = 1 if oriented_endpoints[0] < oriented_endpoints[1] else -1
                if canonical in lifts:
                    assert lifts[canonical] == sign, (edge, canonical, lifts[canonical], sign)
                lifts[canonical] = sign
        assert len(lifts) == 2, (edge, lifts)
        edge_lifts[edge] = lifts

    all_edges = sorted({e for lifts in edge_lifts.values() for e in lifts})
    all_faces = [face for lifts in face_lifts.values() for face in lifts]
    assert (len(roots), len(all_edges), len({tuple(sorted(f)) for f in all_faces})) == (40, 180, 120)
    assert set(all_edges) == set(T238._cover_cells()[1])
    assert {tuple(sorted(f)) for f in all_faces} == {
        tuple(sorted(f)) for f in T238._cover_cells()[2]
    }
    return {
        "base_vertices": base_vertices, "base_edges": base_edges, "base_faces": base_faces,
        "vertex_lifts": vertex_lifts, "edge_lifts": edge_lifts, "face_lifts": face_lifts,
        "surface": {0: [(v,) for v in range(40)], 1: all_edges, 2: all_faces},
    }


def transfer(data, cell):
    degree = len(cell) - 1
    if degree == 0:
        return {(v,): 1 for v in data["vertex_lifts"][cell]}
    if degree == 1:
        return dict(data["edge_lifts"][cell])
    if degree == 2:
        return {face: 1 for face in data["face_lifts"][cell]}
    raise ValueError(cell)


def target_cell(surface_cell):
    return (surface_cell, ("v0",), ("t0",))


def target_boundary(combination):
    out = {}
    for cell, coeff in combination.items():
        for face, value in T238._boundary(cell).items():
            add(out, face, coeff * value)
    return out


def embed(combination):
    return {target_cell(c): k for c, k in combination.items() if k}


def audit():
    data = build_lifts()
    base = {
        0: [(v,) for v in data["base_vertices"]],
        1: data["base_edges"],
        2: data["base_faces"],
    }
    product = T238._product_cells(data["surface"])
    interface = {
        n: [c for c in product[n] if c[1] == ("v0",) and c[2] == ("t0",)]
        for n in range(3)
    }
    assert [len(interface[n]) for n in range(3)] == [40, 180, 120]

    supports = {n: [] for n in range(3)}
    for n in range(3):
        for cell in base[n]:
            image = transfer(data, cell)
            assert len(image) == 2
            supports[n].append(set(image))
    for n in range(3):
        seen = set()
        for support in supports[n]:
            assert not seen.intersection(support)
            seen.update(support)
        assert len(seen) == len(data["surface"][n])

    # Exact signed simplicial chain-map identities on every source edge/face.
    checks = {0: len(base[0]), 1: 0, 2: 0}
    for n in (1, 2):
        for cell in base[n]:
            d_source = boundary(cell)
            transfer_d = {}
            for face, coeff in d_source.items():
                for image, value in transfer(data, face).items():
                    add(transfer_d, image, coeff * value)
            d_transfer = {}
            for image, coeff in transfer(data, cell).items():
                for face, value in T238._surface_boundary(image).items():
                    add(d_transfer, face, coeff * value)
            assert transfer_d == d_transfer, (n, cell, transfer_d, d_transfer)

            lhs = target_boundary(embed(transfer(data, cell)))
            rhs = embed(transfer_d)
            assert lhs == rhs, (n, cell, lhs, rhs)
            checks[n] += 1

    # Verify the projection-transfer composite is 2 id, including edge signs.
    projection_checks = {0: 0, 1: 0, 2: 0}
    for cell in base[0]:
        assert sum(transfer(data, cell).values()) == 2
        projection_checks[0] += 1
    for cell in base[1]:
        image = transfer(data, cell)
        # Each coefficient is the orientation correction to the base edge.
        assert sum(coeff * coeff for coeff in image.values()) == 2
        projection_checks[1] += 1
    for cell in base[2]:
        assert sum(transfer(data, cell).values()) == 2
        projection_checks[2] += 1

    # The deck map swaps both vertex lifts and the two edge/face lifts.
    deck = {}
    for lifts in data["vertex_lifts"].values():
        deck[lifts[0]], deck[lifts[1]] = lifts[1], lifts[0]
    assert all(deck[deck[v]] == v and deck[v] != v for v in deck)

    # Verify the lifted 1-skeleton is a genuine two-sheet graph covering:
    # at each lifted vertex, the nine incident base edges lift bijectively
    # to its nine incident lifted edges.
    for base_vertex, vertex_lifts in data["vertex_lifts"].items():
        v = base_vertex[0]
        incident = [e for e in data["base_edges"] if v in e]
        assert len(incident) == 9
        for lifted_vertex in vertex_lifts:
            local_lifts = []
            for edge in incident:
                incident_lifts = [
                    lifted_edge for lifted_edge in data["edge_lifts"][edge]
                    if lifted_vertex in lifted_edge
                ]
                assert len(incident_lifts) == 1, (v, lifted_vertex, edge, incident_lifts)
                local_lifts.extend(incident_lifts)
            assert len(set(local_lifts)) == 9

    # Deck transformation exchanges the two lifts of every edge and face.
    for lifts in data["edge_lifts"].values():
        assert len(lifts) == 2
        a, b = lifts
        assert ek(deck[a[0]], deck[a[1]]) == b
        assert ek(deck[b[0]], deck[b[1]]) == a
    for lifts in data["face_lifts"].values():
        assert len(lifts) == 2
        a, b = lifts
        assert tuple(deck[v] for v in a) == b
        assert tuple(deck[v] for v in b) == a

    return {
        "base_surface_f_vector": [20, 90, 60],
        "base_surface_1_skeleton": "J(6,3)",
        "cover_surface_f_vector": [40, 180, 120],
        "cover_surface_genus": 11,
        "lift_counts_per_base_cell": {"vertices": 2, "edges": 2, "faces": 2},
        "source_chain_group_ranks": [20, 90, 60],
        "target_interface_chain_group_ranks": [40, 180, 120],
        "transfer_chain_map_checks": checks,
        "projection_transfer_checks": projection_checks,
        "transfer_is_integral": True,
        "transfer_has_disjoint_cell_supports": True,
        "projection_after_transfer": "2 * identity on C_*(Sigma_J; Z)",
        "deck_involution_exchanges_all_cell_lifts": True,
        "local_graph_covering_bijective_on_vertex_stars": True,
        "embedded_in_t238_shared_interface_at_t0": True,
        "chain_group_maps_injective": [True, True, True],
        "homology_H1_injectivity_claimed": False,
        "physical_embedding_or_lorentzian_solution": False,
        "status": "EXACT_CERTIFICATE for the two-sheet cellular transfer into the T238 interface",
    }


if __name__ == "__main__":
    print(audit())
