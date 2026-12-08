#!/usr/bin/env python3
"""Exact polynomial certificate: F(U) W* = 0 identically.

For each face f and each cap vertex v (|v|>=5), expand
(F e_v)_f = sum_e d1[f,e] d0[e,v] into Laurent monomials in
the 192 link-phase variables and verify every exponent's
coefficient vanishes EXACTLY (integer arithmetic on exponent
vectors, not sampled phases).

Mechanism observed: each (f,v) pair receives exactly two
contributions from the two boundary edges of f at v; their
transport exponent vectors coincide and the incidence signs
are opposite -> identical cancellation for ALL U.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import Setup
from scripts.audit_q6_hodge_dirac import build_index as bi
from scripts.audit_q6_dirac_index import face_cycle


def normexp(m):
    return tuple(sorted((k, v) for k, v in m.items() if v != 0))


def main():
    S = Setup()
    bi(S)
    vidx2int = {v: i for i, v in S.int2vidx.items()}
    cap = {i for i in range(64)
           if bin(vidx2int[i]).count("1") >= 5}

    total = bad = 0
    per_vertex = defaultdict(int)
    for fi in range(S.nf):
        face = S.c.faces[fi]
        ints = [S.vmap[S.vidx[v]] for v in face]
        _, cyc = face_cycle(ints)
        # exponent of d1[f, e_j]: pref sums of oriented link
        # phases -> exponent vector over edge indices
        exps = []
        for j, (ax, tl, td) in enumerate(cyc):
            m = defaultdict(int)
            upto = j if td == 1 else j + 1
            for k in range(upto):
                axk, tlk, tdk = cyc[k]
                m[S.eidx[(axk, tlk)]] += tdk
            exps.append(m)
        terms = defaultdict(lambda: defaultdict(int))
        for j, (ax, tl, td) in enumerate(cyc):
            ei = S.eidx[(ax, tl)]
            sgn = int(S.d1[fi, ei])
            hd = tl ^ (1 << ax)
            for vv, dc, dm0 in ((hd, 1, {ei: 1}), (tl, -1, {})):
                ci = S.int2vidx[vv]
                if ci not in cap:
                    continue
                m = defaultdict(int)
                m.update(exps[j])
                for kk, vv2 in dm0.items():
                    m[kk] += vv2
                terms[ci][normexp(m)] += sgn * dc
        for ci, tt in terms.items():
            total += 1
            per_vertex[ci] += 1
            if any(v != 0 for v in tt.values()):
                bad += 1

    out = {
        "cap_pairs_checked": total,
        "non_cancelling": bad,
        "certificate": "PROVED" if bad == 0 else "FAILED",
        "per_vertex_pairs": dict(per_vertex),
    }
    Path("audits/Q6_CAP_CANCELLATION.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
