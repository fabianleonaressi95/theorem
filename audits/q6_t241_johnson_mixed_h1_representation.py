"""T241: compare the Q6 mixed 49-sector with Johnson-surface H1.

The audit restricts the 49 mixed functions to the weight-three Johnson
vertices, computes the exact restriction rank, and tests the block
permutation subgroup that actually preserves the T228 face system.
It also records the unavoidable fact that the simplicial coboundary of
a restricted vertex function is exact and hence zero in H^1.
"""
from itertools import combinations, permutations
from pathlib import Path
import importlib.util
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T228 = load("audits/q6_t228_nonorientable_johnson_surface.py", "t241_t228")


def permute_mask(mask, p):
    out = 0
    for i in range(6):
        if (mask >> i) & 1:
            out |= 1 << p[i]
    return out


def parity(seq):
    inv = sum(seq[i] > seq[j] for i in range(len(seq)) for j in range(i + 1, len(seq)))
    return -1 if inv % 2 else 1


def block_permutations():
    # S3 x S3 together with the exchange of the two 3-bit blocks.
    for p0 in permutations(range(3)):
        for p1 in permutations(range(3)):
            for swap in (0, 1):
                p = [None] * 6
                for i in range(3):
                    if not swap:
                        p[i], p[i + 3] = p0[i], p1[i] + 3
                    else:
                        p[i], p[i + 3] = p1[i] + 3, p0[i]
                yield tuple(p)


def mixed_basis():
    # 64 rows, 49 columns: (delta_rep,a-delta_rep,0) tensor
    # (delta_sign,b-delta_sign,0), in the T201 bit convention.
    B = sp.zeros(64, 49)
    col = 0
    for a in range(1, 8):
        for b in range(1, 8):
            for label in range(64):
                rep, sign = label >> 3, label & 7
                B[label, col] = (int(rep == a) - int(rep == 0)) * (
                    int(sign == b) - int(sign == 0)
                )
            col += 1
    return B


def audit():
    vertices = list(T228.VERTICES)
    vid = {v: i for i, v in enumerate(vertices)}
    edges = list(T228.EDGES)
    faces = [tuple(sorted(f)) for f in T228.FACES]
    assert (len(vertices), len(edges), len(faces)) == (20, 90, 60)

    # Q6 labels use low three bits = sign, high three bits = rep.
    labels = [sum((int(bit) << i) for i, bit in enumerate(v)) for v in vertices]
    B = mixed_basis()
    restriction = sp.zeros(20, 49)
    for i, label in enumerate(labels):
        for j in range(49):
            restriction[i, j] = B[label, j]
    restriction_rank = restriction.rank()
    assert restriction_rank == 20

    # Simplicial coboundary C^0 -> C^1 in canonical edge orientations.
    D0 = sp.zeros(90, 20)
    for j, (u, v) in enumerate(edges):
        D0[j, vid[u]] = -1
        D0[j, vid[v]] = 1
    exact_gradients = D0 * restriction
    assert D0.rank() == 19
    assert exact_gradients.rank() == 19

    face_set = {tuple(sorted(f)) for f in faces}
    valid = []
    chars_h1 = []
    chars_mixed = []
    P = B * (B.T * B).inv() * B.T
    for p in block_permutations():
        vmap = {
            v: "".join(
                "1" if (permute_mask(sum(int(bit) << i for i, bit in enumerate(v)), p) >> i) & 1 else "0"
                for i in range(6)
            )
            for v in vertices
        }
        mapped_faces = {tuple(sorted(vmap[v] for v in f)) for f in faces}
        if mapped_faces != face_set:
            continue
        valid.append(p)

        # Signed traces on the simplicial chain groups C0,C1,C2.
        tr0 = sum(vmap[v] == v for v in vertices)
        tr1 = 0
        for e in edges:
            image = (vmap[e[0]], vmap[e[1]])
            if tuple(sorted(image)) == e:
                tr1 += 1 if image == e else -1
        tr2 = 0
        for f in faces:
            image = tuple(vmap[v] for v in f)
            if tuple(sorted(image)) == f:
                canonical = tuple(sorted(image))
                order = [canonical.index(x) for x in image]
                tr2 += parity(order)
        # T228 is connected, closed and nonorientable: H0=Q, H2=0.
        chars_h1.append(1 - (tr0 - tr1 + tr2))

        # Character of V11 is trace of its orthogonal projector times
        # the permutation on the 64 Q6 vertices.
        permuted = [permute_mask(i, p) for i in range(64)]
        chars_mixed.append(sum(P[permuted[i], i] for i in range(64)))

    group_order = len(valid)
    assert group_order > 0
    hom_numerator = sum(a * b for a, b in zip(chars_mixed, chars_h1))
    hom_dimension = sp.simplify(hom_numerator / group_order)
    assert hom_dimension.is_Integer and hom_dimension >= 0

    # The subgroup must preserve the mixed sector for the character
    # comparison to be meaningful. Check projector equivariance exactly.
    invariant = True
    for p in valid:
        pm = [permute_mask(i, p) for i in range(64)]
        for i in range(64):
            for j in range(64):
                if P[pm[i], pm[j]] != P[i, j]:
                    invariant = False
                    break
            if not invariant:
                break
        if not invariant:
            break

    return {
        "johnson_surface_f_vector": [20, 90, 60],
        "q6_mixed_sector_dimension": 49,
        "restriction_matrix_shape": [20, 49],
        "restriction_rank": restriction_rank,
        "restriction_is_surjective_onto_vertex_cochains": True,
        "block_permutation_group_order": 72,
        "johnson_surface_automorphism_subgroup_order": group_order,
        "surface_automorphism_permutations": [list(p) for p in valid],
        "surface_H1_character_values": [int(x) for x in chars_h1],
        "mixed_sector_character_values": [int(x) for x in chars_mixed],
        "mixed_sector_invariant_under_surface_subgroup": invariant,
        "surface_H1_dimension_over_Q": 11,
        "mixed_H1_character_inner_product": str(hom_dimension),
        "mixed_sector_C2_eigenspace_dimensions": [
            int((49 + chars_mixed[1]) // 2),
            int((49 - chars_mixed[1]) // 2),
        ],
        "surface_H1_C2_eigenspace_dimensions": [
            int((11 + chars_h1[1]) // 2),
            int((11 - chars_h1[1]) // 2),
        ],
        "mixed_gradient_rank": exact_gradients.rank(),
        "simplicial_coboundary_rank": D0.rank(),
        "restricted_gradient_is_exact": True,
        "induced_H1_map_from_vertex_gradient_rank": 0,
        "status": "EXACT_CERTIFICATE for restriction, coboundary obstruction, and C2 character calculation",
        "scope": "No canonical nonzero map V11 -> H1 is supplied by vertex restriction followed by simplicial coboundary."
    }


if __name__ == "__main__":
    print(audit())
