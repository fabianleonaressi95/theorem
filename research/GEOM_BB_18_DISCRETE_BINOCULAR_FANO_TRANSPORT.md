# GEOM-BB-18 — Discrete binocular Fano transport and curvature

**Parent:** PR #2020 / GEOM-BB-17.  
**Branch:** `research/q6-binocular-discrete-fano-transport-v01`.  
**Scope:** exact finite-gauge audit on one oriented square, plus the differential Bianchi identity. This is a local transport certificate, not yet a canonical Q6 cubical connection.

## 1. Associated-bundle edge transport

At each vertex (x), let (Q_x:V_R(x)\to V_L(x)) be the relative-frame map. On an oriented edge (e:x\to y), let (U^L_e) and (U^R_e) be the two channel transports. Under independent local frame changes,
[
Q_x' = g_L(x)Q_xg_R(x)^{-1},qquad
(U^L_e)'=g_L(x)U^L_eg_L(y)^{-1},
]
[
(U^R_e)'=g_R(x)U^R_eg_R(y)^{-1}.
]
The edge-parallel transport and its covariant difference are
[
\mathcal T_e(Q_y)=U^L_eQ_y(U^R_e)^{-1},qquad
\Delta_eQ=\mathcal T_e(Q_y)-Q_x.
]
Direct substitution gives the exact source-fibre law
[
\boxed{(\Delta_eQ)'=g_L(x)(\Delta_eQ)g_R(x)^{-1}.}
]
Thus the condition \(\Delta_eQ=0\) is gauge invariant. It is the discrete counterpart of (DQ=0) from GEOM-BB-17.

## 2. Plaquette curvature and relative obstruction

For the oriented square (0\to1\to2\to3\to0), define
[
P_L=U^L_{01}U^L_{12}U^L_{23}U^L_{30},\qquad
P_R=U^R_{01}U^R_{12}U^R_{23}U^R_{30}.
]
The exact transformation laws are
[
P_L'=g_L(0)P_Lg_L(0)^{-1},qquad
P_R'=g_R(0)P_Rg_R(0)^{-1}.
]
The relative integrability obstruction
[
B=P_LQ_0-Q_0P_R
]
therefore transforms as
[
\boxed{B'=g_L(0)Bg_R(0)^{-1}.}
]
If a nondegenerate parallel relative frame exists around the loop, then (B=0), equivalently (P_LQ_0=Q_0P_R). This is a necessary holonomy-intertwining condition; it does not by itself establish global existence or trivial holonomy.

## 3. Exact finite certificate

The audit reuses the already-certified T306 construction:
- (GL(3,2)) has order 168 and acts on the seven nonzero Fano points.
- The point stabilizer has order 24 and is represented by the proper rotational octahedral group (S_4\subset SO(3)).
- No faithful global embedding (GL(3,2)\to SO(3)) is asserted.

For each of 24 deterministic exact test configurations, the script chooses all link transports, relative frames, and vertex gauge transformations from this same 24-element rational signed-permutation subgroup. It verifies:
- 96 edge covariant-difference transformation identities;
- 48 left/right plaquette conjugation identities;
- 24 relative-obstruction transformation identities.

All matrix entries are exact rational integers. The script is `scripts/audit_q6_binocular_discrete_fano_transport.py`; regression tests are in `tests/test_q6_binocular_discrete_fano_transport.py`.

## 4. Bianchi identity: what is and is not certified

For a smooth connection (A\), (F=dA+A\wedge A) obeys
[
D_AF=dF+A\wedge F-F\wedge A=0.
]
This is the differential Bianchi identity. It follows algebraically from (D_A^2F=[F,F]) together with the graded Jacobi identity (equivalently, by expanding (dF+[A,F]), using (d^2=0), and cancelling the cubic terms). The audit includes an exact rational (\mathfrak{so}(3))-valued 2-jet regression at one point.

**Important boundary:** this does not prove a non-Abelian cubical lattice Bianchi identity for the Q6 cell complex. That requires an explicit oriented Q6 edge labelling, face transports, and a consistent base-point/dual-tree convention. It remains OPEN, as does a canonical Fano-equivariant assignment of those transports to Q6 edges.

## 5. Status ledger

| Claim | Status |
|---|---|
| Discrete Hom-bundle edge covariance under the finite local (S_4\times S_4) gauge group | **EXACT_CERTIFICATE** |
| Plaquette holonomy conjugation | **EXACT_CERTIFICATE** |
| Relative holonomy obstruction covariance | **EXACT_CERTIFICATE** |
| Smooth differential Bianchi identity | **PROVED** |
| Exact rational non-Abelian Bianchi regression | **EXACT_CERTIFICATE** |
| Canonical Fano-equivariant Q6 edge labelling | **OPEN** |
| Non-Abelian cubical lattice Bianchi for Q6 | **OPEN** |
| B7 T381 and Q6 (K_T) chain-level identification | **OPEN** |
| Measured Zernike/Fano equivariance and full Lorentz boosts | **OPEN** |

## 6. Reproduction

```bash
python scripts/audit_q6_binocular_discrete_fano_transport.py
python -m unittest tests.test_q6_binocular_discrete_fano_transport -v
```

No merge is requested or performed.
