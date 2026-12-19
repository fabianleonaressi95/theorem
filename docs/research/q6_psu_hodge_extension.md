# Q6 full cubical Hodge extension: 2- and 3-cochains

## Convention and cell counts

Use the repository convention D_k:C^k(Q6)->C^(k+1)(Q6), with rows indexed by (k+1)-cells and columns by k-cells. For the standard cubical six-cube, N_k = binom(6,k) 2^(6-k), hence

    (N_0,...,N_6) = (64, 192, 240, 160, 60, 12, 1).

Thus D_2 is 160 x 240 and D_3 is 60 x 160. In particular, D_3 is not 240 x 160.

## Exact incidence and cohomology

With canonical increasing-coordinate orientations, the script constructs integer coboundaries and verifies D_(k+1) D_k = 0. The exact ranks are

    (rank D_1,...,rank D_6) = (63, 129, 111, 49, 11, 1).

The full cube is contractible, so its Betti numbers are (1,0,0,0,0,0,0).

For C^2, the exact dimension is rank D_1 = 129, the coexact dimension is rank D_2 = 111, and the harmonic dimension is zero. Consequently dim ker D_2 = 129.

For C^3, the exact dimension is rank D_2 = 111, the coexact dimension is rank D_3 = 49, and the harmonic dimension is zero. Consequently dim ker D_3 = 111.

The number 49 is rank D_3 (the coexact 3-cochain dimension), not dim ker D_2.

## Unit-weight combinatorial Hodge spectra

With unit cell weights and orthonormal cubical cells,

    Delta_k = D_(k-1) D_(k-1)^T + D_k^T D_k.

The product structure gives the exact spectrum: eigenvalue 2(k+j) has multiplicity binom(6,k) binom(6-k,j), for j=0,...,6-k.

Therefore

    spec(Delta_2) = {4^(15), 6^(60), 8^(90), 10^(60), 12^(15)},
    spec(Delta_3) = {6^(20), 8^(60), 10^(60), 12^(20)}.

These are unit-weight combinatorial spectra, not yet metric- or Lorentzian-weighted PSU operators.

## Relevance to PSU / Anti-Twin

2-cochains are candidate carriers for face-supported curvature and oriented surface fluxes. 3-cochains are candidate carriers for cube-supported volume fluxes and volume densities. The exact/coexact splitting provides a clean kinematic decomposition before a physical constitutive law is introduced.

For the PSU ansatz g^± = g^c ± g^r, these spaces are candidate carrier spaces for common and relative geometric data. No identification C^2 or C^3 with g^c or g^r is asserted: explicit maps to PSU tetrad/connection variables are still required.

A cubical antipodal involution can be defined, but its eigenspaces cannot be identified with PSU and Anti-Twin until the physical gluing map at l=0 is specified and shown to intertwine the cochain operators.

Open items: (1) PSU/Anti-Twin maps on C^2 and C^3; (2) matching/jump conditions at l=0; (3) metric-dependent or Lorentzian Hodge stars; (4) gauge-covariant extension of the audited C^0 plus C^1 structure; (5) convergence to a continuum PSU geometry.

## Reproducibility

Run `python scripts/audit_q6_full_cubical_hodge.py`. The script writes `audits/Q6_FULL_CUBICAL_HODGE_AUDIT.json`. Incidence, ranks and Betti numbers are exact; the spectral formula is derived from the tensor-product structure, not fitted numerically.

## Epistemic status

- EXACT: cell counts, incidence construction, D squared equals zero, ranks, Betti numbers and unit-weight combinatorial Hodge spectra.
- OPEN: physical PSU interpretation, Lorentzian Hodge star, throat matching and gauge-covariant higher-degree connection.