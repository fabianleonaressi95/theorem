# T240 — Integral first-homology map of the Johnson orientation-cover transfer

**Status:** EXACT_CERTIFICATE — exact integral Smith-normal-form audit passed.  
**Depends on:** [T228](T228-nonorientable-johnson-surface.md), [T229](T229-orientation-double-cover.md), [T239](T239-johnson-surface-transfer-to-genus11-interface.md).  
**Audit:** `audits/q6_t240_integral_h1_transfer_snf.py`.  
**Tests:** `tests/test_q6_t240_integral_h1_transfer_snf.py`.

## The induced map

T239 defines the integral chain transfer
[
\operatorname{Tr}:C_*(\Sigma_J;\mathbb Z)\longrightarrow
C_*(\widetilde\Sigma_J;\mathbb Z)
]
by summing the two lifts of each simplex, with the lifted edge orientations induced from the base. It satisfies
[
p_*\operatorname{Tr}=2\,\mathrm{id}
]
on cellular chains and therefore on integral homology.

The already-certified homology groups are
[
H_1(\Sigma_J;\mathbb Z)\cong\mathbb Z^{11}\oplus\mathbb Z/2,
\qquad
H_1(\widetilde\Sigma_J;\mathbb Z)\cong\mathbb Z^{22}.
]

## Consequences that do not depend on a choice of basis

1. The order-two subgroup of the source maps to zero: a homomorphism sends torsion to torsion, and the target is torsion-free.
2. On the free quotient, the transfer is injective. Indeed, if (x\) is a free class and (\operatorname{Tr}(x)=0), then (2x=p_*\operatorname{Tr}(x)=0), hence (x=0).
3. Thus the induced map has kernel exactly (\mathbb Z/2) and image rank 11.

The exact Smith-normal-form audit resolves this question: the rank-11 transfer image is a primitive sublattice of (\\mathbb Z^{22}); its cokernel is torsion-free of free rank 11.

## Smith-normal-form computation

Choose spanning trees in the base and cover 1-skeleta. The 71 and 141 non-tree edges respectively give integral coordinates on the cycle lattices. Let
- (B_\Sigma\in M_{71\times60}(\mathbb Z)) be the base face-boundary matrix;
- (B_{\widetilde\Sigma}\in M_{141\times120}(\mathbb Z)) be the lifted face-boundary matrix;
- (T\in M_{141\times71}(\mathbb Z)) be the transfer on fundamental-cycle coordinates.

The audit verifies the exact relation (T B_\Sigma=B_{\widetilde\Sigma}P), where (P) sends each base face to the sum of its two lifts. It then computes the Smith form of
[
[\,B_{\widetilde\Sigma}\mid T\,].
]
The combined matrix has 130 nonzero Smith factors, all equal to 1; there are no non-unit invariant factors. Thus the cokernel has no torsion, and the transfer image is primitive in (H_1(\widetilde\Sigma;\mathbb Z)). The audit computes this from the integer matrices, not from rational ranks.

## Deck decomposition

The deck involution exchanges the two lifts in each transfer sum, so the transfer image is deck-invariant. Over (\mathbb Q\), the invariant subspace is exactly the transfer image; since the cover has (b_1=22), the invariant and anti-invariant eigenspaces each have dimension 11. This is a rational eigenspace statement; it does not by itself assert an integral direct-sum splitting of the homology lattice.

## Scope

This is an integral homology calculation for the finite combinatorial orientation cover. It does not construct a metric, Cartan/coframe field, Lorentzian solution, or physical PSU–Anti-Twin wormhole.
