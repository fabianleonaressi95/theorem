# B4 -> B7: minimal auxiliary C7 carrier and the exact sqrt(14) mode

**Status:** EXACT_CERTIFICATE for the augmentation-ideal carrier, its equivariant boundary, its embedding in the B7 equator, and the cyclotomic norm identity. OPEN for a canonical C7-equivariant lift of the B4 subdivision map.

## 1. Why an auxiliary module is necessary

The earlier audit proves that the square bipyramid B4 has no nontrivial simplicial C7-action: its simplicial automorphism group has order 48, and 7 does not divide 48. Thus no nontrivial seventh-root Fourier character can be transported from B4 by a natural C7-equivariant simplicial chain map.

We therefore do not put a fictitious C7-action on B4. Instead, we attach the smallest standard integral C7-lattice carrying primitive seventh-root characters to the *target* B7 equator.

## 2. The minimal integral carrier

Let
\[
R=\mathbb Z[C_7]=\mathbb Z[P]/(P^7-1),\qquad
I=\ker(\varepsilon:R\to\mathbb Z),
\]
where \(\varepsilon(\sum n_jP^j)=\sum n_j\). The augmentation ideal \(I\) is free abelian of rank 6, stable under multiplication by \(P\). Over \(\mathbb Q\), it is the irreducible cyclotomic representation with minimal polynomial
\[
\Phi_7(X)=1+X+\cdots+X^6.
\]
Its complexification is the sum of the six nontrivial characters of C7, including the selected k=1 mode. Rank 6 is minimal for an integral lattice carrying a primitive seventh-root representation.

Use the two-term chain complex
\[
M_1=I\xrightarrow{\ d=P-I\ }M_0=I.
\]
Because \(P\) commutes with \(P-I\), this is a C7-equivariant chain complex. In the integral basis \(f_j=e_j-e_6\), j=0,...,5, the audit computes the action matrix and verifies
\[
\det((P-I)|_I)=7.
\]
Thus the differential is injective over Q; the primitive k=1 mode is a genuine chain-level mode, not a homology class. This distinction matters: the DH7/Fano calculation is spectral, not a claim about a new homology generator.

## 3. Exact embedding into B7

Identify the seven basis elements of \(\mathbb Z[C_7]\) with the seven cyclically ordered equatorial vertices of B7, and the corresponding cyclically oriented edges. The augmentation ideal embeds in the vertex and edge chain groups as the zero-sum sublattices.

The audit verifies exactly:
\[
d_1^{B_7}\,T_1F=T_0F\,(P-I)|_I,
\]
where F is the integral basis matrix for I. It also checks that the ambient C7 rotation on the B7 equator intertwines with P on the carrier. Therefore the added carrier changes none of the existing B4-to-B7 subdivision boundary identities: it is a second, compatible chain-level input landing in the same B7 target.

The correct diagram is a span
\[
C_*(B_4)\xrightarrow{\ T\ }C_*(B_7)
\xleftarrow{\ \iota\ }M_*,
\]
not a claim that the direct sum of the two sources embeds. Their images overlap along the equator. In particular, this construction does not manufacture a C7 action on B4 and does not make T itself C7-equivariant.

## 4. Recovery of the sqrt(14) scale on the carrier

On M, the cyclic convolution operators
\[
A_{DH}=\sum_{r=0}^6a_rP^r,\qquad B_F=I+P+P^3
\]
preserve the augmentation ideal because they are polynomials in P. On the k=1 character, their symbols are the DH7 Fourier coefficient \(\widehat a(1)\) and the Fano difference-set symbol \(b_1=1+\zeta+\zeta^3\), respectively. The exact cyclotomic audit checks
\[
\widehat a(1)^2=-7,\qquad b_1\overline{b_1}=2,
\]
and hence
\[
\boxed{|\lambda_1(A_{DH}B_F)|^2=14,\qquad
|\lambda_1(A_{DH}B_F)|=\sqrt{14}.}
\]
This is a genuine recovery of the spectral scale on the auxiliary C7 carrier embedded in B7. It is not a derivation of sqrt(14) from B4's intrinsic simplicial geometry: the cyclic representation is supplied by the B7 equator, not by B4.

## 5. Reproducibility

Run:

    python3 scripts/audits/b4_b7_c7_auxiliary.py

The standard-library audit checks P^7=I, stability and rank of the augmentation ideal, the determinant 7 of the restricted boundary, the exact embedding and boundary identity in B7, equivariance of the carrier inclusion, and the cyclotomic identity |lambda_1|^2=14.

## 6. Epistemic ledger

- **EXACT_CERTIFICATE:** rank-6 augmentation ideal; C7-stable action; equivariant two-term differential; determinant 7; embedding in B7 equator; exact boundary identity; exact DH7/Fano norm 14.
- **THEOREM (standard representation theory):** the rational augmentation ideal is the irreducible degree-6 cyclotomic representation and is the minimal rational carrier for a primitive seventh-root character.
- **OPEN:** a canonical C7-equivariant lift of the B4 subdivision map, or a construction deriving the auxiliary C7 representation from B4 rather than adjoining it at B7.
- **NOT CLAIMED:** a natural nontrivial C7-action on B4; an equivariant B4-to-B7 subdivision map; a new homology class from the k=1 mode; a Euclidean/Jessen/Q6 identification from sqrt(14).

## 7. Literature context

The construction uses standard integral representation theory of cyclic groups and the augmentation ideal of the regular representation. For the chain-level subdivision background, see Armstrong, *Basic Topology*, section 8.5, and Hatcher, *Algebraic Topology*, the discussion of subdivision and small chains. The finite DH7/Fano Fourier identity is independently documented in the DH7–Singer–Fano audit already associated with PR #1954; this note deliberately separates that Fourier identity from the simplicial transfer.
