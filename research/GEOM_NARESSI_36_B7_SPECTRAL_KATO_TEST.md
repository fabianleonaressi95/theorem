# GEOM-NARESSI-36 — B7 spectral projector and Kato transport test

**Purpose.** Test whether the already-defined B7–BGTD–Cartan operator family has a nonconstant isolated spectral projector and a well-defined Kato transport. No target Majorana gate is inserted.

## 1. Operator

Reuse the existing B7 construction: BGTD edge connection alpha^LC; discrete coframe torsion T^alpha=d^alpha theta; conformal-rotational Cartan coupling K(T_t)=[[T_x,-T_y],[T_y,T_x]]; D1^(alpha,kappa)=(I+kappa diag_t K(T_t^alpha))D1^alpha; and the self-adjoint Dirac-Hodge-Cartan matrix on C0+C1+C2, dimension 88.

Sample the closed loop
alpha(theta)=alpha^LC + 0.25 cos(theta) tau_eq + 0.25 sin(theta) tau_apex,
0 <= theta <= 2 pi,
where tau_eq and tau_apex are the two deformation directions already used in the B7 Cartan dossiers. Set kappa=1.

## 2. Measurements

At 385 equally spaced samples (384 subdivisions): diagonalize the actual symmetric 88x88 operator; isolate the four eigenvectors in the zero cluster; record the smallest nonzero absolute eigenvalue; compute adjacent-subspace overlap singular values; parallel-transport an orthonormal frame using the polar factor of the overlap (discrete Kato transport); compute the resulting 4x4 loop holonomy and check orthogonality and endpoint projector closure.

This tests a rank-four index sector. It does **not** identify that sector with the rank-two logical Majorana doublet.

## 3. Epistemic boundary

- **PROVED (general):** a smooth finite-dimensional self-adjoint family with an isolated constant-rank spectral cluster defines Kato transport.
- **NUMERIC:** the sampled B7 family, gap, projector variation and 4x4 holonomy are recorded in audits/GEOM_NARESSI_36_B7_KATO_AUDIT.json.
- **OPEN:** convergence of discretized holonomy, exact algebraic form of the spectral projector, an independent rank-two reduction/intertwiner, and derivation from a physical Hamiltonian with protected Majorana zero modes.

A nonidentity 4x4 holonomy is a property of this finite B7 operator family only. It is not by itself a Majorana braid or qubit gate. An identity result would be a no-go only for this particular loop.

## 4. Reproducibility

Run the audit script and its pytest regression test from the repository root.
