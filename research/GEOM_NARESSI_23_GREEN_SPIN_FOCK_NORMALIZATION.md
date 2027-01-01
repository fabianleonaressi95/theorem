# GEOM-NARESSI-23 — Green–Kubo / Spin–Fock normalization obstruction

## Question

Does the GEOM-NARESSI-22 geodesic Spin(6) connection, together with the covariantly transported BBGN Fock potential, determine the exact scalar Green–Kubo coefficient (57/320)?

## Result

**NO — not from covariance and transport data alone.** The current data identify the same three-dimensional coframe direction in the scalar Green response and in the binocular baseline, but they do not specify a constitutive map from the Fock endomorphism to the scalar edge generator. In particular, they do not fix its normalization.

This is an exact non-identifiability statement, not a disproof that a more detailed BBGN dynamics could produce the coefficient.

## 1. What GEOM-NARESSI-22 actually fixes

For each oriented Q6 edge (e:x\to y), the construction gives (U_e\in SO(6)), its Spin lift \(\widetilde U_e\), and the Fock lift \(\mathcal U_e=\Lambda^*(U_e)\). The vertexwise four-form and Fock endomorphism satisfy
\[
\Lambda^4(U_e)\Xi_x=\Xi_y,\qquad
\mathcal U_e K_x\mathcal U_e^{-1}=K_y.
\]
Equivalently, the covariant edge difference of the Fock field vanishes:
\[
\nabla_e K:=K_y-\mathcal U_eK_x\mathcal U_e^{-1}=0.
\]
This is an exact transport/naturality statement. It does not specify a scalar Markov generator, a coupling of (K_x) to vertex densities, or a time-evolution law on the Fock bundle.

## 2. The scalar Green response is a separate datum

The already certified scalar family is
\[
L_{\varepsilon}=L+\sum_{i=0}^2\varepsilon_i V_i,
\qquad V_i=D_i\otimes L_B,
\]
with positive conductances for \(\sum_i|\varepsilon_i|<1\). For every canonical J-pair, its first Green response is
\[
r(p):=\left.\nabla_{\varepsilon}
\langle\rho_+,L_{\varepsilon}^{\dagger}\rho_-\rangle
\right|_{0}
=\frac{57}{320}
\begin{pmatrix}(-1)^{p_0}\\(-1)^{p_1}\\(-1)^{p_2}\end{pmatrix}
=-\frac{57\sqrt3}{320}u(p).
\]
Thus its direction is exactly the Fano-coframe baseline direction. This identifies a common *direction*, not a dynamical origin or a normalization from Spin/Fock transport.

## 3. Exact normalization non-identifiability

Suppose one tries to introduce a constitutive map \(\mathcal C\) from the Fock data to the scalar perturbation channels, and requires only the covariance properties already established in GEOM-NARESSI-22. For every nonzero scalar \(\lambda\), the rescaled map
\[
\mathcal C_{\lambda}:=\lambda\mathcal C
\]
has exactly the same equivariance, exchange compatibility, and transport covariance. None of the GEOM-NARESSI-22 link, plaquette, cube, or Spin-lift identities changes.

But linear response is linear in the perturbing generator. Therefore the induced Green response rescales:
\[
r_{\lambda}(p)=\lambda r(p).
\]
For example, \(\lambda=1\) gives \(57/320\), while \(\lambda=2\) gives \(57/160\), with identical geometric transport data. Consequently those data alone cannot select \(57/320\).

The argument is an exact scaling witness. It does not assume that every such \(\mathcal C_\lambda\) is physically admissible; rather, it proves that the present covariance axioms do not distinguish them.

## 4. Minimal missing input

To close the bridge, specify and independently justify all of:

1. a concrete map \(\mathcal C:K_x\mapsto(V_0,V_1,V_2)\), including its normalization;
2. a time generator or action on the combined vertex/Fock state space, with domain and positivity/self-adjointness conditions appropriate to the intended dynamics;
3. the source and measured observable whose Kubo pairing is being computed;
4. a derivation that the resulting first variation reduces to the already certified scalar expression.

Only then can one test whether \(57/320\) is a genuine Spin/Fock matrix element or a response coefficient of the coupled dynamics.

## 5. Epistemic status

- **PROVED / EXACT_CERTIFICATE:** \(K\) is covariantly transported by the GEOM-NARESSI-22 connection.
- **EXACT_CERTIFICATE:** the scalar Green response is parallel/antiparallel to the same coframe baseline and has coefficient \(57/320\) for the stated weighted-Laplacian family.
- **PROVED (non-identifiability):** transport covariance alone does not determine the normalization of a Fock-to-scalar constitutive map.
- **OPEN:** a canonical BBGN-derived constitutive map and coupled time generator; derivation of \(57/320\) from Spin/Fock dynamics.
- **CONDITIONAL:** physical interpretation of the marked coframe as a measured binocular baseline.

## Reproducibility

Run:
```bash
python scripts/audit_naressi_23_green_spin_fock_normalization.py
```
The audit checks the exact rational scaling witness and its invariance under the same coframe/S3 direction data.
