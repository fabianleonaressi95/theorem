# PSU–Anti-Twin polar charge exchange and the Q6 complement involution

**Date:** 7 December 2026  
**Status:** exact discrete algebra under explicit quantization assumptions; physical identification of the charges and derivation of the exchange dynamics remain open.

## 1. Purpose and epistemic boundary

This note formalizes a candidate interpretation in which the PSU–Anti-Twin connection need not represent material traversal. It may instead support a discrete exchange of quantized charge/information between two sectors. The Q6 esagram carrier supplies a finite state-label structure for complementary configurations.

The following are kept distinct:
- \(C\): complement involution on the 64 esagram labels;
- \(S\): exchange of the PSU and Anti-Twin sheets;
- \(B\): a dynamical transfer operator, if derived from a physical action;
- \(Q\): a conserved physical charge, whose identity (electric, topological, spinorial, or other) must be specified.

No result below proves that Q6 labels are physical charges, that a signal propagates superluminally, or that a traversable wormhole exists.

## 2. Quantized two-sheet charge lattice

Assume a charge unit \(q_0\) and integer-valued sheet charges:
\[
Q_P=q_0 n_P,\qquad Q_A=q_0 n_A,\qquad n_P,n_A\in\mathbb Z.
\]
The total and relative charges are
\[
Q_\Sigma=Q_P+Q_A,\qquad Q_\Delta=Q_P-Q_A.
\]
An elementary integer transfer \(k\in\mathbb Z\) from PSU to Anti-Twin is
\[
\boxed{(n_P,n_A)\mapsto(n_P-k,n_A+k).}
\]
It gives
\[
Q_\Sigma'=Q_\Sigma,\qquad
Q_\Delta'=Q_\Delta-2kq_0.
\]
The reverse transfer is obtained with \(k\mapsto-k\). This is an exact lattice identity. It is the minimal conservative exchange law.

The sheet-swap operator is
\[
S=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad S^2=I,
\]
so \(S(Q_P,Q_A)^T=(Q_A,Q_P)^T\). In the symmetric/antisymmetric basis,
\[
Q_+=\frac{Q_P+Q_A}{\sqrt2},\qquad
Q_-=\frac{Q_P-Q_A}{\sqrt2},
\]
one has \(S(Q_+,Q_-)=(Q_+,-Q_-)\).

**Quantization subtlety.** \(Q_\pm\) are orthonormal coordinates in a real two-dimensional vector space; they are not automatically independently quantized in units \(q_0\). The original integer lattice maps to a rotated lattice with parity constraints. In particular, if \(n_\pm=(n_P\pm n_A)/\sqrt2\), the \(\sqrt2\) is a basis normalization, not a new elementary charge or a derivation of a physical \(\sqrt2 q_0\) quantum.

## 3. Q6 complement involution

Represent an esagram by an ordered pair of trigrams:
\[
x=(u,v),\qquad u,v\in\{0,\ldots,7\}.
\]
With the three line bits of each trigram encoded consistently, define the complement
\[
C(u,v)=(u\oplus7,\;v\oplus7),
\]
where \(\oplus\) is bitwise XOR. Then
\[
C^2=I,\qquad Cx\ne x.
\]
The 64 labels therefore split into exactly 32 disjoint two-element complement orbits \(\{x,Cx\}\).

On the 64-dimensional label space with basis \(|x\rangle\), define the permutation operator
\[
\widehat C|x\rangle=|Cx\rangle.
\]
Its projectors are
\[
P_C^\pm=\frac{I\pm\widehat C}{2}.
\]
Since there are 32 two-cycles and no fixed labels,
\[
\boxed{\operatorname{rank}P_C^+=32,\quad
\operatorname{rank}P_C^-=32.}
\]
For each orbit, normalized parity states are
\[
|x;\pm\rangle=\frac{|x\rangle\pm|Cx\rangle}{\sqrt2}.
\]
The factor \(1/\sqrt2\) is required for Hilbert-space normalization of a pair of orthonormal basis labels. It does not by itself establish a physical charge quantum.

### 3.1 Preserve the esagrammatic \(1+7+7+49\) decomposition

The complement-pair count \(32+32\) is a decomposition by the eigenvalue of the complement involution. It is **not** a replacement for the model's distinct product-sector decomposition:
\[
64=1+7+7+49.
\]
With the K'un reference state \(0\) in each trigram factor, write
\[
\mathbb R^8=\operatorname{span}\{|0\rangle\}\oplus V_7,
\qquad \dim V_7=7.
\]
Then
\[
\mathbb R^8\otimes\mathbb R^8
=(1\otimes1)\oplus(V_7\otimes1)
\oplus(1\otimes V_7)\oplus(V_7\otimes V_7),
\]
with dimensions \(1,7,7,49\). The 49 mixed sector is retained as a genuine product sector; it must not be collapsed into a generic six-cube or inferred to be a physical charge sector from its dimension alone.

The complement map \(C(u,v)=(u\oplus7,v\oplus7)\) is a separate permutation of the 64 labels. It generally mixes the four K'un-rooted product sectors. Therefore the complement eigenspaces of dimension 32 do not coincide term-by-term with \(1,7,7,49\). A physical identification between complement parity, the 49 mixed modes and polar charge requires an explicitly constructed intertwining map.

## 4. Do not identify complement with sheet exchange

The complement \(\widehat C\) acts on esagram labels. The sheet swap \(S\) acts on the two-sector index. On the tensor-product carrier
\[
\mathcal H_{\rm labels}\otimes\mathbb C^2_{\rm sheets},
\]
they act as
\[
\mathcal C=\widehat C\otimes I_2,\qquad
\mathcal S=I_{64}\otimes S.
\]
Therefore
\[
[\mathcal C,\mathcal S]=0.
\]
This is the natural independent-action model. An anticommutation relation \(\{\mathcal C,\mathcal S\}=0\) must not be asserted for these operators: it would require an additional, explicitly defined representation or grading and cannot follow from complementarity alone.

A transfer operator that changes sheet charge can be represented in the sheet factor by
\[
B=\sigma_x=S.
\]
With sheet grading \(Z=\sigma_z=\mathrm{diag}(1,-1)\),
\[
\{B,Z\}=0.
\]
This anticommutation is the precise statement that a one-step sheet-transfer operator flips the sheet grading. It is not an anticommutation between the Q6 complement and sheet exchange.

For a general Q6-dependent transfer, write
\[
B_Q=\sum_{x,y} b_{yx}|y\rangle\langle x|\otimes\sigma_x
\]
(or a charge-shift operator on a larger integer-charge Hilbert space). The coefficients \(b_{yx}\) must be derived from PSU dynamics; they are not fixed by the 64-state count.

## 5. Polar flux interpretation and conservation

If the exchanged quantity is a gauge charge, define it through a flux observable on each sheet, for example
\[
Q_s=\frac{1}{g}\int_{\mathcal S_s} {*F}
\]
with normalization chosen for the gauge theory. For a topological charge, the relevant closed form and normalization must be specified instead. The integer quantization condition is
\[
Q_s/q_0\in\mathbb Z.
\]

A discrete exchange event at the polar/interface degrees of freedom can be encoded by a transfer integer \(k\), with
\[
\Delta n_P=-k,\qquad \Delta n_A=+k.
\]
Then \(\Delta(n_P+n_A)=0\). In a local continuum description, this must arise from a continuity equation with an interface source/sink pair:
\[
\nabla_\mu j_P^\mu=-\mathcal I,\qquad
\nabla_\mu j_A^\mu=+\mathcal I.
\]
Adding the equations gives total-current conservation. The interface current \(\mathcal I\) and its support (the proposed poles or polar patches) must be derived from the action and boundary conditions.

A spherical geometry has no geometrically preferred north/south poles absent an additional axis, field, or boundary structure. Thus “polar exchange” is a model-specific localization hypothesis. It must identify the axis/normal field and demonstrate that the integrated flux is independent of the chosen enclosing surface when the relevant Gauss law applies.

Importantly, information transfer, gauge-charge transfer and matter transport are distinct:
- information transfer may change correlations/state labels without moving a conserved charge;
- charge transfer changes the sector charges and requires a compensating current or interface degree of freedom;
- matter traversal requires a causal worldline or field propagation through the geometry.

The proposed mechanism presently formalizes the second possibility conditionally and can encode the first. It does not establish the third.

## 6. The factor 2 and \(\sqrt2\): three different origins

There are three exact but conceptually distinct appearances.

### 6.1 Schwarzschild normalization
\[
r_s(m_P)=2\ell_P,\qquad r_s(m_P/2)=\ell_P.
\]
The factor 2 follows from \(r_s=2GM/c^2\) and the conventional Planck mass definition.

### 6.2 Complement-pair normalization
\[
|x;\pm\rangle=(|x\rangle\pm|Cx\rangle)/\sqrt2.
\]
The \(\sqrt2\) normalizes a superposition of two orthonormal basis labels.

### 6.3 Two-sheet Hadamard transform
\[
H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\quad H^2=I,\quad HSH=Z.
\]
This diagonalizes sheet exchange and maps the sheet basis to symmetric/antisymmetric coordinates.

These facts make a common two-sector algebra plausible, but they do **not** derive the Schwarzschild factor 2 from the Q6 \(\sqrt2\). The former is a gravitational-radius convention; the latter comes from orthonormal basis changes. A physical relation would require a single action or invariant whose reduction produces both coefficients.

## 7. Candidate algebraic architecture

The minimal kinematic carrier is
\[
\mathcal H_{\rm Q6}\otimes\mathcal H_{\rm sheet}
\]
with commuting involutions \(\mathcal C\) and \(\mathcal S\), and a transfer operator \(B\) that anticommutes with the sheet grading \(Z\). Integer charge sectors are attached through a charge-lattice Hilbert space \(\ell^2(\mathbb Z^2)\). A fully specified model would act on
\[
\mathcal H_{\rm total}
=\mathcal H_{\rm Q6}\otimes\mathbb C^2_{\rm sheet}
\otimes\ell^2(\mathbb Z^2).
\]
The elementary transfer shift is
\[
U_k|n_P,n_A\rangle
=|n_P-k,n_A+k\rangle.
\]
It commutes with total charge \(N_\Sigma=n_P+n_A\), while changing the relative charge by \(-2k\). A physical Hamiltonian can contain \(U_k\) only if its coupling is gauge invariant and derived from the interface dynamics.

## 8. Exact audit targets

The accompanying script/tests verify:
1. the 64 labels and 32 complement pairs;
2. \(C^2=I\) and absence of fixed labels;
3. ranks 32/32 of the complement projectors;
4. sheet-swap involution and its action on \(Q_\pm\);
5. integer transfer conservation and relative-charge shift;
6. Hadamard identities and the distinct operator commutation relations;
7. Planck normalization \(r_s(m_P)=2\ell_P\).

These are finite algebra and dimensional normalization checks only.

## 9. Open physical obligations

- Identify the charge \(Q\) and its gauge/topological symmetry.
- Derive \(q_0\) and integer quantization from the PSU action or boundary topology.
- Define the polar/interface degrees of freedom and their current \(\mathcal I\).
- Derive the transfer operator and its selection rules from the PSU–Anti-Twin dynamics.
- Determine whether Q6 labels are states, sectors, observables or merely a finite combinatorial carrier.
- Construct a continuum-to-Q6 map compatible with the gauge connection and spin bundle.
- Derive any relation between the gravitational factor 2 and the Q6 \(\sqrt2\) from a common invariant/action; absent this, keep them distinct.
- Prove unitarity, causality/no-signalling constraints and total-charge conservation for the proposed information exchange.

## 10. Result

**Exact within the stated discrete model:** an integer transfer \((n_P,n_A)\mapsto(n_P-k,n_A+k)\) conserves total charge; the Q6 complement splits 64 labels into 32 pairs and its even/odd projectors have rank 32 each; sheet exchange diagonalizes into symmetric/antisymmetric sectors under a normalized Hadamard transform.

**Not yet established:** that the PSU polar degrees of freedom physically carry these charges, that Q6 realizes their transfer, or that the Schwarzschild factor 2 and the Q6 \(\sqrt2\) share a physical origin.
