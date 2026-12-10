# T240 — H4: PSU operator audit with original 188D arrays

**Status:** exact certificate for the finite three-mode constitutive model; numerical certificate for the committed 188D geometric intertwiner and its explicit basis transport; continuum non-equivariant PSU operator remains **OPEN**.  
**Issue:** #1234.  
**Audit:** `scripts/audits/audit_q6_h4_psu_operator_boundary.py`.  
**Certificate:** `audits/Q6_H4_PSU_OPERATOR_BOUNDARY.json`.

## 1. Correction: original data are in this repository

The earlier version incorrectly said that the original 64-to-188 arrays were not supplied by the repository. They are present and are now read directly by the audit:

- `data/RGS_PSU_all_matrices.npz`: canonical array package, including (X_{Oh}), (Q_{tangent}), (K_0), (P_G), (A_{geometry}), (R_{geo}), and (Pi_{AT});
- `data/rgs_188d/RGS_PSU_basis_resolution.npz`: archived (W,K_{geo},R_{prime});
- `data/rgs_188d/X_Oh_reconstructed.csv): coordinate copy;
- `artifacts/K0.npy), `artifacts/P_G.npy): standalone copies, checked for exact array equality with the canonical NPZ.

The replay also checks the array dimensions and compares the coordinate CSV against the canonical (64\times3) array. No proxy matrices or newly fitted geometry are used.

## 2. Geometric 64-to-188 intertwiner

On the committed arrays, the geometric map (A_{geometry}:\mathbb R^{64}\to\mathbb R^{188}) and the two involutions satisfy numerically
[
R_{geo}A_{geometry}=A_{geometry}\Pi_{AT}.
]
The tangent carrier is (Q_{tangent}\in\mathbb R^{192\times188}). The audit checks orthonormality, the map identity, and all archived dimensions. This is a numerical matrix certificate, not an exact-rational proof and not a chain map into relative throat cohomology.

## 3. Explicit basis transport and operator commutator

The repository contains the basis-resolution construction in `scripts/rgs_psu_resolve_basis.py`. Its archived orthogonal matrix (W) defines
[
K_{geo}=W^T K_0 W,\
P_{G,geo}=W^T P_G W.
]
The audit independently recomputes these products from the committed arrays and checks:

- (W^TW=I) to numerical tolerance;
- (K_{geo}) agrees with the archived transported matrix and has the same spectrum as (K_0);
- (P_{G,geo}=A_{geometry}A_{geometry}^T);
- ([R_{geo},K_{geo}]=0);
- (R_{geo}U_{new}=U_{new}\Pi_{AT}) for the transported polar map.

The Anti-Twin parity-changing block of (K_{geo}) is zero within the same numerical tolerance. Thus the original spectral data admit a symmetry-compatible transported finite operator and a 64-to-188 intertwiner.

**Important limitation:** (W) is a constructed orthogonal basis transport, not an independently recovered historical coordinate transformation. It resolves the stored-coordinate mismatch by construction; it does not prove that the untransported archived (K_0) was originally expressed in the (Q_{tangent}) basis. Accordingly, the raw ([R_{geo},K_0]) comparison remains **CONDITIONAL_ONLY**. The transported commutator is a certificate about (K_{geo}), not a claim about the untransported (K_0).

## 4. Exact finite three-mode constitutive model

The independent 3D harmonic-cochain model still defines
[
H=\ker B_1\cap\ker B_2^T,\qquad M=H^TH,
]
with its invariant edge-orbit form (Q) and
[
K_{eff}=M+\epsilon Q+\eta MP_-,
\qquad D=M^{-1}K_{eff}.
]
Exact rational/polynomial algebra certifies its D4 and Anti-Twin commutators as zero and its parity-changing block as zero. This remains a constitutive ansatz, not microscopic PSU dynamics; (epsilon,eta) are formal and uncalibrated.

## 5. What remains open

The committed arrays and (W) do **not** specify a continuum non-equivariant PSU operator. Still missing as a unified mathematical definition are a nondegenerate spacetime metric/tetrad, bundle, differential expression, domain, grading, boundary conditions, self-adjoint/Fredholm hypotheses, and the group action on that same domain. Nor does (A_{geometry}) provide a chain/cohomology map into (H^2(K,K_-\cup K_0)).

The existing negative results remain unchanged:
- T208: the cubical Whitney space is not star-closed, so the proposed combinatorial Hodge star is not certified;
- T206-W: the natural vertex-incidence map (V_6\to H^2(K,K_-\cup K_0)) has rank zero.

No physical coefficient or nonzero throat coupling is inferred.

## 6. Relation to Adiprasito Theorem 9.2

H4 is **not a hypothesis of Theorem 9.2**. It does not discharge the PL métro/regular-neighbourhood, link, homology-injection, Artinian-reduction, or Lefschetz-map obligations.

## 7. Status table

| Object | Status |
|---|---|
| M3 harmonic three-mode constitutive model | EXACT_CERTIFICATE |
| D4 and Anti-Twin commutators for the 3-mode model | EXACT_CERTIFICATE: zero |
| original-array 64-to-188 geometric intertwiner | NUMERIC |
| transported (K_{geo}) commutator and parity block | NUMERIC, within constructed (W)-transport |
| raw ([R_{geo},K_0]) in unidentified basis | CONDITIONAL |
| continuum non-equivariant PSU metric operator | OPEN |
| (V_6\to H^2(K,K_-\cup K_0)) coupling | OPEN |
| physical validation | NOT_CLAIMED |
| contribution to Adiprasito 9.2 hypotheses | NONE |
