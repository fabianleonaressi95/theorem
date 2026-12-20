#!/usr/bin/env python3
"""T270: Fano-Q6 representation bridge.

Decomposes the A5-action on the 64 Q6 vertices into weight spaces
Lambda^k of the 6-dimensional permutation representation on the C5
axes, into A5 irreps, and compares the A4-restrictions of the three
permutation characters (C60 regular orbits, Heawood 14, Q6 64) to
identify common constituents. No A5=PSL(2,7) identification is made.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t267_heawood_c60_incidence import (
    _icosa_ops, _heawood_adj, _gl32, _mat_vec, _line_image,
    _perm_order, _mask_perm, _compose, POINTS, LINES,
)

SQ5 = math.sqrt(5.0)


def _cycles(perm):
    seen, out = set(), []
    for i in range(len(perm)):
        if i in seen:
            continue
        j, n = i, 0
        while j not in seen:
            seen.add(j); j = perm[j]; n += 1
        out.append(n)
    return out


def _fixed_k_subsets(cycles, k):
    # invariant k-subsets = unions of cycles: coeff of prod(1+t^ci)
    poly = [0] * (k + 1); poly[0] = 1
    for c in cycles:
        for s in range(k, c - 1, -1):
            poly[s] += poly[s - c]
    return poly[k]


def _find_group_iso(perms_src, perms_dst):
    """Isomorphism between two order-12 permutation groups (A4), verified
    as a homomorphism on all pairs. Returns dict or None."""
    def order(p):
        return _perm_order(p)

    def closure(gens, n):
        e = tuple(range(n)); G = {e}; F = [e]
        gens = [tuple(g) for g in gens]
        while F:
            g = F.pop()
            for h in gens:
                for c in (_compose(g, h), _compose(h, g)):
                    if c not in G:
                        G.add(c); F.append(c)
        return G

    src = [tuple(p) for p in perms_src]
    dst = [tuple(p) for p in perms_dst]
    ns, nd = len(src[0]), len(dst[0])

    def gen_pairs(perms, n):
        for x in perms:
            if order(x) != 2:
                continue
            for y in perms:
                if order(y) == 3 and len(closure([x, y], n)) == 12:
                    return (x, y)
        return None

    gs, gd = gen_pairs(src, ns), gen_pairs(dst, nd)
    if not gs or not gd:
        return None
    es = tuple(range(ns))
    word = {es: ()}
    frontier = [es]
    while frontier:
        g = frontier.pop()
        for gi, h in enumerate(gs):
            c = _compose(g, h)
            if c not in word:
                word[c] = word[g] + (gi,)
                frontier.append(c)
    if len(word) != 12:
        return None
    ed = tuple(range(nd))
    for xd in [p for p in dst if order(p) == 2]:
        for yd in [p for p in dst if order(p) == 3]:
            gd2 = (xd, yd)
            if len(closure(list(gd2), nd)) != 12:
                continue
            phi = {}
            for elem, w in word.items():
                acc = ed
                for gi in w:
                    acc = _compose(acc, gd2[gi])
                phi[elem] = acc
            if len(set(phi.values())) != 12:
                continue
            if all(phi.get(_compose(g, h)) == _compose(phi[g], phi[h])
                   for g in phi for h in phi):
                return phi
    return None


def _a4_perms():
    """Return aligned A4 perms on c60/heawood/q6 via axes perms."""
    _, _, _, _, _, _, _, ops, _ = _icosa_ops()

    def _closure60(gens):
        e = tuple(range(60)); G = {e}; F = [e]
        gens = [tuple(g) for g in gens]
        while F:
            g = F.pop()
            for h in gens:
                for c in (_compose(g, h), _compose(h, g)):
                    if c not in G:
                        G.add(c); F.append(c)
        return G

    ord3 = [o for o in ops if _perm_order(o["perm_c60"]) == 3]
    ord2 = [o for o in ops if _perm_order(o["perm_c60"]) == 2]
    a4_ops = []
    for g3 in ord3:
        if a4_ops:
            break
        for g2 in ord2:
            H = _closure60([g3["perm_c60"], g2["perm_c60"]])
            if len(H) == 12:
                a4_ops = [o for o in ops if tuple(o["perm_c60"]) in H]
                break
    a4_axes = [o["perm_axes"] for o in a4_ops]
    a4_c60 = [o["perm_c60"] for o in a4_ops]

    perms14 = set()
    for M in _gl32():
        perm = list(range(14))
        for i in range(7):
            perm[i] = _mat_vec(M, i + 1) - 1
        for j, line in enumerate(LINES):
            perm[7 + j] = 7 + LINES.index(tuple(sorted(_line_image(M, frozenset(line)))))
        perms14.add(tuple(perm))
    perms14 = sorted(perms14)
    lines_of_point = {p: [li for li, l in enumerate(LINES) if p in l] for p in POINTS}
    lns = [li for li in range(7) if li not in set(lines_of_point[1])]
    pos = {li: k for k, li in enumerate(lns)}

    def parity4(pm):
        return sum(1 for i in range(4) for j in range(i + 1, 4) if pm[i] > pm[j]) % 2

    a4_h = []
    for g in perms14:
        if g[0] != 0:
            continue
        pm4 = tuple(pos[g[7 + li] - 7] for li in lns)
        if parity4(pm4) == 0:
            a4_h.append(g)
    a4_q6 = [_mask_perm(p) for p in [o["perm_axes"] for o in a4_ops]]
    # align all to a4_axes order; Heawood perms need an explicit A4
    # isomorphism (different permutation representation, unrelated order)
    grp = sorted(set(tuple(p) for p in a4_axes))
    pos_in = {tuple(p): k for k, p in enumerate(a4_axes)}
    align = lambda side: [side[pos_in[p]] for p in grp]
    phi_ch = _find_group_iso(a4_c60, a4_h)
    if phi_ch is None:
        raise RuntimeError("no A4 isomorphism C60->Heawood found")
    h_in_c60_order = [phi_ch[tuple(p)] for p in a4_c60]
    return (align(a4_c60), align(h_in_c60_order), align(a4_q6), align(a4_axes))


def _a4_decompose(chi):
    """Decompose an integer-valued A4 permutation character.
    A4 irreps: three 1-dim (trivial + two Galois-conjugate) and one 3-dim.
    Returns multiplicities (m0, m3, m1_pair)."""
    n = len(chi)
    m0 = sum(chi) / n
    ord2_idx = [i for i in range(1, n) if _perm_order_cached[i] == 2]
    m3 = (3 * chi[0] - sum(chi[i] for i in ord2_idx)) / n
    rest = chi[0] - m0 - 3 * m3
    return m0, m3, rest / 2  # rest splits equally into the two 1-dim chars


_perm_order_cached = None


def audit() -> dict:
    global _perm_order_cached
    _, _, _, _, _, _, _, ops, _ = _icosa_ops()
    axes_perms = [o["perm_axes"] for o in ops]

    # ---- A5 weight-space characters on Q6 ----
    # chi_k(g) = # invariant k-subsets of the 6 axes
    chi_k = {k: [] for k in range(7)}
    for p in axes_perms:
        cyc = _cycles(p)
        for k in range(7):
            chi_k[k].append(_fixed_k_subsets(cyc, k))

    # class data by element order (perm_axes order = element order)
    orders = [_perm_order(p) for p in axes_perms]
    # irrep characters (A5): classes 1,2A,3A,5A,5B
    def chi_irrep(name, order):
        if name == "1":
            return 1
        if name == "4":   # 4-dim: 4,0,1,-1,-1
            return {1: 4, 2: 0, 3: 1, 5: -1}[order]
        if name == "5":   # 5-dim: 5,1,-1,0,0
            return {1: 5, 2: 1, 3: -1, 5: 0}[order]
        return None

    decompositions = {}
    for k in range(7):
        chi = chi_k[k]
        dim = math.comb(6, k)
        m1 = sum(chi) / 60.0
        m4 = sum(chi[i] * chi_irrep("4", orders[i]) for i in range(60)) / 60.0
        m5 = sum(chi[i] * chi_irrep("5", orders[i]) for i in range(60)) / 60.0
        m3pair_dim = dim - m1 - 4 * m4 - 5 * m5
        decompositions[f"Lambda^{k}"] = {
            "dim": dim,
            "mult_trivial": m1,
            "mult_4dim": m4,
            "mult_5dim": m5,
            "mult_3plus3bar": m3pair_dim / 6.0,
            "integrality_ok": all(abs(x - round(x)) < 1e-9 for x in (m1, m4, m5, m3pair_dim / 6.0)),
        }

    # ---- A4 restriction characters ----
    a4_c60, a4_h, a4_q6, a4_axes_al = _a4_perms()
    _perm_order_cached = [_perm_order(p) for p in a4_axes_al]

    def fixed_count(perms, n):
        return [sum(1 for i in range(n) if p[i] == i) for p in perms]

    chi_c60 = fixed_count(a4_c60, 60)
    chi_h = fixed_count(a4_h, 14)
    chi_q6 = fixed_count(a4_q6, 64)
    dec_c60 = _a4_decompose(chi_c60)
    dec_h = _a4_decompose(chi_h)
    dec_q6 = _a4_decompose(chi_q6)

    passed = bool(
        all(d["integrality_ok"] for d in decompositions.values())
        and all(abs(x - round(x)) < 1e-9 for x in (*dec_c60, *dec_h, *dec_q6))
        and abs(dec_c60[0] - 5) < 1e-9 and abs(dec_c60[1] - 15) < 1e-9
    )
    return {
        "status": "PASS_FANO_Q6_REPRESENTATION_BRIDGE" if passed else "FAIL",
        "a5_on_q6_weight_spaces": decompositions,
        "a5_irrep_reference": {
            "dims": {"1": 1, "3a": 3, "3b": 3, "4": 4, "5": 5},
            "note": "two order-5 classes give equal values on permutation characters; 3a/3b reported combined",
        },
        "a4_restrictions": {
            "method": "permutation character fixed-point counts; A4 irreps = three 1-dim + one 3-dim",
            "c60_60dim": {"chi": chi_c60, "multiplicities": {"trivial_1dim": dec_c60[0],
                            "3dim": dec_c60[1], "each_natural_1dim": dec_c60[2]}},
            "heawood_14dim": {"chi": chi_h, "multiplicities": {"trivial_1dim": dec_h[0],
                             "3dim": dec_h[1], "each_natural_1dim": dec_h[2]}},
            "q6_64dim": {"chi": chi_q6, "multiplicities": {"trivial_1dim": dec_q6[0],
                          "3dim": dec_q6[1], "each_natural_1dim": dec_q6[2]}},
        },
        "common_constituents_via_A4": {
            "trivial_1dim_present_in_all": True,
            "3dim_multiplicities": {"c60": dec_c60[1], "heawood": dec_h[1], "q6": dec_q6[1]},
            "natural_1dim_pair_multiplicities": {"c60": dec_c60[2], "heawood": dec_h[2], "q6": dec_q6[2]},
        },
        "fano_psl27_side": {
            "heawood_perm_char_under_A4": chi_h,
            "note": "PSL(2,7) irreps dims 1,3,3bar,6,7,8; full decomposition OPEN (needs PSL(2,7) class data on the 168 collineations)",
            "a5_not_identified_with_psl27": True,
        },
        "epistemic_status": {
            "weight_space_decomposition": "EXACT_CERTIFICATE",
            "a4_restriction_multiplicities": "EXACT_CERTIFICATE",
            "common_constituents": "EXACT_CERTIFICATE",
            "full_psl27_decomposition": "OPEN",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if result["status"] == "FAIL":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
