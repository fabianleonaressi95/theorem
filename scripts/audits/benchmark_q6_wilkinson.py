#!/usr/bin/env python3
"""Progressive timing/fill benchmark on principal blocks of the real Q6 pencil.

These blocks are used only to measure the exact sparse kernel. Their inertias
are NOT the inertia of the full endpoint matrix and are never certified as such.
"""
import json
import resource
import time
from pathlib import Path
import sympy as sp
import q6_freudenthal_ab_exact_inertia as endpoint
import q6_freudenthal_ab_exact_audit as geometry
from q6_wilkinson_exact import exact_wilkinson_inertia, ZeroLeadingMinor


def main():
    eps, mu = endpoint.EPS[0], endpoint.MU[0]
    print(f"ASSEMBLE Q6 endpoint epsilon={eps} mu={mu}", flush=True)
    matrix, dimension = endpoint.build_pencil(geometry.A, eps, mu)
    assert dimension == matrix.rows
    report = {
        "status": "BENCHMARK_ONLY",
        "matrix": "Q6 A endpoint pencil K-mu*G",
        "full_dimension": dimension,
        "full_nnz": len(matrix.todok()),
        "blocks": [],
        "warning": "Principal blocks are performance probes only, not full-matrix inertia certificates."
    }
    for n in (128, 256, 384):
        block = matrix.extract(range(n), range(n))
        start = time.perf_counter()
        try:
            result = exact_wilkinson_inertia(block, progress_interval=64)
            elapsed = time.perf_counter() - start
            item = {
                "dimension": n,
                "status": "COMPUTED",
                "seconds": elapsed,
                "max_nnz": result["max_nnz"],
                "initial_nnz": result["initial_nnz"],
                "row_operations": result["row_operations"],
                "negative": result["negative"],
                "positive": result["positive"],
                "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            }
        except ZeroLeadingMinor as exc:
            elapsed = time.perf_counter() - start
            item = {"dimension": n, "status": "ZERO_LEADING_MINOR",
                    "seconds": elapsed, "reason": str(exc)}
        report["blocks"].append(item)
        print("BENCHMARK " + json.dumps(item, sort_keys=True), flush=True)
    Path("q6_wilkinson_benchmark.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
