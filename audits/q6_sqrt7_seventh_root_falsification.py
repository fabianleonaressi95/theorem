#!/usr/bin/env python3
"""Falsification audit: Q3-minus-K'un sqrt(7) spectral filter vs the
Nardelli-Miriam seventh-root TOE equation.

Verifies, with exact arithmetic where possible:

1. The 7-vertex adjacency matrix B = Q3 minus the K'un vertex has
   characteristic polynomial lambda*(lambda-1)^2*(lambda+1)^2*(lambda^2-7).
2. P7 = B^2 (B^2 - I) / 42 is an exact orthogonal projector of rank 2 onto
   the +/- sqrt(7) eigenspaces.
3. The mixed-state operator A_M = B (x) I + I (x) B on the 49-dim product
   space has the claimed spectrum and that P7 (x) P7 has rank 4.
4. DECISIVE TEST: filtering dynamics built from P7/B -- does any natural
   iteration possess an attractor, and can phi_GN ~ 1.618665 or the golden
   ratio phi emerge from spectral quantities of B?

This is a falsification exercise, not a derivation: a negative result is
the expected and informative outcome.
"""

import numpy as np
import sympy as sp
from itertools import product

PHI = (1 + np.sqrt(5)) / 2
PHI_GN = 1.618665          # value declared in the Nardelli-Miriam document
PHI_ROOT18 = (4096 + 1729) ** (1 / 18)  # expression printed in the document


def q3_adjacency():
    """Adjacency of the 3-cube: vertices are binary triples, edges are
    Hamming-distance-1 pairs."""
    V = list(product([0, 1], repeat=3))
    A = np.zeros((8, 8))
    for i, a in enumerate(V):
        for j, b in enumerate(V):
            if i != j and sum(x != y for x, y in zip(a, b)) == 1:
                A[i, j] = 1.0
    return A, V


def exact_charpoly(B):
    x = sp.symbols('x')
    return sp.factor(sp.Matrix(B.tolist()).charpoly(x).as_expr())


def main():
    A8, V = q3_adjacency()
    idx = {v: i for i, v in enumerate(V)}

    # --- Step 1: B = Q3 minus K'un -------------------------------------
    results = {}
    for kun in [(1, 1, 1), (0, 0, 0)]:
        k = idx[kun]
        keep = [i for i in range(8) if i != k]
        B = A8[np.ix_(keep, keep)]
        cp = exact_charpoly(B)
        results[kun] = (B, cp)
    B, cp = results[(1, 1, 1)]
    _, cp000 = results[(0, 0, 0)]
    print("=== Step 1: char poly of B (K'un removed) ===")
    print("K'un=(1,1,1):", cp)
    print("K'un=(0,0,0):", cp000)
    assert sp.simplify(cp - cp000) == 0, \
        "the two K'un conventions must give the same char poly"
    lam = sp.symbols('x')  # charpoly() uses symbol 'x'
    expected = lam * (lam - 1) ** 2 * (lam + 1) ** 2 * (lam ** 2 - 7)
    # sympy prints floats from the float matrix; rebuild B exactly (0/1 ints)
    Bi = np.rint(B).astype(int)
    cpe = exact_charpoly(Bi)
    print("exact integer charpoly:", cpe)
    ok_cp = sp.simplify(cpe - expected) == 0
    print("matches lambda(lam-1)^2(lam+1)^2(lam^2-7):", ok_cp)

    # --- Step 2: projector P7 -------------------------------------------
    I7 = np.eye(7)
    P7 = (B @ B @ (B @ B - I7)) / 42.0
    print("\n=== Step 2: P7 = B^2(B^2-I)/42 ===")
    print("idempotent (max |P^2-P|):", float(np.abs(P7 @ P7 - P7).max()))
    print("symmetric   (max |P-P^T|):", float(np.abs(P7 - P7.T).max()))
    print("rank        :", int(round(np.trace(P7))))
    print("eigenvalues :", np.sort(np.linalg.eigvalsh(P7)))
    # minimal-polynomial identity B(B^2-I)(B^2-7I)=0
    resid = B @ (B @ B - I7) @ (B @ B - 7 * I7)
    print("min-poly residual |B(B^2-I)(B^2-7I)|:", float(np.abs(resid).max()))

    # --- Step 3: mixed-state operator on 49 dims ------------------------
    AM = np.kron(B, I7) + np.kron(I7, B)
    ev = np.sort(np.linalg.eigvalsh(AM))
    # group by rounded value
    uniq = {}
    for e in ev:
        key = round(e, 8)
        uniq[key] = uniq.get(key, 0) + 1
    print("\n=== Step 3: spectrum of A_M = B(x)I + I(x)B (49 dims) ===")
    for k_ in sorted(uniq):
        print(f"  {k_:+.6f}  x{uniq[k_]}")
    P7P7 = np.kron(P7, P7)
    print("rank(P7 (x) P7):", int(round(np.trace(P7P7))))

    # --- Step 4: DECISIVE TEST — filtering dynamics & golden quantity ---
    print("\n=== Step 4: does P7 dynamics produce an attractor / golden? ===")

    # (a) P7 sector is invariant; on it B^2 = 7 I exactly -> neutral.
    #     Verify: restrict B to range(P7).
    w, U = np.linalg.eigh(P7)
    Q = U[:, -2:]  # orthonormal basis of range(P7)
    Bsec = Q.T @ B @ Q
    print("B restricted to range(P7):\n", np.round(Bsec, 10))
    print("B^2 restricted to range(P7) (=7I?):",
          np.round(Bsec @ Bsec, 10))

    # (b) power iteration on B (full space): largest |eig| = sqrt(7),
    #     but +/- sqrt(7) are degenerate -> no unique attractor.
    rng = np.random.default_rng(0)
    x = rng.normal(size=7)
    traj = []
    for _ in range(200):
        x = B @ x
        n = np.linalg.norm(x)
        if n == 0:
            break
        x /= n
        traj.append(x.copy())
    # distance between successive iterates
    diffs = [float(np.linalg.norm(traj[i + 1] - traj[i]))
             for i in range(len(traj) - 1)]
    print("power-iteration B: last-step change =",
          f"{diffs[-1]:.3e}" if diffs else "n/a",
          "(converged)" if diffs and diffs[-1] < 1e-10 else "(NOT converged)")

    # (c) candidate spectral quantities vs golden targets
    s7 = np.sqrt(7)
    candidates = {
        "sqrt(7)": s7,
        "2*sqrt(7) (Perron A_M)": 2 * s7,
        "sqrt(7)/phi": s7 / PHI,
        "sqrt(7)/phi^2": s7 / PHI ** 2,
        "sqrt(7+1)=2sqrt2": np.sqrt(8),
        "(sqrt7-1)/? ratios": (s7 - 1) / 1.0,
        "tr(B^2)/14 = 18/14": 18 / 14,
        "sqrt(tr B^2)=sqrt18": np.sqrt(18),
        "(sqrt7+1)/sqrt7": (s7 + 1) / s7,
        "edges ratio 9/??": 9 / (3 * np.sqrt(7)),
    }
    targets = {"phi": PHI, "phi_GN=1.618665": PHI_GN,
               "5825^(1/18)": PHI_ROOT18}
    print("\n--- spectral quantities vs golden targets ---")
    print(f"{'quantity':28s} {'value':>12s} | " +
          " ".join(f"{t:>16s}" for t in targets))
    for name, val in candidates.items():
        row = " ".join(f"{abs(val - tv):10.2e}" for tv in targets.values())
        print(f"{name:28s} {val:12.6f} | {row}")
    print(f"{'(4096+1729)^(1/18) recomputed':28s} {PHI_ROOT18:12.10f}")
    print(f"{'document claims':28s} {'1.618665':>12s}")

    # (d) seventh-power check: eigenvalue (sqrt7)^7 = 7^(7/2) automatically
    print("\n(sqrt7)^7 =", s7 ** 7, "= 7^(7/2) =", 7 ** 3.5,
          "-> the '7/2 exponent' is automatic for ANY sqrt(7),")
    print("   not a derived structure of the PDF equation.")

    # (e) nonlinear fixed-point scan: does x -> c*(P7 x)/||P7 x|| type
    #     rescaled maps yield phi? Test ratio sequences of B powers.
    #     B^k eigen-structure contains powers (sqrt7)^k and (sqrt7)^(k-1)*1 ...
    print("\nB^k dominant eigenvalue ratios |lam|^k progression:")
    for k in range(1, 8):
        evk = np.sort(np.abs(np.linalg.eigvals(np.linalg.matrix_power(
            Bi.astype(float), k))))[::-1]
        print(f"  k={k}: top |eig| = {evk[0]:.6f}, "
              f"ratio to phi = {evk[0]/PHI:.6f}, "
              f"to phi_GN = {evk[0]/PHI_GN:.6f}")


if __name__ == "__main__":
    main()
