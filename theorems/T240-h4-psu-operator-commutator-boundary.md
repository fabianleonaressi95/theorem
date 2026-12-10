# T240 — H4: original 188D arrays, radial spin transport and operator boundary

**Status:** exact certificate for the finite three-mode constitutive model; numerical certificate for the committed 188D geometric intertwiner and its explicit basis transport; numerical radial spin transport for the repository's declared Kerr-like metric. A complete matter-derived, non-equivariant PSU field operator remains **OPEN**.  
**Issue:** #1234.  
**Audit:** `scripts/audits/audit_q6_h4_psu_operator_boundary.py`.  
**Certificate:** `audits/Q6_H4_PSU_OPERATOR_BOUNDARY.json`.

## 1. Correction: original data are in this repository

The earlier version incorrectly said that the original 64-to-188 arrays were not supplied by the repository. They are present and are now read directly by the audit:

- `data/RGS_PSU_all_matrices.npz`: canonical array package, including (X_{Oh}), (Q_{tangent}), (K_0), (P_G), (A_{geometry}), (R_{geo}), and (Pi_{AT});
- `data/rgs_188d/RGS_PSU_basis_resolution.npz`: archived (W,K_{geo},R_{prime});
- `data/rgs_188d/X_Oh_reconstructed.csv): coordinate copy;
- `artifacts/K0.npy), `artifacts/P_G.npy): standalone copies, checked for exact array equality with the canonical NPZ.

The replay checks dimensions and compares the coordinate CSV against the canonical (64\times3) array. No proxy matrices or newly fitted geometry are used.

## 2. Geometric 64-to-188 intertwiner

On the committed arrays, the geometric map (A_{geometry}:\mathbb R^{64}\to\mathbb R^{188}) and the two involutions satisfy numerically
[
R_{geo}A_{geometry}=A_{geometry}\Pi_{AT}.
]
The tangent carrier is (Q_{tangent}\in\mathbb R^{192\times188}). The audit checks orthonormality, the map identity, and all archived dimensions. This is a numerical matrix certificate, not an exact-rational proof and not a chain map into relative throat cohomology.

## 3. Explicit basis transport and operator commutator

The repository contains the basis-resolution construction in `scripts/rgs_psu_resolve_basis.py`. Its archived orthogonal matrix (W) defines
[
K_{geo}=W^T K_0 W,qquad P_{G,geo}=W^T P_G W.
]
The audit independently recomputes these products from the committed arrays and checks:

- (W^TW=I) to numerical tolerance;
- (K_{geo}) agrees with the archived transported matrix and has the same spectrum as (K_0);
- (P_{G,geo}=A_{geometry}A_{geometry}^T);
- ([R_{geo},K_{geo}]=0);
- (R_{geo}U_{new}=U_{new}\Pi_{AT}) for the transported polar map.

The Anti-Twin parity-changing block of (K_{geo}) is zero within the same numerical tolerance. Thus the original spectral data admit a symmetry-compatible transported finite operator and a 64-to-188 intertwiner.

**Important limitation:** (W) is a constructed orthogonal basis transport, not an independently recovered historical coordinate transformation. It resolves the stored-coordinate mismatch by construction; it does not prove that the untransported archived (K_0) was originally expressed in the (Q_{tangent}) basis. Accordingly, the raw ([R_{geo},K_0]) comparison remains **CONDITIONAL_ONLY**. The transported commutator is a certificate about (K_{geo}), not a claim about the untransported (K_0).

## 4. Kerr-like metric, coframe and radial spin transporter

The repository already specifies a two-ended Kerr-like metric and orthonormal coframe in `research/PSU_KERRLIKE_RADIAL_SPIN_CONNECTION_2026-12-07.md`, with the torsion-free Levi-Civita radial connection
[
\omega_{03,\ell}=
\frac{3J_{ADM}R^2\sqrt{1-\chi^2}}
{(\ell^2+r_0^2)\Sigma^{3/2}},\qquad
\omega_{12,\ell}=
\frac{a^2\chi\sqrt{R^2(1-\chi^2)}}{\Sigma^2}.
]
The audit imports the repository's own numerical integration routine and computes, for its declared benchmark ((r_0,a,J,\chi)=(1.7,0.6,0.23,0.5)), the full-line integrals (I_{03},I_{12}). Since ([gamma^{03},\gamma^{12}]=0), the spin transporter is
[
\mathcal W_{spin}=
\exp\left[-\frac12(I_{03}\gamma^{03}+I_{12}\gamma^{12})\right].
]
A Dirac representation for signature ((-+++)) is checked against the Clifford relations; the audit verifies the commuting generators, invertibility and determinant-one spin representation.

This is an actual radial spin-covariant derivative and its transporter for the specified metric. It is **not** an independently varied PSU connection, a torsionful matter solution, or a full 4D Dirac boundary-value operator. The radial path and benchmark parameters are explicit; the result is NUMERIC, not an exact physical calibration.

## 5. Conditional two-sheet interface block

The repository's `research/PSU_SPINORIAL_POLAR_TRANSFER_OPERATOR_2026-12-07.md` specifies the conditional bridge (mathcal U_{AP}=mathcal W_{spin}\Phi) and a Hermitian hopping block. Using the computed transporter, the audit forms
[
B=\begin{pmatrix}0&\mathcal W_{spin}^\dagger\\
\mathcal W_{spin}&0\end{pmatrix},qquad
Z=\begin{pmatrix}I&0\\0&-I\end{pmatrix}.
]
It verifies (B^\dagger=B) and ({B,Z}=0). It does **not** assert (B^2=I): a Lorentz spin transporter in (Spin(1,3)simeq SL(2,\mathbb C)) is not generally unitary in a positive-definite Hilbert norm. The computed (mathcal W_{spin}) is therefore not silently reinterpreted as a unitary hopping matrix.

The scalar physical coupling element remains OPEN because (lambda), the gauge link (Phi), endpoint spinor states, their matching and normalization are not fixed by the repository's conditional interface ansatz. Nor is there yet a map from the Q6 64-dimensional carrier into these spinor fibres. No (1+7+7+49) selection coefficient is inferred.

## 6. Exact finite three-mode constitutive model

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

## 7. What remains open

- A matter-derived independent two-sheet connection ((\omega_+,\omega_-)) and its torsion/spin-current equations;
- a complete 4D Dirac operator on a declared spinor bundle, including domain, boundary conditions, self-adjointness/Fredholm hypotheses and matching at (ell=0);
- the gauge link (Phi), interface coefficient (lambda), normalized endpoint states and an actual scalar transfer matrix element;
- a Q6-to-spinor-bundle intertwiner and a chain/cohomology map into (H^2(K,K_-\cup K_0)).

The existing negative results remain unchanged:
- T208: the cubical Whitney space is not star-closed, so the proposed combinatorial Hodge star is not certified;
- T206-W: the natural vertex-incidence map (V_6\to H^2(K,K_-\cup K_0)) has rank zero.

No physical coefficient or nonzero throat coupling is inferred.

## 8. Relation to Adiprasito Theorem 9.2

H4 is **not a hypothesis of Theorem 9.2**. It does not discharge the PL métro/regular-neighbourhood, link, homology-injection, Artinian-reduction, or Lefschetz-map obligations.

## 9. Status table

| Object | Status |
|---|---|
| M3 harmonic three-mode constitutive model | EXACT_CERTIFICATE |
| D4 and Anti-Twin commutators for the 3-mode model | EXACT_CERTIFICATE: zero |
| original-array 64-to-188 geometric intertwiner | NUMERIC |
| transported (K_{geo}) commutator and parity block | NUMERIC, within constructed (W)-transport |
| raw ([R_{geo},K_0]) in unidentified basis | CONDITIONAL |
| Kerr-like radial Levi-Civita spin transporter | NUMERIC |
| conditional Hermitian interface block | NUMERIC algebra; physical scalar element OPEN |
| full continuum non-equivariant PSU operator | OPEN |
| (V_6\to H^2(K,K_-\cup K_0)) coupling | OPEN |
| physical validation | NOT_CLAIMED |
| contribution to Adiprasito 9.2 hypotheses | NONE |

**Scope note:** This card keeps the original-array transport and radial spin computation separate from the continuum PSU operator.
