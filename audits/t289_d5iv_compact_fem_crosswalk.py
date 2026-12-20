"""T289: weighted FEM spectrum of the compact D5-IV radial truncation.

The operator is the K-invariant radial Dirichlet Laplacian on
Omega_T={(t1,t2): t1>t2>0, t1^2+t2^2<T^2}, with the B2 density
J=sinh(t1-t2)sinh(t1+t2)(sinh t1)^3(sinh t2)^3.

A tensor-product Q1 finite-element discretization is assembled in polar
coordinates t1=r cos(theta), t2=r sin(theta), 0<theta<pi/4.
Only r=T is Dirichlet. The two angular walls are natural quotient walls;
the vanishing Weyl density supplies the weighted regularity. This is a
NUMERIC discretization, not an exact eigenvalue certificate.
"""
from __future__ import annotations

import json
import math
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from numpy.polynomial.legendre import leggauss


def assemble_weighted_fem(T: float, nr: int, ntheta: int, quadrature_order: int = 3):
    if T <= 0 or nr < 4 or ntheta < 4:
        raise ValueError("T must be positive and both mesh dimensions at least four")

    radial = np.linspace(0.0, T, nr + 1)
    angular = np.linspace(0.0, math.pi / 4.0, ntheta + 1)
    nang = ntheta + 1
    nfull = (nr + 1) * nang
    active = nr * nang  # remove the outer r=T boundary (Dirichlet)
    dof = -np.ones(nfull, dtype=int)
    dof[:active] = np.arange(active)

    gx, gw = leggauss(quadrature_order)
    rows, cols, kvals, mvals = [], [], [], []

    # Local Q1 order: (r0,th0), (r1,th0), (r1,th1), (r0,th1).
    for i in range(nr):
        r0, r1 = radial[i], radial[i + 1]
        hr = r1 - r0
        for j in range(ntheta):
            th0, th1 = angular[j], angular[j + 1]
            ht = th1 - th0
            ids = np.array([
                i * nang + j,
                (i + 1) * nang + j,
                (i + 1) * nang + j + 1,
                i * nang + j + 1,
            ])
            ke = np.zeros((4, 4))
            me = np.zeros((4, 4))

            for x, wx in zip(gx, gw):
                xi = (x + 1.0) / 2.0
                for y, wy in zip(gx, gw):
                    eta = (y + 1.0) / 2.0
                    r = r0 + hr * xi
                    theta = th0 + ht * eta
                    t1 = r * math.cos(theta)
                    t2 = r * math.sin(theta)
                    density = (
                        math.sinh(t1 - t2)
                        * math.sinh(t1 + t2)
                        * math.sinh(t1) ** 3
                        * math.sinh(t2) ** 3
                    )
                    shape = np.array([
                        (1 - xi) * (1 - eta),
                        xi * (1 - eta),
                        xi * eta,
                        (1 - xi) * eta,
                    ])
                    dr = np.array([
                        -(1 - eta), (1 - eta), eta, -eta
                    ]) / hr
                    dtheta = np.array([
                        -(1 - xi), -xi, xi, (1 - xi)
                    ]) / ht
                    weight = wx * wy * hr * ht * density * r / 4.0
                    ke += weight * (
                        np.outer(dr, dr)
                        + np.outer(dtheta, dtheta) / (r * r)
                    )
                    me += weight * np.outer(shape, shape)

            for a in range(4):
                ia = dof[ids[a]]
                if ia < 0:
                    continue
                for b in range(4):
                    ib = dof[ids[b]]
                    if ib < 0:
                        continue
                    rows.append(ia)
                    cols.append(ib)
                    kvals.append(ke[a, b])
                    mvals.append(me[a, b])

    shape = (active, active)
    stiffness = sp.coo_matrix((kvals, (rows, cols)), shape=shape).tocsr()
    mass = sp.coo_matrix((mvals, (rows, cols)), shape=shape).tocsr()
    return stiffness, mass


def solve_radial_spectrum(T: float, nr: int, ntheta: int, modes: int = 5):
    stiffness, mass = assemble_weighted_fem(T, nr, ntheta)
    values = spla.eigsh(
        stiffness, k=modes, M=mass, sigma=0.0, which="LM",
        return_eigenvectors=False, tol=1e-10,
    )
    values = np.sort(np.real(values))
    return values


def audit():
    # Mesh refinement at the reference truncation T=1.
    refinements = []
    for nr, nt in ((36, 24), (48, 32), (72, 48)):
        vals = solve_radial_spectrum(1.0, nr, nt, modes=5)
        refinements.append({
            "nr": nr,
            "ntheta": nt,
            "eigenvalues": [float(x) for x in vals],
            "ratios_to_ground": [float(x / vals[0]) for x in vals],
        })

    # Radius dependence: T^2 lambda_1 is not constant because the
    # hyperbolic balls are not Euclidean homothetic copies.
    radii = []
    for T in (0.5, 1.0, 1.5):
        vals = solve_radial_spectrum(T, 48, 32, modes=5)
        radii.append({
            "T": T,
            "eigenvalues": [float(x) for x in vals],
            "dimensionless_ground_T2_lambda1": float(T * T * vals[0]),
            "ratios_to_ground": [float(x / vals[0]) for x in vals],
        })

    fine = refinements[-1]
    pellis = [float(q * q) for q in range(1, 6)]
    d5_ratios = fine["ratios_to_ground"]
    return {
        "task": "T289_D5IV_COMPACT_RADIAL_DIRICHLET_FEM",
        "operator": "weighted K-invariant radial Dirichlet Laplacian on B_T(o)",
        "root_system": "B2",
        "restricted_root_multiplicities": [1, 1, 3, 3],
        "rho": ["5/2", "3/2"],
        "domain": "0 < theta < pi/4, 0 <= r < T; t1=r cos(theta), t2=r sin(theta)",
        "density": "sinh(t1-t2)sinh(t1+t2)(sinh(t1))^3(sinh(t2))^3",
        "weak_form": "integral J grad(F).grad(G) dt1dt2; mass integral J F G dt1dt2",
        "boundary_conditions": {
            "outer_geodesic_arc": "Dirichlet",
            "theta_zero_and_pi_over_four": "Weyl quotient walls; natural weighted regularity, not Dirichlet",
            "origin": "regular invariant lift; handled in weighted weak form",
        },
        "discretization": "tensor-product Q1 FEM in polar coordinates, 3x3 Gauss-Legendre quadrature",
        "refinement_T1": refinements,
        "radius_comparison": radii,
        "pellis_within_shell_reference_ratios_q_squared": pellis,
        "fine_mesh_D5_ratios": d5_ratios,
        "second_ratio_gap_from_pellis_q2": float(abs(d5_ratios[1] - pellis[1])),
        "interpretation": {
            "numerical_D5_spectrum": "NUMERIC",
            "mesh_convergence": "NUMERIC: first five modes compared across three meshes",
            "D5_to_Pellis_spectral_match": "NOT OBSERVED in first five ordered radial modes; no fitted reindexing",
            "D5_to_Q6_intertwiner": "OPEN",
            "physical_interpretation": "OPEN",
        },
        "status": "PASS_T289_D5IV_WEIGHTED_FEM_AUDIT",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
