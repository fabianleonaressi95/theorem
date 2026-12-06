#!/usr/bin/env python3
"""Auditable 64-router Q6 fabric and paired multi-seed inference.

Standard library only. This is a deterministic store-and-forward graph model,
not a cycle-accurate hardware simulator. One packet/cycle/directed link;
all flows are injected at t=0; flow order is seeded and shared across
topologies within each replicate.
"""
import argparse
import csv
import json
import math
import random
from collections import Counter
from pathlib import Path

N = 64
D = 6
PATTERNS = ("uniform", "hotspot", "all-to-all-permutation", "gather-broadcast-proxy")
TOPOLOGIES = ("Q6-face-aware", "Torus-4x4x4", "FatTree-64")
FACE_INDEX = {}
FACES = []
EDGES = set()


def q6_vertices():
    return list(range(64))


def q6_edge_set():
    return {(v, v ^ (1 << bit)) if v < (v ^ (1 << bit))
            else (v ^ (1 << bit), v)
            for v in range(N) for bit in range(D)}


def q6_face_set():
    faces = []
    index = {}
    for i in range(D):
        for j in range(i + 1, D):
            for fixed in range(N):
                if fixed & (1 << i) or fixed & (1 << j):
                    continue
                verts = (fixed, fixed | (1 << i),
                         fixed | (1 << j), fixed | (1 << i) | (1 << j))
                fid = len(faces)
                faces.append({"id": fid, "dimensions": [i, j],
                              "fixed_bits": fixed, "vertices": list(verts)})
                index[(i, j, fixed)] = fid
    return faces, index


FACES, FACE_INDEX = q6_face_set()
EDGES = q6_edge_set()


def q6_face_aware_path(src, dst, next_free):
    """Route by pairs of differing coordinates; each pair traverses a square face.

    On each face, compare the two length-two boundary paths using current
    directed-link availability. This explicitly makes the 2-cell a routing
    decision unit; it does not pretend a face is an extra physical link.
    """
    x = src
    remaining = [b for b in range(D) if ((src ^ dst) >> b) & 1]
    links, face_ids = [], []
    while len(remaining) >= 2:
        i, j = remaining[0], remaining[1]
        fixed = x & ~(1 << i) & ~(1 << j)
        face_ids.append(FACE_INDEX[(i, j, fixed)])

        def candidate(order):
            y = x
            route_links = []
            finish = 0
            for bit in order:
                z = y ^ (1 << bit)
                link = (y, z)
                finish = max(finish, next_free.get(link, 0)) + 1
                route_links.append(link)
                y = z
            return finish, route_links

        a = candidate((i, j))
        b = candidate((j, i))
        chosen = a if (a[0], (i, j)) <= (b[0], (j, i)) else b
        links.extend(chosen[1])
        x ^= (1 << i) | (1 << j)
        remaining = remaining[2:]
    if remaining:
        bit = remaining[0]
        links.append((x, x ^ (1 << bit)))
        x ^= (1 << bit)
    assert x == dst
    return links, face_ids


def torus_path(src, dst):
    """Dimension-order shortest path on a 4x4x4 periodic grid."""
    a = [src // 16, (src // 4) % 4, src % 4]
    b = [dst // 16, (dst // 4) % 4, dst % 4]
    x = a[:]
    links = []
    for dim in range(3):
        forward = (b[dim] - x[dim]) % 4
        backward = (x[dim] - b[dim]) % 4
        step = 1 if forward <= backward else -1
        for _ in range(min(forward, backward)):
            old = x[:]
            x[dim] = (x[dim] + step) % 4
            u = old[0] * 16 + old[1] * 4 + old[2]
            v = x[0] * 16 + x[1] * 4 + x[2]
            links.append((u, v))
    return links, []


def fat_tree_path(src, dst, rng):
    """64-host, 4-pod folded-Clos reference: 4 leaves/pod, 4 agg/pod, 4 spines."""
    ps, es = divmod(src, 16)
    pd, ed = divmod(dst, 16)
    leaf_s, leaf_d = es // 4, ed // 4
    ls, ld = ("leaf", ps, leaf_s), ("leaf", pd, leaf_d)
    ag_s = ("agg", ps, rng.randrange(4))
    ag_d = ("agg", pd, rng.randrange(4))
    path = [("host", src), ls, ag_s]
    if ps != pd:
        path.extend([("spine", rng.randrange(4)), ag_d])
    else:
        path[-1] = ag_d
    path.extend([ld, ("host", dst)])
    return list(zip(path, path[1:])), []


def make_flows(pattern, seed):
    rng = random.Random(seed)
    flows = []
    if pattern == "uniform":
        for _ in range(N):
            s = rng.randrange(N)
            d = rng.randrange(N - 1)
            if d >= s:
                d += 1
            flows.append((s, d))
    elif pattern == "hotspot":
        for _ in range(N):
            s = rng.randrange(N)
            d = 0 if s != 0 else 1
            flows.append((s, d))
    elif pattern == "all-to-all-permutation":
        destinations = list(range(N))
        while True:
            rng.shuffle(destinations)
            if all(i != destinations[i] for i in range(N)):
                break
        flows = list(enumerate(destinations))
    elif pattern == "gather-broadcast-proxy":
        flows = [(i, 0) for i in range(1, 33)]
        flows += [(0, i) for i in range(1, 33)]
    else:
        raise ValueError(pattern)
    return flows


def simulate(topology, pattern, seed):
    flows = make_flows(pattern, seed)
    order = flows[:]
    random.Random(seed + 991).shuffle(order)
    route_rng = random.Random(seed + 100003 * (TOPOLOGIES.index(topology) + 1))
    next_free = {}
    raw = []
    for fid, (src, dst) in enumerate(order):
        if topology == "Q6-face-aware":
            links, face_ids = q6_face_aware_path(src, dst, next_free)
        elif topology == "Torus-4x4x4":
            links, face_ids = torus_path(src, dst)
        else:
            links, face_ids = fat_tree_path(src, dst, route_rng)
        t = 0
        for link in links:
            t = max(t, next_free.get(link, 0)) + 1
            next_free[link] = t
        raw.append({
            "topology": topology, "pattern": pattern, "seed": seed,
            "flow_id": fid, "src": src, "dst": dst,
            "latency_cycles": t, "hops": len(links),
            "q6_face_ids": json.dumps(face_ids, separators=(",", ":")),
        })
    return raw


def solve_linear(a, b):
    """Gaussian elimination with partial pivoting for small normal equations."""
    n = len(b)
    m = [list(map(float, a[i])) + [float(b[i])] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[pivot][col]) < 1e-12:
            raise ArithmeticError("singular design matrix")
        m[col], m[pivot] = m[pivot], m[col]
        scale = m[col][col]
        for j in range(col, n + 1):
            m[col][j] /= scale
        for row in range(n):
            if row == col:
                continue
            factor = m[row][col]
            for j in range(col, n + 1):
                m[row][j] -= factor * m[col][j]
    return [m[i][n] for i in range(n)]


def design_row(topology, pattern, model):
    ts, ps = list(TOPOLOGIES), list(PATTERNS)
    row = [1.0]
    if model in ("topology", "additive"):
        row += [float(topology == x) for x in ts[1:]]
    if model in ("workload", "additive"):
        row += [float(pattern == x) for x in ps[1:]]
    return row


def fit_aic_bic(run_rows, model):
    """Gaussian random-intercept ML for repeated conditions within each seed.

    The 12 topology/workload runs sharing one seed form a block. A common
    random intercept accounts for paired seed-level variation. The profile
    covariance is sigma^2 * (I + lambda * 11^T), with lambda=tau^2/sigma^2.
    """
    ys = [math.log(r["mean_latency_cycles"]) for r in run_rows]
    xs = [design_row(r["topology"], r["pattern"], model) for r in run_rows]
    p, n = len(xs[0]), len(xs)
    grouped = {}
    for idx, row in enumerate(run_rows):
        grouped.setdefault(row["seed"], []).append(idx)
    groups = list(grouped.values())
    m = len(groups[0])
    if not all(len(g) == m for g in groups):
        raise ValueError("unbalanced seed blocks in mixed-model AIC/BIC")
    g_count = len(groups)

    def evaluate(lam):
        c = lam / (1.0 + m * lam)
        xtx = [[0.0 for _ in range(p)] for _ in range(p)]
        xty = [0.0 for _ in range(p)]
        for group in groups:
            sum_x = [sum(xs[idx][j] for idx in group) for j in range(p)]
            sum_y = sum(ys[idx] for idx in group)
            for idx in group:
                vx = [xs[idx][j] - c * sum_x[j] for j in range(p)]
                vy = ys[idx] - c * sum_y
                for i in range(p):
                    xty[i] += xs[idx][i] * vy
                    for j in range(p):
                        xtx[i][j] += xs[idx][i] * vx[j]
        beta = solve_linear(xtx, xty)
        residual = [y - sum(a * b for a, b in zip(x, beta))
                    for x, y in zip(xs, ys)]
        q = 0.0
        for group in groups:
            sr = sum(residual[idx] for idx in group)
            q += sum(residual[idx] * (residual[idx] - c * sr) for idx in group)
        if q <= 0:
            return float("-inf"), None
        sigma2 = q / n
        logdet = n * math.log(sigma2) + g_count * math.log1p(m * lam)
        ll = -0.5 * (n * math.log(2 * math.pi) + logdet + q / sigma2)
        return ll, (beta, sigma2, lam, residual)

    candidates = [0.0] + [10.0 ** (k / 10.0) for k in range(-40, 81)]
    best_ll, best_fit = max((evaluate(lam)[0], (lam, evaluate(lam)[1]))
                            for lam in candidates)
    lam, fit = best_fit
    if fit is None:
        raise ArithmeticError("mixed-model likelihood could not be evaluated")
    beta, sigma2, lam, residual = fit
    sse = sum(x * x for x in residual)
    total = sum((y - sum(ys) / n) ** 2 for y in ys)
    k_params = p + 2  # fixed effects, residual variance, random-intercept variance
    return {"model": model, "n_runs": n, "n_seed_blocks": g_count,
            "parameters": k_params, "AIC": 2 * k_params - 2 * best_ll,
            "BIC": k_params * math.log(n) - 2 * best_ll,
            "R2_marginal_descriptive": 1 - sse / total,
            "seed_random_intercept_variance_ratio": lam}
    ys = [math.log(r["mean_latency_cycles"]) for r in run_rows]
    xs = [design_row(r["topology"], r["pattern"], model) for r in run_rows]
    p, n = len(xs[0]), len(xs)
    xtx = [[sum(x[i] * x[j] for x in xs) for j in range(p)] for i in range(p)]
    xty = [sum(x[i] * y for x, y in zip(xs, ys)) for i in range(p)]
    beta = solve_linear(xtx, xty)
    sse = sum((y - sum(a * b for a, b in zip(x, beta))) ** 2 for x, y in zip(xs, ys))
    k = p + 1  # regression coefficients plus residual variance
    ll = -n / 2 * (math.log(2 * math.pi) + 1 + math.log(sse / n))
    return {"model": model, "n_runs": n, "parameters": k,
            "AIC": 2 * k - 2 * ll, "BIC": k * math.log(n) - 2 * ll,
            "R2": 1 - sse / sum((y - sum(ys) / n) ** 2 for y in ys)}


def percentile(values, p):
    s = sorted(values)
    x = (len(s) - 1) * p
    lo, hi = int(x), min(int(x) + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (x - lo)


def paired_inference(run_rows, draws, seed):
    by = {(r["topology"], r["pattern"], r["seed"]): r["mean_latency_cycles"] for r in run_rows}
    rng = random.Random(seed)
    tests = []
    for pattern in PATTERNS:
        for competitor in ("Torus-4x4x4", "FatTree-64"):
            diffs = [by[("Q6-face-aware", pattern, s)] - by[(competitor, pattern, s)]
                     for s in sorted({r["seed"] for r in run_rows})]
            observed = sum(diffs) / len(diffs)
            boot = [sum(diffs[rng.randrange(len(diffs))] for _ in diffs) / len(diffs)
                    for _ in range(draws)]
            extreme = 0
            for _ in range(draws):
                signed = sum(d * (1 if rng.getrandbits(1) else -1) for d in diffs) / len(diffs)
                if abs(signed) >= abs(observed):
                    extreme += 1
            tests.append({
                "pattern": pattern, "contrast": "Q6-face-aware minus " + competitor,
                "n_paired_seeds": len(diffs), "mean_difference_cycles": observed,
                "bootstrap_95_low": percentile(boot, 0.025),
                "bootstrap_95_high": percentile(boot, 0.975),
                "sign_flip_p_raw": (extreme + 1) / (draws + 1),
            })
    ordered = sorted(range(len(tests)), key=lambda i: tests[i]["sign_flip_p_raw"])
    running = 0.0
    m = len(tests)
    adjusted = [0.0] * m
    for rank, idx in enumerate(ordered):
        running = max(running, min(1.0, (m - rank) * tests[idx]["sign_flip_p_raw"]))
        adjusted[idx] = running
    for i, row in enumerate(tests):
        row["holm_p"] = adjusted[i]
    return tests


def run(seeds, draws, output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    raw_rows, run_rows = [], []
    for seed in seeds:
        for pattern in PATTERNS:
            for topology in TOPOLOGIES:
                rows = simulate(topology, pattern, seed)
                raw_rows.extend(rows)
                lat = [r["latency_cycles"] for r in rows]
                run_rows.append({
                    "topology": topology, "pattern": pattern, "seed": seed,
                    "flows": len(rows), "mean_latency_cycles": sum(lat) / len(lat),
                    "max_latency_cycles": max(lat),
                    "mean_hops": sum(r["hops"] for r in rows) / len(rows),
                })
    raw_path = output / "q6_fabric_flow_latencies.csv"
    run_path = output / "q6_fabric_run_summaries.csv"
    with raw_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(raw_rows[0]))
        w.writeheader(); w.writerows(raw_rows)
    with run_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(run_rows[0]))
        w.writeheader(); w.writerows(run_rows)
    models = [fit_aic_bic(run_rows, m) for m in ("null", "topology", "workload", "additive")]
    tests = paired_inference(run_rows, draws, 20261206)
    summary = {
        "design": {"seeds": seeds, "n_seeds": len(seeds), "flows_per_run": N,
                   "patterns": list(PATTERNS), "topologies": list(TOPOLOGIES),
                   "independent_seed_replicates_per_cell": len(seeds),
                   "raw_flow_observations": len(raw_rows),
                   "run_level_observations": len(run_rows),
                   "bootstrap_and_sign_flip_draws": draws},
        "mapping": {
            "vertices": len(q6_vertices()), "undirected_edges": len(EDGES),
            "square_faces": len(FACES),
            "edge_face_incidence_counts": {"minimum": 5, "maximum": 5}
        },
        "aic_bic_log_run_mean_latency": models,
        "paired_tests": tests,
        "evidence_note": "Graph/queue abstraction, not cycle-accurate hardware. Flow-level rows are simulated outputs; seed replicates quantify this simulator's stochastic variability, not hardware-to-hardware variability."
    }
    # Exact incidence checks and expected regularity are hard gates.
    assert len(EDGES) == 192 and len(FACES) == 240
    assert all(len(face["vertices"]) == 4 for face in FACES)
    summary["mapping"]["each_edge_belongs_to_five_square_faces"] = True
    (output / "q6_fabric_inferential_summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8")
    return summary


def self_test():
    assert len(q6_vertices()) == 64
    assert len(EDGES) == 192
    assert len(FACES) == 240
    face_edges = Counter()
    for face in FACES:
        a, b, c, d = face["vertices"]
        for e in ((a, b), (a, c), (b, d), (c, d)):
            face_edges[tuple(sorted(e))] += 1
    assert set(face_edges) == EDGES
    assert set(face_edges.values()) == {5}
    for src in range(N):
        for dst in range(N):
            links, faces = q6_face_aware_path(src, dst, {})
            assert len(links) == (src ^ dst).bit_count()
            assert len(faces) == (src ^ dst).bit_count() // 2
            assert all(tuple(sorted(e)) in EDGES for e in links)
            torus, _ = torus_path(src, dst)
            assert len(torus) <= 6
    return "PASS: 64 vertices, 192 edges, 240 faces; every edge in 5 faces; all 4096 Q6 routes valid"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seeds", type=int, default=30)
    p.add_argument("--draws", type=int, default=20000)
    p.add_argument("--seed0", type=int, default=20261206)
    p.add_argument("--output", default="q6_fabric_inferential")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    print(self_test())
    if args.self_test:
        return
    seeds = [args.seed0 + 1009 * i for i in range(args.seeds)]
    summary = run(seeds, args.draws, args.output)
    print(json.dumps({"design": summary["design"], "aic_bic": summary["aic_bic_log_run_mean_latency"],
                      "paired_tests": summary["paired_tests"]}, indent=2))


if __name__ == "__main__":
    main()
