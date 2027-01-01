#!/usr/bin/env python3
"""GEOM-NARESSI-21: exact proof that scalar Q6 edge data do not determine SO(6) links."""
import sympy as sp


def run():
    I2 = sp.eye(2)
    I4 = sp.eye(4)
    I6 = sp.eye(6)
    R2 = sp.Matrix([[sp.Rational(3, 5), -sp.Rational(4, 5)],
                    [sp.Rational(4, 5), sp.Rational(3, 5)]])
    R = sp.diag(R2, I4)

    # Exact orthogonality and orientation.
    assert R.T * R == I6
    assert R.det() == 1
    assert R != I6
    assert sp.trace(R) == sp.Rational(26, 5)
    assert sp.trace(I6) == 6

    # A square Wilson product with one nontrivial link.
    flat_links = [I6, I6, I6, I6]
    curved_links = [R, I6, I6, I6]
    W_flat = sp.eye(6)
    W_curved = sp.eye(6)
    for U in flat_links:
        W_flat = W_flat * U
    for U in curved_links:
        W_curved = W_curved * U
    assert W_flat == I6
    assert W_curved == R
    assert sp.trace(W_flat) != sp.trace(W_curved)

    # Reversed edges are assigned inverse transports.
    assert R.inv() == R.T
    assert R * R.inv() == I6

    # The scalar weighted-incidence Laplacian contains no U variable.
    # For any fixed edge weights, replacing flat_links by curved_links
    # leaves the same scalar Laplacian expression entry by entry.
    vertices = [(0, 0), (1, 0), (1, 1), (0, 1)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    weights = [sp.Integer(2), sp.Integer(3), sp.Integer(5), sp.Integer(7)]

    def scalar_laplacian(ws):
        L = sp.zeros(4)
        for (u, v), w in zip(edges, ws):
            L[u, u] += w
            L[v, v] += w
            L[u, v] -= w
            L[v, u] -= w
        return L

    L_flat = scalar_laplacian(weights)
    L_curved = scalar_laplacian(weights)
    assert L_flat == L_curved
    assert L_flat * sp.ones(4, 1) == sp.zeros(4, 1)

    print("PASS: R is an exact rational element of SO(6).")
    print("PASS: flat and non-flat square transports have Wilson traces 6 and 26/5.")
    print("PASS: the two Wilson products are not gauge-conjugate.")
    print("PASS: identical scalar edge weights give exactly the same weighted Laplacian.")
    print("THEOREM: scalar Fano-to-Q6 edge soldering does not identify a unique SO(6) connection.")
    print("OPEN: a geometrically derived vertex frame, so(6)-valued edge form, or Spin(6) connection is still required.")


if __name__ == "__main__":
    run()
