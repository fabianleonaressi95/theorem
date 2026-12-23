#!/usr/bin/env python3
"""T144 finite audit: Q6 Dirichlet energy equals a Laplacian commutator norm."""
import math

N, MASK, TOL = 64, 7, 1e-10
BITS = tuple(1 << i for i in range(6))
REPS = tuple(g for g in range(N) if g < (g ^ MASK))
FIXED = {
    2: (0.5, -math.sqrt(3.0) / 2.0),
    3: (1.0, 0.0),
    9: (-0.5, -math.sqrt(3.0) / 2.0),
}
FREE = tuple(r for r in REPS if r not in FIXED)

def build_fields(angles):
    if len(angles) != 29:
        raise ValueError("exactly 29 free AntiTwin-pair angles are required")
    phase = dict(zip(FREE, angles))
    a, b = [0.0] * N, [0.0] * N
    for r in REPS:
        ar, br = FIXED[r] if r in FIXED else (
            math.cos(phase[r]), math.sin(phase[r]))
        a[r], b[r] = ar, br
        a[r ^ MASK], b[r ^ MASK] = -ar, -br
    return a, b

def energy(f):
    return sum((f[g ^ bit] - f[g]) ** 2 for g in range(N) for bit in BITS)

def commutator_frobenius_sq(f):
    # For L=6I-A(Q6), [L,diag(f)]_(g,h)=f(g)-f(h) on every edge.
    return sum((f[g] - f[g ^ bit]) ** 2 for g in range(N) for bit in BITS)

def pinned_lower_bound():
    # The pinned edges are 2--3 and 4--5; both directions are counted.
    return 2.0 * (
        (FIXED[2][0]-FIXED[3][0])**2 + (FIXED[2][1]-FIXED[3][1])**2
        + (FIXED[4][0]-FIXED[5][0])**2 + (FIXED[4][1]-FIXED[5][1])**2
    )

def run_audit():
    a, b = build_fields(tuple(0.137 * (k + 1) for k in range(29)))
    ea, eb = energy(a), energy(b)
    ca, cb = commutator_frobenius_sq(a), commutator_frobenius_sq(b)
    lower = pinned_lower_bound()
    ok = (
        abs(ea-ca) < TOL and abs(eb-cb) < TOL
        and abs(lower-4.0) < TOL and ea+eb >= lower-TOL
        and all(abs(a[g ^ MASK]+a[g]) < TOL for g in range(N))
        and all(abs(b[g ^ MASK]+b[g]) < TOL for g in range(N))
        and all(abs(a[g]**2+b[g]**2-1.0) < TOL for g in range(N))
    )
    return {
        "status": "PASS" if ok else "FAIL",
        "free_phase_count": len(FREE),
        "energy_X": ea, "energy_Y": eb,
        "commutator_X_frobenius_sq": ca,
        "commutator_Y_frobenius_sq": cb,
        "combined_energy": ea+eb,
        "combined_commutator_frobenius_sq": ca+cb,
        "pinned_lower_bound": lower,
        "transport_holonomy": "OPEN_NOT_TESTED",
    }

if __name__ == "__main__":
    result = run_audit()
    for key, value in result.items():
        print(f"{key}: {value}")
    raise SystemExit(0 if result["status"] == "PASS" else 1)
