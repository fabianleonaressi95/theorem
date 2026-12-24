#!/usr/bin/env python3
"""BGTD-inspired SO(2)-twisted sheaf operators on the heptagonal bipyramid.

Input angles are the 21 oriented dual-edge connection angles alpha_e.
This builder defines an associated R^2 coefficient system. It does not
compute BGTD alpha^LC from geometry; supply those angles separately.
"""
import numpy as np

Q = [1, 6, 11, 8, 11, 6, 1]
QA = QB = 3
I2 = np.eye(2)

# Edge order: e_i=[v_i,v_{i+1}], a_i=[A,v_i], b_i=[B,v_i].
# Face order: U_i=[A,v_i,v_{i+1}], L_i=[B,v_{i+1},v_i].
# For each edge, choose t_plus as the upper face for ring/A-spoke edges
# and lower face for B-spokes. Its transport is I; t_minus gets R(alpha_e).
def build(alpha):
    alpha = np.asarray(alpha, dtype=float)
    if alpha.shape != (21,):
        raise ValueError("alpha must contain 21 oriented dual-edge angles")
    rotations = []
    for a in alpha:
        c, s = np.cos(a), np.sin(a)
        rotations.append(np.array([[c, -s], [s, c]]))

    D0 = np.zeros((42, 18))
    D1 = np.zeros((28, 42))

    # D0: vertex -> edge, scalar restrictions tensored with I_2.
    for i in range(7):
        j = (i + 1) % 7
        # ring e_i, oriented v_i -> v_j
        D0[2*i:2*i+2, 2*(2+i):2*(2+i)+2] += -Q[j] * I2
        D0[2*i:2*i+2, 2*(2+j):2*(2+j)+2] += Q[i] * I2
        # a_i: A -> v_i; b_i: B -> v_i
        D0[14+2*i:16+2*i, 0:2] += -Q[i] * I2
        D0[14+2*i:16+2*i, 2*(2+i):2*(2+i)+2] += QA * I2
        D0[28+2*i:30+2*i, 2:4] += -Q[i] * I2
        D0[28+2*i:30+2*i, 2*(2+i):2*(2+i)+2] += QB * I2

    # Edge -> face transports. Each edge has one chosen plus-face gauge
    # (identity) and the opposite face gauge (rotation).
    # U_i: +e_i +a_i -a_{i+1}; L_i: -e_i -b_i +b_{i+1}.
    # For a given edge, upper/lower incidence is related by R_e.
    # Ring edge: U_i is plus, L_i is minus.
    # A spoke a_i: U_{i-1} is plus, L absent (boundary edge of upper cap);
    # B spoke b_i: L_{i-1} is plus, U absent. On a closed bipyramid every
    # spoke also has the other adjacent face; these are U_i and L_i.
    # Face rows use their own frame; edge-frame-to-face transport is I
    # on the chosen plus incidence and R_e on the other incidence.
    for i in range(7):
        j = (i + 1) % 7
        U, L = i, 7+i
        # ring e_i: U_i plus, L_i minus
        Re = rotations[i]
        D1[2*U:2*U+2, 2*i:2*i+2] += 3 * I2
        D1[2*L:2*L+2, 2*i:2*i+2] += -3 * Re
        # upper spoke a_i is incident to U_i and U_{i-1};
        # choose U_i as plus, U_{i-1} as minus.
        Ra = rotations[7+i]
        D1[2*U:2*U+2, 14+2*i:16+2*i] += Q[j] * I2
        D1[2*((i-1)%7):2*((i-1)%7)+2, 14+2*i:16+2*i] += -Q[(i-1)%7] * Ra
        # lower spoke b_i is incident to L_i and L_{i-1};
        # choose L_i as plus, L_{i-1} as minus.
        Rb = rotations[14+i]
        D1[2*L:2*L+2, 28+2*i:30+2*i] += -Q[j] * I2
        D1[2*(7+(i-1)%7):2*(7+(i-1)%7)+2, 28+2*i:30+2*i] += Q[(i-1)%7] * Rb

    return D0, D1

def audit(alpha):
    D0, D1 = build(alpha)
    Delta1 = D0 @ D0.T + D1.T @ D1
    assert D0.shape == (42, 18)
    assert D1.shape == (28, 42)
    assert np.allclose(Delta1, Delta1.T, atol=1e-10)
    eig = np.linalg.eigvalsh(Delta1)
    assert eig.min() >= -1e-8
    return {
        "D0_shape": D0.shape,
        "D1_shape": D1.shape,
        "covariant_curvature_obstruction_norm": float(np.linalg.norm(D1 @ D0)),
        "Delta1_min_eigenvalue": float(eig.min()),
        "Delta1_max_eigenvalue": float(eig.max()),
        "Delta1_kernel_dimension_numerical": int(np.sum(eig < 1e-8)),
    }

if __name__ == "__main__":
    # Flat gauge smoke test: all transports are identity.
    result = audit(np.zeros(21))
    assert result["covariant_curvature_obstruction_norm"] < 1e-10
    print(result)
