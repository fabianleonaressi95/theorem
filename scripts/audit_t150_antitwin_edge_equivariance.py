#!/usr/bin/env python3
"""Compare archived SO(3)/SU(2) edge links under Q6 involutions.

Tests the trivial fibre identification K_g=I for p(g)=g xor 7 and
c(g)=g xor 63. This is a deliberately narrower test than existence of
arbitrary vertex-dependent fibre maps K_g.
"""
import argparse
import json
from pathlib import Path
import numpy as np

N = 64
MAPS = {"p_xor_7": 7, "complement_xor_63": 63}


def fro(a):
    return float(np.linalg.norm(a, ord="fro"))


def edge_lookup(edges):
    out = {}
    for k, (g, h, _d) in enumerate(edges):
        key = (int(g), int(h))
        if key in out or (key[1], key[0]) in out:
            raise ValueError(f"duplicate edge {key}")
        out[key] = k
    return out


def audit_map(edges, r_links, u_links, mask):
    lookup = edge_lookup(edges)
    r_res, u_direct, u_projective, signs = [], [], [], []
    reversed_count = 0
    for k, (g0, h0, _d) in enumerate(edges):
        g, h = int(g0), int(h0)
        tg, th = g ^ mask, h ^ mask
        if (tg, th) in lookup:
            j, reverse = lookup[(tg, th)], False
        elif (th, tg) in lookup:
            j, reverse = lookup[(th, tg)], True
        else:
            raise ValueError(f"image edge missing for mask={mask}: {(g,h)}")
        reversed_count += int(reverse)
        r_image = r_links[j].T if reverse else r_links[j]
        u_image = u_links[j].conj().T if reverse else u_links[j]
        rd = fro(r_image - r_links[k])
        ud = fro(u_image - u_links[k])
        um = fro(u_image + u_links[k])
        r_res.append(rd)
        u_direct.append(ud)
        u_projective.append(min(ud, um))
        signs.append(1 if ud <= um else -1)
    return {
        "edge_count": len(r_res),
        "orientation_reversed_count": reversed_count,
        "SO3_identity_fibre_max_frobenius_residual": max(r_res),
        "SU2_identity_fibre_direct_max_frobenius_residual": max(u_direct),
        "SU2_identity_fibre_projective_max_frobenius_residual": max(u_projective),
        "SU2_direct_plus_sign_count": int(np.count_nonzero(np.asarray(signs) == 1)),
        "SU2_direct_minus_sign_count": int(np.count_nonzero(np.asarray(signs) == -1)),
        "SO3_identity_fibre_equivariant_1e-10": max(r_res) < 1e-10,
        "SU2_identity_fibre_direct_equivariant_1e-10": max(u_direct) < 1e-10,
        "SU2_identity_fibre_projective_equivariant_1e-10": max(u_projective) < 1e-10,
    }


def audit(path):
    with np.load(path) as z:
        edges = np.asarray(z["edges"], dtype=int)
        r = np.asarray(z["R_SO3"], dtype=float)
        u = np.asarray(z["U_SU2"], dtype=complex)
    if edges.shape != (192, 3) or r.shape != (192, 3, 3) or u.shape != (192, 2, 2):
        raise ValueError("unexpected archived Q6 link shapes")
    results = {name: audit_map(edges, r, u, mask) for name, mask in MAPS.items()}
    return {
        "status": "ORIGINAL_ARCHIVE_EDGE_EQUIVARIANCE_COMPARISON",
        "source": str(path),
        "scope": "identity fibre maps K_g=I only; arbitrary vertex-dependent K_g are not solved",
        "maps": results,
        "checks": {
            "192_edges_each_map": all(v["edge_count"] == 192 for v in results.values()),
            "p_SO3_identity_fibre": results["p_xor_7"]["SO3_identity_fibre_equivariant_1e-10"],
            "p_SU2_projective_identity_fibre": results["p_xor_7"]["SU2_identity_fibre_projective_equivariant_1e-10"],
            "complement_SO3_identity_fibre": results["complement_xor_63"]["SO3_identity_fibre_equivariant_1e-10"],
            "complement_SU2_projective_identity_fibre": results["complement_xor_63"]["SU2_identity_fibre_projective_equivariant_1e-10"],
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fibre", required=True)
    ap.add_argument("--out", default="T150_antitwin_edge_equivariance.json")
    args = ap.parse_args()
    report = audit(args.fibre)
    report["checks_pass"] = bool(report["checks"]["192_edges_each_map"]
        and report["checks"]["p_SO3_identity_fibre"]
        and report["checks"]["p_SU2_projective_identity_fibre"])
    Path(args.out).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["checks_pass"] else 1)


if __name__ == "__main__":
    main()
