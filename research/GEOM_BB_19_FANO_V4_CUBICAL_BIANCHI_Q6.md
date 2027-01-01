# GEOM-BB-19 — Fano–V4 connection and cubical Bianchi identity on Q6

**Parent:** GEOM-BB-19 / PR #2022.  
**Branch:** `research/q6-cubical-fano-v4-connection-v01`.  
**Model:** standard cubical 6-cube, with two independent 3-axis channels.

## 1. The Fano line supplies the Klein four group

Choose the nonzero covector
[
\chi=(1,1,1)\in(\mathbb F_2^3)^*.
]
Its kernel has three nonzero points
[
\mathcal L=\ker\chi\setminus\{0\}
=\{110,101,011\}.
]
These are the points of one Fano line; their sum in (\mathbb F_2^3) is zero. Represent them in each channel by
[
R_1=\operatorname{diag}(1,-1,-1),\quad
R_2=\operatorname{diag}(-1,1,-1),\quad
R_3=\operatorname{diag}(-1,-1,1).
]
Then
[
R_i^2=I,\qquad R_1R_2=R_3,\qquad R_1R_2R_3=I.
]
Thus the Fano line is represented exactly by the three nonidentity elements of
(V_4=\{I,R_1,R_2,R_3\}\). This is not a linear isomorphism between the Fano plane and Euclidean axes; it is a chosen local oriented realization of the Fano-line incidence algebra.

## 2. Global Fano/Singer action and local S4 gauge symmetry\n\nThe full group (GL(3,2)), of order 168, acts transitively on the seven Fano lines. The stabilizer of the selected line has order 24 and acts faithfully as (S_4) on the four points of the complementary affine plane. A section of the seven-line orbit gives the induced rotation cocycle\n\n\\[\nc(g,\\ell)=\\rho\\bigl(s(g\\ell)^{-1}g s(\\ell)\\bigr)\\in SO(3).\n\\]\n\nThe audit checks its cocycle identity exhaustively (197,568 cases). A Singer cycle of order 7 is transitive on the seven lines, and the induced fibre transport closes after one seven-step orbit. This retains the global Fano/Singer action on the **bundle of line choices**. It does not claim that Singer preserves the cubical axes of one fixed Q6 chart.\n\n## 3. Local S4 gauge symmetry

The proper signed-permutation rotations of the cube form the octahedral group of order 24, isomorphic to (S_4). It normalizes (V_4), and conjugation permutes its three nonidentity elements through the full (S_3). Therefore (V_4\triangleleft S_4\subset SO(3)).

Use an independent copy on each channel:
[
G_{\rm loc}=S_{4,L}\times S_{4,R}.
]
This is a local gauge group acting on the two 3-dimensional fibres. It does **not** assert a faithful embedding (GL(3,2)\to SO(3)), nor does it make a chosen covector or oriented Fano line canonical under all of (GL(3,2)).

The BBGN 3-form (H=\\mathrm{vol}_L-\\mathrm{vol}_R) is preserved by independent proper rotations in (S_{4,L}\\times S_{4,R}), because both determinants are (+1); channel exchange sends (H\\mapsto-H). This is checked over all 576 independent pairs of local rotations.\n\n## 4. Exact edge connection on the 6-cube

Write a Q6 vertex as (x=(x_0,\ldots,x_5)\in\mathbb F_2^6). The left channel uses directions (0,1,2), the right channel (3,4,5). For each channel, cycle its three directions and assign the edge link
[
U_d(x)=R_d^{\,x_{\operatorname{next}(d)}}.
]
Links in the other channel are the identity. All link matrices are exact signed-permutation rotations. The image of each channel connection is (V_4), and independent vertexwise gauge transformations (g_L(x),g_R(x)\in S_4) act by
[
U'_d(x)=g(x)U_d(x)g(x+e_d)^{-1}.
]

The construction uses the selected Fano line in each channel and keeps the two channels independent. The edge rule is an explicit representative, not a claim that the full (GL(3,2)\times GL(3,2)) acts by cubical automorphisms.

## 5. All 240 square holonomies

For (a<b), define the oriented plaquette based at its lower corner:
[
P_{ab}(x)=U_a(x)U_b(x+e_a)U_a(x+e_b)^{-1}U_b(x)^{-1}.
]
Exact enumeration gives:
- 48 non-flat left-channel squares;
- 48 non-flat right-channel squares;
- 144 cross-channel squares with identity holonomy;
- 96 active squares in total, forming 48 antipodal pairs.

The 144 cross-channel faces are flat because the two edge rules depend only on coordinates in their own channel. This reproduces the previously observed 96-active-square sector without introducing left-right cross curvature.

## 6. Cubical Bianchi identity on all 160 cubes

For each oriented cube with directions (i<j<k), take the six faces with the outward cubical boundary signs
[
\partial[i,j,k]=[j,k]_{i=1}-[j,k]_{i=0}
-[i,k]_{j=1}+[i,k]_{j=0}
+[i,j]_{k=1}-[i,j]_{k=0}.
]
Transport each upper face holonomy along the corresponding lower-to-upper cube edge back to the lower cube vertex. Denote the six commonly based holonomies by (\widehat P_F). The exact certificate verifies
[
\boxed{\prod_{F\subset\partial C_3}
\widehat P_F^{\,\epsilon(F,C_3)}=I}
]
for every one of the 160 cubes, separately in both channels.

The link image is (V_4), hence the six face holonomies commute in the displayed gauge; the identity follows from exact cancellation of every oriented edge contribution in the cube boundary. This is a genuine cubical Bianchi certificate for this specified connection, but not yet a general non-Abelian Bianchi theorem for arbitrary Q6 links.

## 7. Gauge-covariant verification

The audit applies 24 deterministic, vertex-dependent (S_4\times S_4) gauge configurations. It checks:
- 9,216 edge-link gauge laws;
- 11,520 plaquette conjugation laws;
- 46,080 common-basepoint face-transport laws;
- 7,680 gauge-transformed cube Bianchi identities.

The common-basepoint transport is essential: it ensures all six face holonomies transform by conjugation at the same cube vertex, so their ordered product remains the identity.

## 8. Reproduction

```bash
python scripts/audit_q6_cubical_fano_v4_connection.py
python -m unittest tests.test_q6_cubical_fano_v4_connection -v
```

## 9. Epistemic ledger

| Claim | Status |
|---|---|
| Fano-line to (V_4) representation | **EXACT_CERTIFICATE** |
| Local octahedral (S_4) normalizer and (S_3) action | **EXACT_CERTIFICATE** |\n| Full (GL(3,2))/Singer action on seven Fano-line fibres via induced (SO(3)) cocycle | **EXACT_CERTIFICATE** |\n| BBGN (H=\\mathrm{vol}_L-\\mathrm{vol}_R) invariance and exchange-oddness | **EXACT_CERTIFICATE** |
| 64/192/240/160 Q6 cell counts | **EXACT_CERTIFICATE** |
| 96 active faces, 48 antipodal pairs, 144 cross-channel flat faces | **EXACT_CERTIFICATE** |
| Cubical Bianchi for the specified two-channel connection | **EXACT_CERTIFICATE** |
| Vertexwise (S_4\times S_4) gauge covariance | **EXACT_CERTIFICATE** |
| Full (GL(3,2)\times GL(3,2))-equivariance of cubical axis labelling in one fixed Q6 chart | **OPEN** |
| Canonical covector/oriented Fano-line choice | **OPEN** |
| General non-Abelian extension beyond the (V_4) link image | **OPEN** |
| B7 T381 and Q6 (K_T) chain-level torsion identification | **OPEN** |

The construction is therefore a finite, exact, gauge-covariant model on the full Q6 3-skeleton. Its non-Abelian extension and its canonicality remain separate research questions.
