# Actual-archive audit of the RGS–Q6 anisotropic triplets

**Date:** 2026-12-04  
**Status:** finite-level numerical replay; representation identification remains open.

## Scope and provenance

This audit uses the supplied `188D_FINAL_BUNDLE.zip` and
`A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip`, not synthetic matrices. Their SHA-256
digests and the numerical report are recorded in
`reports/RGS_Q6_ANISOTROPIC_TRIPLETS_ACTUAL_ARCHIVE_AUDIT_2026-12-04.json`.

The replay checks the archived (K_0,J_A,J_B,J,Q_{
m tangent}), the archived
Q6 edge ordering, and the repository's (n=1) intrinsic FEEC construction.
It is a finite-dimensional check. Hashes identify the supplied bytes but do
not independently certify their historical producer provenance.

## 1. Source-space result: two distinct anisotropic triplets

The archive identities hold:
- (J=[J_A;J_B]) exactly;
- (operatorname{rank}J_A=operatorname{rank}J_B=3) and
  (operatorname{rank}J=6);
- (J_A^TJ_A=I_3), (J_B^TJ_B=I_3), and
  (|J_A^TJ_B|_F=1.32\times10^{-16});
- the two copies of (K_0) in the 188D and A13 archives agree exactly.

The restricted source forms have spectra
[
\operatorname{spec}(J_A^TK_0J_A)=(0.5,0.6,0.7),\
\operatorname{spec}(J_B^TK_0J_B)=(0.8,0.9,1.0).
]
Their traceless anisotropy invariants are
[
\operatorname{tr}(D_A^2)=0.02,\qquad
\operatorname{tr}(D_B^2)=0.02.
]
The cross form is numerically zero:
(|J_A^TK_0J_B|_F=5.70\times10^{-16}).
The source-space invariance residuals
[
\|K_0J_A-J_A(J_A^TK_0J_A)\|_F=6.89\times10^{-15},\quad
\|K_0J_B-J_B(J_B^TK_0J_B)\|_F=8.02\times10^{-15}
]
show that **A and B are separately invariant under the archived (K_0)**.
They are not one isotropic six-dimensional multiplet.

## 2. Transport into the actual Q6 FEEC metric

The A13 tangent-to-edge map has shape (192\times188) and
(|Q^TQ-I|_F=1.31\times10^{-14}). Its archived edge ordering exactly
matches the repository's Q6 FEEC ordering; the coarse complex has 64 vertices,
192 edges, 240 faces, and (d_1d_0=0).

Set (Y_A=QJ_A), (Y_B=QJ_B). Using the assembled intrinsic
Q1/Nedelec/constant-2-form (M_1) at refinement (n=1), the two sectors
remain full rank and anisotropic, but are no longer exactly orthogonal:
[
\|G_{AB}\|_F=0.0560069,\qquad
\|G_A^{-1/2}G_{AB}G_B^{-1/2}\|_F=0.0338662.
]
The whitened total Hodge forms (H_s=H_s^{\rm ex}+H_s^{\rm co}) have
[
\operatorname{spec}(\widehat H_A)
=(4.93625,5.29321,5.88441),\
\operatorname{spec}(\widehat H_B)
=(5.29794,5.62800,5.89695).
]
Their relative traceless anisotropies are respectively 0.07260 and 0.04364.
The whitened cross-energy block is nonzero:
[
\|W_A^TH_{AB}W_B\|_F=0.54123,
\]
with relative coupling 0.04017. Exact and coexact contributions are kept
separate in the JSON report.

Thus source-space decoupling under (K_0) does **not** imply decoupling under
the transported FEEC Hodge form.

## 3. Symmetry: full FEEC versus the archived triplets

For the five adjacent coordinate swaps and six coordinate flips generating
the tested (B_6) action, the full FEEC problem is equivariant:
- maximum relative (M_1)-invariance defect: 0;
- maximum relative Hodge-1 stiffness equivariance defect:
  (3.34\times10^{-16}).

However, the metric leakage of the archived spaces is large:
- A separately: 0.894–0.990;
- B separately: 0.915–0.993;
- joint A+B: 0.900–0.981.

Consequently, neither A nor B nor their joint six-space is invariant under
these tested (B_6) generators. The compressed AB/BA blocks are nonzero,
but they cannot be interpreted as a representation or as evidence that the
sectors are merely exchanged: the joint space itself leaks strongly.

This conclusion is specific to the tested full (B_6) action. The smaller
geometry-compatible (O_h) subgroup of order 16 must be audited separately;
this report does not identify its action on the two triplets.

## 4. Spectral alignment

For the generalized problem (A_1x=\lambda M_1x), the first complete
six-dimensional FEEC cluster is at
(lambda=1.7142857143). Its six principal angles with A+B are
75.15°, 77.54°, 80.92°, 83.06°, 85.68°, and 90.00°.
The next complete cluster has dimension 15 at
(lambda=1.8461538462). The next cluster is cut by the 24-vector search
window and is therefore not used for a match.

The generalized eigenpair residuals are below (2.3\times10^{-15}), and
the 24-vector (M_1)-orthonormality defect is below (4.9\times10^{-15}).
The archived A+B space is therefore **not** the lowest six-dimensional FEEC
eigenspace. No match to a complete three-dimensional cluster occurs in the
resolved first-24 window.

## 5. Conclusion and next falsifiable test

The current evidence separates three statements:

1. **Verified at source level:** A and B are distinct, anisotropic,
   (K_0)-invariant triplets with negligible source cross-coupling.
2. **Verified at FEEC level (n=1):** the transported triplets have a small
   nonzero metric overlap and a nonzero Hodge energy coupling.
3. **Not established:** an invariant representation of (B_6), an exchange
   law between A and B, or identification with the lowest FEEC spectral
   cluster.

The next targeted computation is the induced action of the geometry-compatible
16-element (O_h) subgroup on (Y_A,Y_B), with the same (M_1)-metric
leakage and AB/BA block diagnostics. Then repeat at (n=2,3,4) and test
whether the conclusions persist under FEEC prolongation. No continuum
convergence claim is made.


## 6. T113-D induced O_h subgroup: archive-backed n=1..4 action test

The 48 signed 3D coordinate permutations were reconstructed from the
hash-checked 64-site RGS seed. Their induced permutations on the 64 Q6
vertices were tested against the canonical adjacency matrix. Exactly 16
satisfy the exact identity
\[
P A_{Q_6}P^T=A_{Q_6}.
\]
The selected set contains the identity and is closed under composition.
The other 32 transformations are excluded; they are not treated as Q6
symmetries. The 16 maps are lifted as signed coordinate permutations of the
refined six-cube, not replaced by a Reynolds average.

For each of n=1,2,3,4, the lifted edge actions preserve the assembled FEEC
M1 matrix exactly (relative sparse defect 0). The induced triplet tests give:

| n | A leakage range | B leakage range | joint A+B leakage range |
|---:|---:|---:|---:|
| 1 | 0 to 0.995832 | 0 to 0.996270 | 0 to 0.986558 |
| 2 | 0 to 0.995832 | 0 to 0.996270 | 0 to 0.986558 |
| 3 | 0 to 0.995832 | 0 to 0.996270 | 0 to 0.986558 |
| 4 | 0 to 0.995832 | 0 to 0.996270 | 0 to 0.986558 |

**Only the identity among the 16 induced transformations preserves A, B,
or their joint six-dimensional span.** The other 15 maps have substantial
leakage in all three tests. Their compressed AB and BA blocks are nonzero;
the maximum Frobenius norms are 0.310968 and 0.311626, respectively.

The same leakage extrema at all four refinements are consistent with the
exact signed-cube lift commuting with the integrated Nedelec prolongation.
This is a finite-refinement invariance statement for this specific FEEC
construction, not a continuum-limit result.

### Interpretation

The correct T113-D subgroup does **not** restore an O_h16 representation on
the archived anisotropic triplets. The FEEC metric is O_h16-invariant, but
the archived A/B subspaces are not. Thus the failure is not caused by
testing the wrong 32 O_h maps or by loss of the FEEC metric symmetry.
It is a mismatch between the archived RGS triplet subspaces and the
O_h16 action induced on Q6.

The identity is the only stabilizer element found in this six-dimensional
subspace test. This does not exclude a different invariant subspace obtained
by decomposing the full 188D representation or by constructing new
O_h-equivariant combinations; neither is claimed here.
