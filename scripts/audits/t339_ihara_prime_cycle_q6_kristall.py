#!/usr/bin/env python3
"""Exact finite Ihara prime-cycle audit for Q6 and the full 14-site Kristall graph.

Only the Python standard library is used.  We count closed non-backtracking
walks with the Hashimoto transition operator, then recover primitive cycle
classes by exact Mobius inversion on the repetition divisibility poset.
This is a finite coefficient audit, not a claim about the classical primes.
"""
import json
from collections import Counter, defaultdict


def mobius(n):
    if n < 1:
        raise ValueError("Mobius is defined here for positive integers")
    x, p, sign = n, 2, 1
    while p * p <= x:
        if x % p == 0:
            x //= p
            if x % p == 0:
                return 0
            sign = -sign
            while x % p == 0:
                x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        sign = -sign
    return sign


def q6_graph():
    edges = []
    for x in range(64):
        for bit in range(6):
            y = x ^ (1 << bit)
            if x < y:
                edges.append((x, y))
    return 64, edges


def kristall_full_graph():
    # Vertices 0..7 are cube sign vectors; 8..13 are +/- coordinate axes.
    axes = ((1, 0, 0), (-1, 0, 0), (0, 1, 0),
            (0, -1, 0), (0, 0, 1), (0, 0, -1))
    edges = set()

    # The 12 cube edges.
    for v in range(8):
        for bit in range(3):
            w = v ^ (1 << bit)
            if v < w:
                edges.add((v, w))

    # The 12 octahedron edges: distinct non-antipodal coordinate axes.
    for i in range(6):
        for j in range(i + 1, 6):
            dot = sum(axes[i][k] * axes[j][k] for k in range(3))
            if dot == 0:
                edges.add((8 + i, 8 + j))

    # The 24 mixed incidences u -- s e_i exactly when u_i = s.
    for v in range(8):
        signs = tuple(1 if (v >> k) & 1 else -1 for k in range(3))
        for axis in range(3):
            octa_vertex = 8 + 2 * axis + (0 if signs[axis] == 1 else 1)
            edges.add((v, octa_vertex))

    return 14, sorted(edges)


def hashimoto_traces(vertex_count, edges, max_length):
    """Return trace(B^n), where B is the directed non-backtracking matrix."""
    undirected = {tuple(sorted(edge)) for edge in edges}
    arcs = []
    for u, v in sorted(undirected):
        arcs.append((u, v))
        arcs.append((v, u))
    arc_index = {arc: i for i, arc in enumerate(arcs)}
    transitions = []
    neighbours = [[] for _ in range(vertex_count)]
    for u, v in undirected:
        neighbours[u].append(v)
        neighbours[v].append(u)
    for u, v in arcs:
        transitions.append([
            arc_index[(v, w)] for w in neighbours[v] if w != u
        ])

    traces = []
    for length in range(1, max_length + 1):
        trace = 0
        for start in range(len(arcs)):
            current = {start: 1}
            for _ in range(length):
                following = defaultdict(int)
                for state, multiplicity in current.items():
                    for nxt in transitions[state]:
                        following[nxt] += multiplicity
                current = following
                if not current:
                    break
            trace += current.get(start, 0)
        traces.append(trace)
    return len(arcs), traces


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def zeta_series_coefficients(traces):
    """Coefficients of exp(sum_n trace(B^n) u^n/n), through given order."""
    coeffs = [1]
    for n in range(1, len(traces) + 1):
        numerator = sum(traces[k - 1] * coeffs[n - k]
                        for k in range(1, n + 1))
        if numerator % n:
            raise AssertionError("Ihara zeta coefficient is not integral")
        coeffs.append(numerator // n)
    return coeffs[1:]


def audit_graph(name, vertex_count, edges, max_length=12):
    degrees = [0] * vertex_count
    for u, v in edges:
        degrees[u] += 1
        degrees[v] += 1
    directed_edges, traces = hashimoto_traces(
        vertex_count, edges, max_length
    )

    primitive = []
    for n in range(1, max_length + 1):
        numerator = sum(
            mobius(d) * traces[n // d - 1] for d in divisors(n)
        )
        if numerator % n:
            raise AssertionError("Mobius inversion did not yield an integer")
        primitive.append(numerator // n)

    # Reconstruct every closed non-backtracking count from primitive cycles.
    reconstructed = [
        sum(d * primitive[d - 1] for d in divisors(n))
        for n in range(1, max_length + 1)
    ]
    if reconstructed != traces:
        raise AssertionError("primitive-cycle inversion failed")

    # The zeta logarithm and its Euler-product coefficients are integral.
    zeta_coefficients = zeta_series_coefficients(traces)

    result = {
        "name": name,
        "vertices": vertex_count,
        "undirected_edges": len(edges),
        "directed_edges": directed_edges,
        "degree_histogram": dict(sorted(Counter(degrees).items())),
        "closed_nonbacktracking_traces_N_n": traces,
        "primitive_cycle_classes_P_n": primitive,
        "cumulative_primitive_cycle_classes": [
            sum(primitive[:n]) for n in range(1, max_length + 1)
        ],
        "ihara_zeta_power_series_coefficients": zeta_coefficients,
        "mobius_reconstruction_exact": reconstructed == traces,
        "all_zeta_coefficients_integral": True,
    }
    return result


def audit():
    q6_n, q6_edges = q6_graph()
    kristall_n, kristall_edges = kristall_full_graph()
    assert len(q6_edges) == 192
    assert len(kristall_edges) == 48

    q6 = audit_graph("Q6", q6_n, q6_edges)
    kristall = audit_graph("Kristall-full-14-site-graph",
                           kristall_n, kristall_edges)

    # Structural checks independent of the cycle enumeration.
    assert q6["degree_histogram"] == {6: 64}
    assert kristall["degree_histogram"] == {6: 8, 8: 6}
    assert all(q6["closed_nonbacktracking_traces_N_n"][i] == 0
               for i in range(0, 12, 2))  # odd lengths: bipartite Q6
    assert kristall["primitive_cycle_classes_P_n"][2] == 112

    return {
        "status": "EXACT_FINITE_CYCLE_CERTIFICATE",
        "method": "Hashimoto non-backtracking traces + exact Mobius inversion",
        "max_cycle_length": 12,
        "graphs": [q6, kristall],
        "comparison": {
            "q6_primitive_length_4": q6["primitive_cycle_classes_P_n"][3],
            "kristall_primitive_length_3": kristall["primitive_cycle_classes_P_n"][2],
            "same_prime_cycle_sequence": (
                q6["primitive_cycle_classes_P_n"]
                == kristall["primitive_cycle_classes_P_n"]
            ),
        },
        "scope": (
            "The Euler product over primitive graph cycles is formally "
            "analogous to the Euler product over rational primes. The Mobius "
            "inversion here removes cycle repetitions; it does not identify "
            "graph-primes with rational primes or prove the classical "
            "Riemann hypothesis."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
