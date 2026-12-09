"""Compare the W(D3) and cube-rotation actions on the 8 Jitterbug panels.

Both groups have order 24 and are isomorphic to S4 (verified via the
derived series 24 -> 12 -> 4 -> 1 with G'~=A4, G''~=V4). They act
faithfully on the 8 sign-vector vertices {+-1}^3 (= cube vertices =
cuboctahedron triangular faces = Jitterbug panels), but the actions
differ structurally:

- W(D3) (even sign changes) preserves the even/odd parity splitting:
  TWO orbits of 4 = the two inscribed tetrahedra. On each tetrahedron
  it acts as the full S4 on 4 points (24 distinct perms, trivial
  kernel) — matching the Jitterbug M_T tetrahedral branch.
- The rotation group (det=+1 signed permutations) acts transitively on
  all 8 vertices (single orbit), mixing the two tetrahedra.

The cycle-type multisets differ, so the two permutation actions are
provably inequivalent: the abstract isomorphism W(D3)~=S4~=Rot(cube)
does not lift to an action identification on the 8 panels.
"""
from __future__ import annotations

import itertools
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_jitterbug_q3_wd3 import Q3_VERTICES, act_wd3, wd3_elements

VERTS = list(Q3_VERTICES)
IDX = {v: i for i, v in enumerate(VERTS)}
E = tuple(range(8))


def perm_of(fn):
    return tuple(IDX[fn(v)] for v in VERTS)


def pcomp(p, q):
    return tuple(p[q[i]] for i in range(8))


def cycle_type(p):
    seen = [False] * 8
    lens = []
    for i in range(8):
        if not seen[i]:
            j, l = i, 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            lens.append(l)
    return tuple(sorted(lens))


def derived(G):
    def pinv(p):
        r = [0] * 8
        for i, j in enumerate(p):
            r[j] = i
        return tuple(r)

    def comm(a, b):
        return pcomp(pcomp(pinv(a), pinv(b)), pcomp(a, b))

    H = {E}
    for a in G:
        for b in G:
            H.add(comm(a, b))
    changed = True
    while changed:
        changed = False
        for a in list(H):
            for b in list(H):
                for c in (pcomp(a, b), pinv(a)):
                    if c not in H:
                        H.add(c)
                        changed = True
    return H


def rotation_elements():
    """det=+1 signed permutation matrices acting on sign vectors."""
    out = []
    for perm in itertools.permutations(range(3)):
        inv = sum(1 for i in range(3) for j in range(i + 1, 3)
                  if perm[i] > perm[j])
        sgn_perm = -1 if inv % 2 else 1
        for signs in itertools.product((1, -1), repeat=3):
            if sgn_perm * signs[0] * signs[1] * signs[2] != 1:
                continue
            out.append((perm, signs))
    return out


def act_signed(element, v):
    perm, signs = element
    return tuple(signs[i] * v[perm[i]] for i in range(3))


def audit():
    wd3 = [perm_of(lambda v, g=g: act_wd3(g, v)) for g in wd3_elements()]
    rot = [perm_of(lambda v, g=g: act_signed(g, v))
           for g in rotation_elements()]
    wd3_set, rot_set = set(wd3), set(rot)

    # group closure sanity
    wd3_closed = all(pcomp(a, b) in wd3_set for a in wd3 for b in wd3)
    rot_closed = all(pcomp(a, b) in rot_set for a in rot for b in rot)

    # derived series signature (S4: |G'|=12, |G''|=4)
    g1_w = derived(wd3)
    g2_w = derived(list(g1_w))
    wd3_series = [len(g1_w), len(g2_w)]
    g1_r = derived(rot)
    g2_r = derived(list(g1_r))
    rot_series = [len(g1_r), len(g2_r)]

    ct_w = Counter(cycle_type(p) for p in wd3)
    ct_r = Counter(cycle_type(p) for p in rot)

    # orbit structure under each group action on the 8 vertices
    def orbits(group):
        unseen = set(range(8))
        out = []
        while unseen:
            seed = next(iter(unseen))
            orb = {seed}
            frontier = [seed]
            while frontier:
                i = frontier.pop()
                for p in group:
                    j = p[i]
                    if j not in orb:
                        orb.add(j)
                        frontier.append(j)
            unseen -= orb
            out.append(sorted(orb))
        return sorted(len(o) for o in out)

    wd3_orbits = orbits(wd3)
    rot_orbits = orbits(rot)

    # W(D3) preserves the even/odd parity splitting of sign vectors:
    # two tetrahedral orbits of 4. Check the induced action on one
    # orbit is the full S4 (24 distinct perms, trivial kernel).
    even_orbit = [i for i, v in enumerate(VERTS)
                  if sum(1 for x in v if x == -1) % 2 == 0]
    eidx = {vi: k for k, vi in enumerate(even_orbit)}
    tetra_perms = {tuple(eidx[p[vi]] for vi in even_orbit) for p in wd3}
    id4 = tuple(range(4))
    kernel = [p for p in wd3
              if tuple(eidx[p[vi]] for vi in even_orbit) == id4]

    return {
        "wd3_size": len(wd3_set),
        "rot_size": len(rot_set),
        "wd3_closed": wd3_closed,
        "rot_closed": rot_closed,
        "wd3_derived_sizes": wd3_series,
        "rot_derived_sizes": rot_series,
        "wd3_orbit_sizes": wd3_orbits,
        "rot_orbit_sizes": rot_orbits,
        "wd3_two_tetrahedral_orbits": wd3_orbits == [4, 4],
        "rot_transitive_single_orbit": rot_orbits == [8],
        "s4_action_on_even_tetrahedron": len(tetra_perms) == 24,
        "kernel_on_even_tetrahedron": len(kernel) == 1,
        "wd3_cycle_types": {str(k): v for k, v in ct_w.items()},
        "rot_cycle_types": {str(k): v for k, v in ct_r.items()},
        "cycle_type_multisets_equal": ct_w == ct_r,
        "shared_permutations": len(wd3_set & rot_set),
        "inequivalent_actions": ct_w != ct_r,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
