# GEOM-NARESSI-06I — TBT-OPI random twists and the Fano-spread stabilizer

## Question

Does the Fano 3-spread
\[
\mathcal S=\{\alpha^r\mathbb F_8:0\le r<585\}
\]
remain fixed under the per-constraint linear maps in Twisted Bent Target OPI?

## What the DQI paper actually specifies

In Definition III.5, for each evaluation point \(\alpha\in\mathbb F_{2^{12}}^*\), the target is formed using an independently sampled
\[
A_\alpha\sim GL_{12}(\mathbb F_2),\qquad
F_\alpha=\phi^{-1}(A_\alpha\phi(S_6)).
\]
Thus the paper specifies a distribution of independent invertible binary linear maps, not one common map and not a map chosen to preserve the GF(8) subfield. The paper's construction proves efficient implementation by a basis change (O(k^2) CNOTs); it does not assert preservation of the fixed Fano spread.

## Exact stabilizer criterion

Regard \(\mathbb F_{2^{12}}\) as a four-dimensional vector space over its unique subfield \(\mathbb F_8\). The 585 members of \(\mathcal S\) are exactly its one-dimensional \(\mathbb F_8\)-subspaces.

The setwise stabilizer of this Desarguesian spread in \(GL_{12}(2)\) is the semilinear group
\[
\operatorname{Stab}_{GL_{12}(2)}(\mathcal S)
\cong \Gamma L(4,8)=GL(4,8)\rtimes\operatorname{Gal}(\mathbb F_8/\mathbb F_2).
\]
Consequently, for a given binary matrix \(A\),
\[
A(\mathcal S)=\mathcal S
\quad\Longleftrightarrow\quad
A\in\Gamma L(4,8).
\]
This is the exact test to apply to every published or recovered \(A_\alpha\). Merely being invertible over \(\mathbb F_2\) is insufficient.

The stabilizer order is
\[
|\Gamma L(4,8)|=
3\prod_{j=0}^{3}(8^4-8^j)
=725729158103040.
\]
Since
\[
|GL(12,2)|=6441762292785762141878919881400879415296000,
\]
a uniform random \(A\in GL(12,2)\) preserves this particular spread with probability exactly
\[
\frac{|\Gamma L(4,8)|}{|GL(12,2)|}
\approx1.1266003387\times10^{-28}.
\]
For 4095 independently sampled maps, the expected number preserving the fixed spread is only about \(4.61\times10^{-25}\). This expectation is a consequence of the stated random-map model; it is not a measurement of a particular circuit instance.

## What survives a generic twist

Every invertible \(A\) sends a Fano spread to another Desarguesian Fano spread \(A(\mathcal S)\). Therefore the abstract 585-plane partition and the Fano incidence survive after transporting the spread together with the coordinates. What generally fails is alignment with the original, fixed partition \(\mathcal S\).

Likewise, \(A(S_6)\) remains a 2016-element set and is the level set of the transported quadratic form \(q_A(v)=q(A^{-1}v)\). Its intersection distribution with the original 585 planes is not forced to remain
\[
( N_0,N_2,N_4,N_6 )=(45,180,252,108).
\]
That distribution in GEOM-NARESSI-06H is certified for the base form in the displayed nested basis only.

## Forensic boundary: paper versus the 893-qubit decoder bundle

The paper gives the random-matrix model but does not publish the concrete list of all \(A_\alpha\) as part of Definition III.5. The previously audited log5.pdf bundle is a hash-pinned source inventory for the hybrid6-guard893 reversible decoder. Its decoder implementation and its run-ledger hash establish decoder provenance and circuit reproducibility; they do not, by themselves, expose the 4095 OPI target matrices. No concrete \(A_\alpha\) list has yet been recovered from that bundle or tied to the 893-qubit circuit.

Accordingly, do not claim that the 893-qubit candidate uses 4095 independently sampled TBT-OPI twists unless its exact instance input is separately identified. Nor should the paper's random-map definition be silently substituted for that candidate's concrete input.

## Epistemic register

- **PROVED:** the spread stabilizer is \(\Gamma L(4,8)\); the exact group orders and random-map preservation probability above.
- **EXACT_CERTIFICATE:** the 06H base-spread and base-target incidence distribution remains valid in its stated basis.
- **CONDITIONAL:** under the paper's independent uniform \(GL(12,2)\) model, essentially none of the 4095 maps preserve the fixed spread.
- **OPEN:** recover the actual per-constraint matrices and coordinate map \(\phi\) for a concrete OPI instance; test each matrix against the stabilizer; recompute the 585-plane intersection histograms; identify whether the 893-qubit decoder candidate is paired with that instance.

## References

- T. Khattar et al., *Verifiable Quantum Advantage via Optimized DQI Circuits*, arXiv:2510.10967, Definition III.5 and Lemma III.6 (TBT-OPI random independent \(GL_{2k}(2)\) twists).
- GEOM-NARESSI-06G and GEOM-NARESSI-06H for the nested field tower and the base Fano spread.


## Executable audit — exact matrix interface

Added `scripts/audit_geom_naressi_06i_tbt_opi_matrices.py`. It accepts a JSON array of 12-column binary matrices in the declared GF(2^12) polynomial basis, checks invertibility, maps all 585 source Fano planes, and tests whether each image plane remains one member of the original fixed spread. It also checks that the 585 image planes are distinct. The self-test verifies two known semilinear stabilizer elements: multiplication by the primitive field element and Frobenius squaring.

Independent local regression:
- field subfield generator `gamma = 0x3a9);
- spread partition covers exactly 4095 nonzero field elements;
- multiplication-by-alpha: 585/585 planes preserved;
- Frobenius square: 585/585 planes preserved;
- elementary binary shear: 512 source planes fail the fixed-spread membership test, and its image meets 73 distinct original spread planes.

This validates the auditor on positive and negative controls. It does **not** supply or certify the missing instance matrices. The executable input contract is now ready for an authentic OPI instance export.
