# GEOM-BB-17 — Binocular Fano–Hodge–BBGN connection bridge

**Dossier 23 — raccordo fra PR #2018 e PR #2019**  
**Branch:** `research/q6-binocular-fano-bbgn-connection-v01`  
**Parent:** PR #2019 (relative-Hodge/Fano/BBGN fibre); mathematical inputs from PR #2018 (spherical connection and Fano incidence channels).  
**Scope:** a convention-fixed associated-bundle connection on the binocular relative-frame fibration. No merge, no new Majorana frame, and no claim of a full Lorentz or protected CSS symmetry.

## 1. Why this bridge is needed

The preceding dossiers establish three distinct ingredients:

1. The spherical Q6 connection gives an explicit local (SO(3)) connection, curvature, holonomy, and a cubical (Q_6) sampling. The selected two Q6 axes are a chart choice, not a canonical global map (Q_6\to S^2) (PR #2018).
2. The Fano incidence module (W=V_6\oplus V_8) has
   [
   \dim\operatorname{Hom}_{GL(3,2)}(W,\Lambda^2W)=6,
   \]
   whereas the isolated augmentation module has no such channel into its own bivectors. This is an existence/multiplicity statement, not yet a selected connection (PR #2018).
3. The binocular relative-Hodge fibre carries a local (S_4\subset SO(3)) cocycle on each Fano factor; its product action transports (J_Q), preserves the signed BBGN torsion under proper local rotations, and has a 24-fibre Pauli-compatible subfamily (PR #2019).

The missing step is to put the relative frame and the two local connections in one consistent gauge-covariant formula, then state exactly what curvature compatibility means.

## 2. Convention ledger: fix the direction of Q once

Let (V_L,V_R\cong\mathbb R^3) be the two ordered Majorana vector channels, with the existing generators
[
(\gamma_1,\gamma_2,\gamma_3),\qquad
(\gamma_4,\gamma_5,\gamma_6).
]
No new Clifford generators are introduced.

For orthonormal eye frames (R_L,R_R\in SO(3)), represented as maps from local coordinates to a common spatial frame, define
[
Q_{\rm bin}=R_L^T R_R.
]
It is invariant under a common spatial-frame change (R_L\mapsto S R_L, R_R\mapsto S R_R). The baseline in the left frame is
[
b_L=R_L^T(r_R-r_L).
]
The complete relative rigid pose is ((Q_{\rm bin},b_L)\in SE(3)); (Q) alone is not enough for metric triangulation.

For the local Fano frame action, use the convention already employed in Supplement E:
[
Q\mapsto Q'=A_L Q A_R^T,
\qquad A_L,A_R\in SO(3).
]
This is the coordinate-change law for the relative-frame matrix in the two local channels. It must not be confused with the common spatial-frame invariant formula above; they describe different frame operations.

**Hodge convention used throughout this bridge:**
[
\boxed{
J_Q=\begin{pmatrix}0&-Q\\Q^T&0\end{pmatrix}.
}
]
Then (J_Q^T=-J_Q), (J_Q^2=-I_6), and
[
\operatorname{diag}(A_L,A_R)J_Q
\operatorname{diag}(A_L,A_R)^T=J_{A_LQA_R^T}.
]
This is the convention in PR #2019 Supplement E. The alternative block formula with (Q^T) in the upper-right block is the same construction after replacing (Q) by (Q^T); do not mix the two conventions in one calculation.

## 3. The associated-bundle connection

Let (A_L,A_R\in\Omega^1(M,\mathfrak{so}(3))) be the two local spatial connection one-forms, acting in the left and right channels. Under local frame changes (g_L,g_R),
[
Q'=g_LQg_R^{-1},
]
[
A_L'=g_LA_Lg_L^{-1}-(dg_L)g_L^{-1},\
A_R'=g_RA_Rg_R^{-1}-(dg_R)g_R^{-1}.
]
For orthogonal matrices (g_R^{-1}=g_R^T), this is the same convention as (Q'=A_LQA_R^T) for the finite local rotations.

The unique natural first-order covariant derivative on the Hom-bundle (\operatorname{Hom}(V_R,V_L)) in this convention is
[
\boxed{D Q=dQ+A_LQ-QA_R.}
]
A direct substitution gives
[
(DQ)'=g_L(DQ)g_R^{-1}.
]
Thus (DQ=0) is a gauge-covariant statement: the relative-frame map is parallel for the pair of channel connections.

Writing
[
F_L=dA_L+A_L\wedge A_L,\qquad
F_R=dA_R+A_R\wedge A_R,
]
the induced curvature on the Hom-bundle is
[
\boxed{D^2Q=F_LQ-QF_R.}
]
Consequently, a parallel relative frame must satisfy
[
DQ=0\quad\Longrightarrow\quad F_LQ=QF_R.
]
This is a necessary curvature-intertwining condition, not an independent field equation. Conversely, curvature compatibility alone is not sufficient globally for a parallel (Q): holonomy and topology can obstruct a global parallel section.

The fixed-fibre stabilizer is the twisted diagonal:
[
A_LQ=QA_R.
]
This is exactly the infinitesimal condition that leaves (J_Q) unchanged. Independent rotations transport the fibre; only the twisted diagonal stabilizer acts within one fixed (Q)-fibre.

## 4. Fano cocycle compatibility

For each Fano factor, T306 supplies a section-dependent local cocycle
[
c(g,u)=\rho(s(gu)^{-1}g s(u))\in S_4\subset SO(3),
]
with
[
c(g_1g_2,u)=c(g_1,g_2u)c(g_2,u).
]
For two factors take (A_L=c(g_L,u)) and (A_R=c(g_R,v)). The relative frame and Hodge complex structure transform by
[
Q'=A_LQA_R^T,\qquad J_Q'=\operatorname{diag}(A_L,A_R)J_Q\operatorname{diag}(A_L,A_R)^T.
]
The cocycle identity is the discrete transition-function law needed to glue these local frame descriptions. It does **not** make (GL(3,2)) a subgroup of (SO(3)): the global finite group acts on the Fano base, while its local isotropy is represented by (S_4).

The six-dimensional intertwiner space from GEOM-BB-16 is a potential source of additional equivariant bivector channels on the full incidence module. It does not yet select (A_L,A_R), a connection one-form, or a projection to the six-Majorana (mathfrak{so}(6)). Those constructions remain separate open steps.

## 5. BBGN torsion: what is preserved

Use the already-defined three-form
[
H=\operatorname{vol}_L-\operatorname{vol}_R
=e^{012}-e^{345},
\qquad K_T=\varepsilon(H)+\varepsilon(H)^*.
]
For (A_L,A_R\in SO(3)),
[
A_L^*\operatorname{vol}_L=\det(A_L)\operatorname{vol}_L=\operatorname{vol}_L,
\quad
A_R^*\operatorname{vol}_R=\operatorname{vol}_R.
]
Therefore the product local cocycle preserves (H) and its induced operator (K_T). Under exchange of the two channels, (H\mapsto-H) and (K_T\mapsto-K_T). It is an exchange-odd torsion line, not an exchange-invariant signed three-form.

This proves covariance under the proper local product rotations. It does not prove that the B7 T381 incidence torsion and the Q6 exterior-algebra operator (K_T) are the same chain-level object. That identification remains OPEN.

## 6. Optical geometry is an independent calibration layer

For calibrated eye centres (r_L,r_R), local sight directions (u_L,u_R), and positive ranges (\lambda_L,\lambda_R), the common-frame ray intersection condition can be written in the left frame as
[
\lambda_Lu_L-Q u_R=b_L,
]
with the direction conventions fixed in Supplement D. This is the two-ray triangulation equation. It requires the baseline and calibrated ray directions; (Q) alone does not determine metric depth.

Vieth–Müller describes the ideal zero-disparity horopter for the symmetric fixation model. Panum's fusional region is a tolerance region around zero disparity, not the horopter itself. The Zernike maps (A_L,A_R) and modal transport (T(Q)) can supply measured optical data, but equivariance of measured coefficients under the Fano cocycle remains OPEN. The positional 64-mode Zeckendorf/Zernike indexing is not an algebraic intertwiner and is not used as one here.

## 7. Relationship to the spherical Q6 connection

The spherical connection of PR #2018 is a concrete local (SO(3)) connection in a chosen observer frame. It can be used as one input for (A_L) or (A_R), or as a common connection in the diagonal special case. It does not by itself supply two independent ocular connections.

The cubical Q6 discretization in PR #2018 samples one chosen ((\theta,\phi)) chart on two Q6 axes. Its exact plaquette-flux and cubical Bianchi checks remain valid for that declared chart. They do not prove a canonical global (Q_6\to S^2) map, Fano equivariance, or a non-Abelian six-axis continuum limit.

The correct next discrete construction is therefore not to identify all Q6 axes with spacetime axes by fiat. It is to define edge transports in the associated binocular bundle, with transition functions from the two Fano cocycles, and then audit plaquette covariance and Bianchi identities.

## 8. Exact claims and open obligations

| Claim | Status |
|---|---|
| (J_Q^T=-J_Q), (J_Q^2=-I_6), and local covariance | **PROVED** by block algebra |
| (DQ=dQ+A_LQ-QA_R) transforms covariantly | **PROVED** by gauge substitution |
| (D^2Q=F_LQ-QF_R) | **PROVED** by connection algebra |
| (DQ=0\Rightarrow F_LQ=QF_R) | **PROVED** |
| Fano global action via local (S_4) cocycles | **EXACT_CERTIFICATE** (T306) |
| BBGN (H,K_T) preserved by proper local product rotations | **PROVED** |
| BBGN (H,K_T) odd under channel exchange | **EXACT_CERTIFICATE** |
| 24 relative-frame Pauli fibres of rank 191 | **EXACT_CERTIFICATE**, subject to PR #2019 CI |
| Six Fano incidence bivector channels | **PROVED** as a Hom-space dimension; no preferred connection selected |
| B7 T381 torsion equals Q6 (K_T) at chain level | **OPEN** |
| Measured Zernike/Fano equivariance | **OPEN** |
| Canonical Fano-equivariant discretization of the binocular connection | **OPEN** |
| Full Lorentz/boost representation and CSS-protected symmetry | **OPEN / not claimed** |

## 9. Reproduction and parent records

Run the inherited exact audits:
```bash
python scripts/audit_q6_singlet_pair_code.py
python scripts/audit_q6_binocular_hodge_fano_torsion.py
python scripts/audit_t306_fano_stabilizer_frame_cocycle.py
python scripts/audits/q6_bgn_parallel_torsion.py
```

Parent dossiers:
- PR #2018: spherical connection, discrete Q6 connection, GEOM-BB-15 and GEOM-BB-16.
- PR #2019: relative-Hodge fibre, Fano/Singer local cocycle, BBGN torsion, binocular geometry and 24-fibre Pauli audit.
- PR #2017: concrete observer (SO(3)) action on the six existing Q6 Majoranas.
- PR #2015: vierbein, spinor and observer-adapted Hodge foundations.

**No merge requested or performed.**
