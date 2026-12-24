#!/usr/bin/env python3
"""Test 1 di C60-Q6-KINEMATIC-001: biiezione V(C60) -> 60 stati Q6.

A) Gruppo di rotazione icosaedrico I (ordine 60), generato per chiusura
   da R72 (asse 5-fold) e R120 (asse 3-fold): orbite sull'azione sui
   60 vertici di C60.
B) Conteggio 5-cicli in C60 (facce pentagonali attese: 12).
C) Q6 = ipercubo a 6 bit: bipartizione per parita'.

Ostruzione candidata: Q6 e' bipartito; se C60 ha 5-cicli, nessuna
mappa che preservi l'adiacenza Q6 (Hamming 1) puo' essere iniettiva
sui vertici con gli spigoli C60 dentro.
"""
import json
from pathlib import Path

import numpy as np

from audit_c60_mmff94s_relaxed_coulomb import c60_ideal, ico_vertices

OUT = Path(__file__).resolve().parent.parent / "audits"
OUT.mkdir(exist_ok=True)


def rodrigues(axis, angle_deg):
    k = axis / np.linalg.norm(axis)
    t = np.deg2rad(angle_deg)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * (K @ K)


def rot_key(R):
    return tuple(np.round(R, 7).ravel())


def icosahedral_group():
    """Chiudere {R72, R120} in SO(3): attese 60 rotazioni."""
    ico = ico_vertices()
    # asse 5-fold: direzione di un vertice; asse 3-fold: normale di una faccia
    v5 = ico[0] / np.linalg.norm(ico[0])
    # faccia: tre vertici mutuamente vicini
    d2 = ((ico[:, None] - ico[None]) ** 2).sum(-1)
    dmin = d2[d2 > 0].min()
    adj = [set(np.where(np.isclose(d2[i], dmin))[0]) for i in range(len(ico))]
    tri = None
    for a in range(len(ico)):
        for b in adj[a]:
            if b <= a:
                continue
            for c in adj[a] & adj[b]:
                if c > b:
                    tri = (a, b, c)
                    break
            if tri:
                break
        if tri:
            break
    f = ico[list(tri)].mean(0)
    v3 = f / np.linalg.norm(f)
    gens = [rodrigues(v5, 72.0), rodrigues(v3, 120.0)]
    group = {rot_key(np.eye(3)): np.eye(3)}
    frontier = [np.eye(3)]
    while frontier:
        A = frontier.pop()
        for G in gens:
            for B in (A @ G, G @ A):
                k = rot_key(B)
                if k not in group:
                    group[k] = B
                    frontier.append(B)
    return list(group.values())


def match_perm(R, xyz):
    moved = xyz @ R.T
    perm, used = [], set()
    for p in moved:
        d = np.linalg.norm(xyz - p, axis=1)
        for j in np.argsort(d):
            if j not in used and d[j] < 1e-6:
                perm.append(int(j)); used.add(int(j)); break
        else:
            return None
    return perm


def orbit_sizes(perms):
    seen, sizes = set(), []
    for v in range(60):
        if v in seen:
            continue
        orb, frontier = set(), [v]
        while frontier:
            x = frontier.pop()
            if x in orb:
                continue
            orb.add(x)
            for p in perms:
                y = p[x]
                if y not in orb:
                    frontier.append(y)
        seen |= orb
        sizes.append(len(orb))
    return sizes


def stabilizer_sizes(perms):
    """|Stab(v)| per ogni vertice: permutazioni che fissano v."""
    return [sum(1 for p in perms if p[v] == v) for v in range(60)]


def c60_graph():
    xyz, bonds = c60_ideal()
    adj = {i: set() for i in range(60)}
    for a, b in bonds:
        adj[a].add(b); adj[b].add(a)
    return xyz, adj, len(bonds)


def count_five_cycles(adj):
    """5-cicli semplici: per ogni a minimo del ciclo, cammini a-b-c-d-e-a."""
    count = 0
    for a in sorted(adj):
        for b in adj[a]:
            if b <= a:
                continue
            for c in adj[b]:
                if c <= a or c == a:
                    continue
                for d in adj[c]:
                    if d <= a or d in (a, b, c):
                        continue
                    for e in adj[d]:
                        if e <= a or e in (a, b, c, d):
                            continue
                        if a in adj[e]:
                            count += 1
    return count  # ogni 5-ciclo contato 5 volte (scelta di a fisso, b/d simmetrici -> /10? no)


def main():
    xyz, adj, n_edges = c60_graph()

    group = icosahedral_group()
    perms = []
    failures = 0
    for R in group:
        p = match_perm(R, xyz)
        if p is None:
            failures += 1
        else:
            perms.append(tuple(p))
    perms = sorted(set(perms))
    perms_l = [list(p) for p in perms]

    five = count_five_cycles(adj)
    parity = [bin(v).count("1") % 2 for v in range(64)]
    q6_edges = sum(
        1 for v in range(64)
        for a in range(6) if v < (v ^ (1 << a))
    )

    report = {
        "c60": {"vertices": 60, "edges": n_edges,
                "degree_set": sorted({len(adj[i]) for i in range(60)}),
                "five_cycles_raw_count": five},
        "icosahedral_group": {
            "rotations_generated": len(group),
            "distinct_vertex_permutations": len(perms),
            "match_failures": failures,
            "orbit_sizes": orbit_sizes(perms_l),
            "stabilizer_size_min": min(stabilizer_sizes(perms_l)),
            "stabilizer_size_max": max(stabilizer_sizes(perms_l)),
        },
        "q6": {"vertices": 64, "hypercube_edges": q6_edges,
               "bipartition": [parity.count(0), parity.count(1)]},
        "obstruction": {
            "q6_bipartite": parity.count(0) == 32,
            "c60_has_five_cycles": five > 0,
            "adjacency_preserving_injection_possible": five == 0,
        },
    }
    out = OUT / "c60_q6_vertex_bijection.json"
    out.write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    print("scritto:", out)


if __name__ == "__main__":
    main()
