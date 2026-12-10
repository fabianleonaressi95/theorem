"""T240 exact integral H1 map induced by the T239 orientation-cover transfer.

Computes the map on integral homology using spanning-tree cycle coordinates
and Smith normal form. Requires sympy.
"""
from collections import defaultdict, deque
from pathlib import Path
import importlib.util
import sys

from sympy import zeros
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T228 = load("audits/q6_t228_nonorientable_johnson_surface.py", "t240_t228")
T229 = load("audits/q6_t229_orientation_double_cover.py", "t240_t229")
T239 = load("audits/q6_t239_johnson_surface_transfer_to_genus11_interface.py", "t240_t239")


def add(out, cell, coeff):
    if coeff:
        out[cell] = out.get(cell, 0) + coeff
        if out[cell] == 0:
            del out[cell]


def tree_cycle_basis(vertices, edges):
    adjacency = {v: set() for v in vertices}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    root = vertices[0]
    parent = {root: None}
    q = deque([root])
    tree = set()
    while q:
        v = q.popleft()
        for w in sorted(adjacency[v]):
            if w not in parent:
                parent[w] = v
                tree.add(tuple(sorted((v, w))))
                q.append(w)
    assert len(parent) == len(vertices)
    assert len(tree) == len(vertices) - 1
    chords = [e for e in edges if e not in tree]
    tree_adj = {v: set() for v in vertices}
    for a, b in tree:
        tree_adj[a].add(b)
        tree_adj[b].add(a)

    def path_chain(start, goal):
        prev = {start: None}
        q = deque([start])
        while q and goal not in prev:
            v = q.popleft()
            for w in sorted(tree_adj[v]):
                if w not in prev:
                    prev[w] = v
                    q.append(w)
        assert goal in prev
        path = []
        v = goal
        while prev[v] is not None:
            u = prev[v]
            path.append((u, v))
            v = u
        path.reverse()
        out = {}
        for u, v in path:
            edge = tuple(sorted((u, v)))
            add(out, edge, 1 if (u, v) == edge else -1)
        return out

    cycles = []
    for u, v in chords:
        cycle = {(u, v): 1}
        # Close the oriented chord u -> v by the tree path v -> u.
        for edge, coeff in path_chain(v, u).items():
            add(cycle, edge, coeff)
        cycles.append(cycle)
    return tree, chords, cycles


def boundary_matrix(faces, chord_row):
    B = zeros(len(chord_row), len(faces))
    for j, face in enumerate(faces):
        for edge, coeff in T239.boundary(tuple(face)).items():
            if edge in chord_row:
                B[chord_row[edge], j] = coeff
    return B


def nonzero_snf_invariants(matrix):
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return [
        abs(int(diagonal[i, i]))
        for i in range(min(diagonal.rows, diagonal.cols))
        if diagonal[i, i] != 0
    ]


def audit():
    data = T239.build_lifts()
    base_vertices = T228.VERTICES
    base_edges = list(T228.EDGES)
    base_faces = [tuple(sorted(f)) for f in T228.FACES]
    cover_vertices = list(range(40))
    cover_edges = list(data["surface"][1])
    cover_faces = list(data["surface"][2])

    assert (len(base_vertices), len(base_edges), len(base_faces)) == (20, 90, 60)
    assert (len(cover_vertices), len(cover_edges), len(cover_faces)) == (40, 180, 120)

    base_tree, base_chords, base_cycles = tree_cycle_basis(base_vertices, base_edges)
    cover_tree, cover_chords, _ = tree_cycle_basis(cover_vertices, cover_edges)
    assert (len(base_chords), len(cover_chords)) == (71, 141)
    base_row = {e: i for i, e in enumerate(base_chords)}
    cover_row = {e: i for i, e in enumerate(cover_chords)}

    B_base = boundary_matrix(base_faces, base_row)
    B_cover = boundary_matrix(cover_faces, cover_row)
    base_snf = nonzero_snf_invariants(B_base)
    cover_snf = nonzero_snf_invariants(B_cover)
    assert len(base_snf) == 60 and base_snf.count(1) == 59 and base_snf.count(2) == 1
    assert len(cover_snf) == 119 and cover_snf.count(1) == 119

    # Transfer every base fundamental cycle to the cover, then read its
    # coordinates in the cover's integral fundamental-cycle basis.
    T = zeros(len(cover_chords), len(base_cycles))
    transferred_cycles = []
    for j, cycle in enumerate(base_cycles):
        lifted_chain = {}
        for edge, coeff in cycle.items():
            for lifted_edge, sign in T239.transfer(data, edge).items():
                add(lifted_chain, lifted_edge, coeff * sign)
        lifted_boundary = {}
        for edge, coeff in lifted_chain.items():
            for vertex, sign in T239.boundary(edge).items():
                add(lifted_boundary, vertex, coeff * sign)
        assert not lifted_boundary, ("transfer did not send cycle to cycle", j, lifted_boundary)
        transferred_cycles.append(lifted_chain)
        for chord, i in cover_row.items():
            T[i, j] = lifted_chain.get(chord, 0)

    # The transfer sends each base face boundary to the sum of its two
    # lifted face boundaries. This is the chain-level relation ensuring
    # that T descends to H1 over Z.
    cover_face_row = {tuple(face): i for i, face in enumerate(cover_faces)}
    P = zeros(len(cover_faces), len(base_faces))
    for j, face in enumerate(base_faces):
        lifts = data["face_lifts"][face]
        assert len(lifts) == 2
        for lift in lifts:
            P[cover_face_row[tuple(lift)], j] += 1
    assert T * B_base == B_cover * P

    # H1(cover)/im(Tr) is the cokernel of [B_cover | T] in Z^141.
    # Its torsion invariant factors are exactly the divisibility/index
    # obstructions to the transfer image being primitive.
    combined = B_cover.row_join(T)
    combined_snf = nonzero_snf_invariants(combined)
    combined_rank = len(combined_snf)
    assert combined_rank == 130, combined_rank
    image_rank = combined_rank - len(cover_snf)
    assert image_rank == 11, image_rank
    cokernel_torsion = [d for d in combined_snf if d > 1]
    quotient_free_rank = len(cover_chords) - combined_rank
    assert quotient_free_rank == 11

    # The deck involution fixes the transfer chain: it exchanges the two
    # lifts while preserving the orientation induced from each base cell.
    deck = {}
    for lifts in data["vertex_lifts"].values():
        deck[lifts[0]], deck[lifts[1]] = lifts[1], lifts[0]
    assert all(deck[deck[v]] == v and deck[v] != v for v in deck)

    def deck_edge_chain(chain):
        out = {}
        for (a, b), coeff in chain.items():
            image = (deck[a], deck[b])
            canonical = tuple(sorted(image))
            sign = 1 if image == canonical else -1
            add(out, canonical, coeff * sign)
        return out

    deck_transfer_checks = 0
    for edge in base_edges:
        tr = T239.transfer(data, edge)
        assert deck_edge_chain(tr) == tr
        deck_transfer_checks += 1
    for face in base_faces:
        lifts = data["face_lifts"][face]
        for lifted_face in lifts:
            image = tuple(deck[v] for v in lifted_face)
            assert image in lifts
        deck_transfer_checks += 1

    # Since H1(base)=Z^11 + Z/2 and H1(cover)=Z^22, the torsion
    # generator maps to zero. The computed rank 11 proves that no nonzero
    # free class is in the kernel.
    assert len(base_chords) - len(base_snf) == 11
    assert len(cover_chords) - len(cover_snf) == 22

    return {
        "base_H1": "Z^11 + Z/2",
        "cover_H1": "Z^22",
        "base_cycle_lattice_rank": 71,
        "cover_cycle_lattice_rank": 141,
        "base_boundary_snf": base_snf,
        "cover_boundary_snf": cover_snf,
        "induced_transfer_rank": image_rank,
        "induced_transfer_kernel": "Z/2 (exactly the torsion subgroup)",
        "free_part_map_injective": True,
        "cokernel_free_rank": quotient_free_rank,
        "cokernel_torsion_invariants": cokernel_torsion,
        "image_is_primitive": len(cokernel_torsion) == 0,
        "deck_transfer_chain_invariance_checks": deck_transfer_checks,
        "deck_invariant_H1_rank_over_Q": image_rank,
        "deck_anti_invariant_H1_rank_over_Q": 22 - image_rank,
        "status": "EXACT_CERTIFICATE for the integral H1 transfer and its Smith invariants",
    }


if __name__ == "__main__":
    print(audit())
