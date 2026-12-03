# The coupled incidence structure I = (Z12, Z64, M, C4): first operator audit

**Status:** exact finite-dimensional results under the Rave Mandala / King Wen conventions recorded in `HUMAN_DESIGN_RAVEMANDALA_Q6_12SECTOR_BRIDGE.md`. This is a mathematical incidence model, not a physical law.

## 1. Definition as a C4-equivariant integer-lattice map

Let rows be zodiac-sector indices (s\in\mathbb Z_{12}), columns be Rave-Mandala Gate positions (i\in\mathbb Z_{64}), with Gate labels supplied by the fixed Mandala order. Let

\[
M_{s i}=8\,\operatorname{length}(S_s\cap I_i)\in\mathbb Z_{\ge0},
\]

so entries are overlap lengths in units of one eighth of a degree. This gives an integer matrix (M\in\operatorname{Mat}_{12\times64}(\mathbb Z)), hence a homomorphism of free abelian groups (M:\mathbb Z^{64}\to\mathbb Z^{12}).

Define permutation operators (P_{12}) and (P_{64}) by the cyclic shifts (s\mapsto s+3\pmod{12}) and (i\mapsto i+16\pmod{64}), respectively. The exact incidence identity is

\[
P_{12}M=MP_{64}.
\]

Equivalently, (M_{s+3,i+16}=M_{s,i}), with indices reduced modulo 12 and 64. Both permutations have order four and act freely. Thus (M) is an intertwiner for two permutation representations of (C_4).

The arithmetic factorization
\[
\mathbb Z_{12}\cong\mathbb Z_3\times\mathbb Z_4
\]
is a genuine Chinese-remainder isomorphism because 3 and 4 are coprime. For the Gate positions, do **not** write \(\mathbb Z_{64}\cong\mathbb Z_{16}\times\mathbb Z_4\): 16 and 4 are not coprime, and that direct-product group is not cyclic. What is valid is a decomposition of the \(C_4\)-set of Gate positions into 16 free orbits: write each index uniquely as \(i=b+16q\), with \(b\in\{0,\ldots,15\}\) and \(q\in\mathbb Z_4\). The generator \(i\mapsto i+16\) fixes \(b\) and increments \(q\). Thus the row index set is a \(C_4\)-set with 3 free orbits, and the column index set is a \(C_4\)-set with 16 free orbits. This is the precise coupled-action statement; only the 12-index decomposition uses the CRT group isomorphism. It does **not** identify these coordinates with physical states.

## 2. Exact matrix checks

For the stored integer matrix:

- dimensions: (12\times64);
- every row sum is 240, corresponding to 30 degrees;
- every column sum is 45, corresponding to (45/8=5.625) degrees;
- total sum is (12\cdot240=64\cdot45=2880) eighth-degree units, i.e. 360 degrees;
- exact rational rank is 12 (full row rank);
- the nonzero support of each row consists of 6 or 7 consecutive Gate positions, with pattern (6,6,7) repeated four times;
- the C4 intertwining identity holds entrywise.

Full row rank means that the twelve sector-observation functionals are linearly independent over \(\mathbb Q\). It does not by itself imply that (M:\mathbb Z^{64}\to\mathbb Z^{12}) is surjective over the integers. The Smith normal form and its invariant factors remain to be computed.

## 3. Sector Gram operator

The exact (12\times12) Gram matrix (G=MM^T) is

\[
G=\begin{pmatrix}
9902&464&0&0&0&0&0&0&0&0&0&434\\
464&10292&44&0&0&0&0&0&0&0&0&0\\
0&44&10322&434&0&0&0&0&0&0&0&0\\
0&0&434&9902&464&0&0&0&0&0&0&0\\
0&0&0&464&10292&44&0&0&0&0&0&0\\
0&0&0&0&44&10322&434&0&0&0&0&0\\
0&0&0&0&0&434&9902&464&0&0&0&0\\
0&0&0&0&0&0&464&10292&44&0&0&0\\
0&0&0&0&0&0&0&44&10322&434&0&0\\
0&0&0&0&0&0&0&0&434&9902&464&0\\
0&0&0&0&0&0&0&0&0&464&10292&44\\
434&0&0&0&0&0&0&0&0&0&44&10322
\end{pmatrix}.
\]

It is symmetric positive definite because (M) has full row rank. It is invariant under the same three-sector cyclic shift:
\[
P_{12}G P_{12}^{T}=G.
\]
Its sparsity is cyclic nearest-neighbour in sector order, with a repeating three-sector coefficient pattern. This gives a concrete finite operator induced by the incidence matrix, without assuming any fluid or electromagnetic interpretation.

The Gate-side Gram operator (K=M^TM\in\operatorname{Mat}_{64\times64}(\mathbb Z)) is positive semidefinite, has rank 12, and commutes with (P_{64}). Its 64-dimensional space therefore splits into four (C_4)-isotypic subspaces (over \(\mathbb C\), each of dimension 16); (K) preserves each subspace. This is a natural first spectral problem.

## 4. The Q6 adjacency obstruction and a controlled projection

Let (A_{Q_6}\) be the 64-by-64 adjacency matrix induced by the fixed King Wen six-bit encoding, expressed in Gate-position order. The same (P_{64}) is **not** a graph automorphism: 128 of the 192 Q6 edges map to Q6 edges, while 64 map to pairs at Hamming distance five. Consequently,
\[
[A_{Q_6},P_{64}]\ne0.
\]

Do not force this discrepancy away. A canonical C4-invariant comparison operator is the Reynolds average
\[
A_{C_4}=\frac14\sum_{k=0}^{3}P_{64}^{-k}A_{Q_6}P_{64}^{k}.
\]
It commutes with (P_{64}), and the residual
\[
R=A_{Q_6}-A_{C_4}
\]
measures the part of Q6 adjacency that is not C4-equivariant in the Mandala ordering. (A_{C_4}) is a weighted operator obtained by group averaging; it is not the original Q6 adjacency and must not be presented as such.

This separates two structures cleanly:
1. the exact C4-equivariant angular incidence operator (M);
2. the Q6 Hamming adjacency (A_{Q_6}), which breaks that C4 action in the chosen Gate ordering.

The key next calculation is the exact C4-isotypic block decomposition of (K=M^TM), (A_{C_4}), and (R), followed by comparison of their invariant subspaces and spectra.

## 5. Research questions, in priority order

1. Compute the Smith normal form of (M). Determine the integer image and cokernel, not only the rational rank.
2. Construct the four exact C4 Fourier projectors
   \[
   \Pi_j=\frac14\sum_{k=0}^{3}\mathrm i^{-jk}P_{64}^{k},\quad j=0,1,2,3,
   \]
   and block-diagonalize (K) and (A_{C_4}) on their images.
3. Compute (A_{C_4}) and (R) exactly; report their rational entries, ranks, Frobenius norms, spectra, and commutator norms.
4. Compare the eigenspaces of (K) with the C4 blocks and with the Q6 Hamming Laplacian (L_{Q_6}=6I-A_{Q_6}).
5. Only after these finite algebraic questions are resolved, define any candidate map from the 12-sector/64-Gate state to Aquarius observations or AFC control variables. No such physical map is established here.

## 6. Epistemic boundary

Established here: exact integer incidence matrix, exact C4 intertwining, full rational row rank, exact Gram operator, and the failure of the induced C4 permutation to preserve Q6 adjacency.

Not established: an automorphism of Q6, a physical (C_4) symmetry of the fluid, a controller, a reduction of Navier–Stokes, a relation to MHD forces, or a mechanism for reducing viscous power. The AFC proposal is a possible downstream application; it is not evidence for the incidence structure and should not determine its algebraic definitions.


## 7. Exact Smith form and C4 spectral audit (3 December 2026)

The integer Smith normal form of the checked-in matrix is

\[
\operatorname{SNF}(M)=
\operatorname{diag}(1,1,1,1,1,1,1,1,1,1,1,45).
\]

Thus the integer image has index 45 in \(\mathbb Z^{12}\), and
\[
\operatorname{coker}(M)\cong\mathbb Z/45\mathbb Z.
\]
In particular, \(M\) is surjective over \(\mathbb Q\) but **not** surjective as a map of integer lattices. The sole nontrivial invariant factor is 45. This resolves the first open arithmetic question and is stronger than the full-row-rank statement.

### Fourier blocks

Use the free-orbit coordinates \(s=b+3q\) (\(b=0,1,2\), \(q\in\mathbb Z_4\)) on sectors and \(i=b+16q\) (\(b=0,\ldots,15\)) on Gate positions. For \(j=0,1,2,3\), use the character \(q\mapsto\mathrm i^{jq}\). The sector space has four 3-dimensional character blocks; the Gate space has four 16-dimensional character blocks.

The four 3×3 blocks of \(G=MM^T\), whose eigenvalues are exactly the nonzero eigenvalues of the corresponding 16×16 blocks of \(K=M^TM\), are:

\[
G_0=\begin{pmatrix}9902&464&434\\464&10292&44\\434&44&10322\end{pmatrix},
\quad
G_1=\begin{pmatrix}9902&464&-434\mathrm i\\464&10292&44\\434\mathrm i&44&10322\end{pmatrix},
\]
\[
G_2=\begin{pmatrix}9902&464&-434\\464&10292&44\\-434&44&10322\end{pmatrix},
\quad G_3=\overline{G_1}.
\]

Their characteristic polynomials are:
\[
\chi_0(\lambda)=(\lambda-10800)(\lambda^2-19716\lambda+97015464),
\]
\[
\chi_1(\lambda)=\chi_3(\lambda)
=\lambda^3-30516\lambda^2+309948264\lambda-1047749290112,
\]
\[
\chi_2(\lambda)
=\lambda^3-30516\lambda^2+309948264\lambda-1047731569024.
\]
Each 16×16 Gate-side block of \(K\) has rank exactly 3; its remaining 13 eigenvalues are zero. The nonzero eigenvalues are the roots of the corresponding cubic above. Numerically, the three positive eigenvalues in blocks \(j=0,1,2,3\), respectively, are approximately:
- \(j=0\): 9452.16752225, 10263.83247775, 10800;
- \(j=1\): 9436.45951755, 10305.84044619, 10773.70003626;
- \(j=2\): 9421.63636018, 10351.72388064, 10742.63975918;
- \(j=3\): same as \(j=1\).

### Reynolds-averaged Q6 adjacency and residual

Construct \(A_{Q_6}\) in the checked-in King Wen bit convention and Gate-position order, and define
\[
A_{C_4}=\frac14\sum_{k=0}^3P^{-k}A_{Q_6}P^k,
\qquad R=A_{Q_6}-A_{C_4}.
\]
Exact rational arithmetic gives:
- \(\operatorname{rank}(A_{C_4})=52\), and \(\|A_{C_4}\|_F^2=320\), hence \(\|A_{C_4}\|_F=8\sqrt5\);
- \(\operatorname{rank}(R)=16\), and \(\|R\|_F^2=64\), hence \(\|R\|_F=8\);
- \(A_{C_4}\) commutes with \(P\), whereas \(R\) does not;
- \(\|[A_{Q_6},P]\|_F^2=256\), hence \(\|[A_{Q_6},P]\|_F=16\).

The exact spectrum of the 64×64 real symmetric Reynolds average is:
\[
\operatorname{spec}(A_{C_4})=
\{-6^{(1)},-4^{(2)},-2^{(23)},0^{(12)},2^{(23)},4^{(2)},6^{(1)}\},
\]
where exponents denote multiplicities. Its four 16-dimensional character-block spectra are:
- \(j=0\): \(-2\) (5), \(2\) (10), \(6\) (1);
- \(j=1\): \(-4\) (1), \(-2\) (4), \(0\) (6), \(2\) (4), \(4\) (1);
- \(j=2\): \(-6\) (1), \(-2\) (11), \(2\) (4);
- \(j=3\): same as \(j=1\).

The residual spectrum is
\[
\operatorname{spec}(R)=\{-2^{(8)},0^{(48)},2^{(8)}\}.
\]
The average and residual are therefore both nontrivial. The Reynolds projection does not simply preserve a small perturbation: it extracts a rank-52 invariant weighted operator and leaves a rank-16 symmetry-breaking residual. The residual is not itself C4-equivariant.

These results are finite exact linear algebra under the specified King Wen encoding. They do not identify \(A_{C_4}\) with a physical adjacency, a Laplacian, a transport operator, or a fluid-control generator. The Fourier spectra are algebraic descriptors of the chosen coupled incidence/Q6 construction only.

### Reproducibility and status

The SNF and matrix ranks are exact integer/rational calculations. The Fourier block matrices and characteristic polynomials are exact over \(\mathbb Q(\mathrm i)\); the displayed decimal roots are numerical approximations to those exact polynomials. The Reynolds average has entries in \(\frac14\mathbb Z\), and its reported ranks, Frobenius norms squared, and spectra are exact. No CI run is claimed in this update.


## 8. Exact comparison with the Q6 Hamming Laplacian

Let \(L_{Q_6}=6I-A_{Q_6}\). Its exact spectrum is \(2r\) with multiplicity \(\binom6r\), for \(r=0,\ldots,6\). The Walsh characters give an orthogonal eigenbasis. The rank-12 image of \(K=M^TM\) was compared with these seven eigenspaces using exact rational projectors.

The exact intersection dimensions are:
\[
\dim(\operatorname{im}K\cap E_{2r}(L_{Q_6}))=
\begin{cases}
1,&r=0,\\
0,&r=1,2,3,4,5,6.
\end{cases}
\]
Thus the only exact common Laplacian eigendirection is the constant mode. There is no nonzero vector in \(\operatorname{im}K\) that is a pure Q6 Laplacian eigenvector at any nonzero eigenvalue.

For additional quantitative comparison, let \(\Pi_K\) be the orthogonal projector onto \(\operatorname{im}K\), and \(\Pi_{2r}\) the orthogonal projector onto the Q6 Laplacian eigenspace with eigenvalue \(2r\). The exact overlap traces \(\operatorname{tr}(\Pi_K\Pi_{2r})\), which sum to \(\operatorname{rank}K=12\), are:
\[
\begin{array}{c|rrrrrrr}
2r&0&2&4&6&8&10&12\\ \hline
\operatorname{tr}(\Pi_K\Pi_{2r})
&1&
2.9466695913&
4.1457646917&
2.7801444375&
0.8392007901&
0.2731859712&
0.0150345182
\end{array}
\]
The non-integer traces for \(r>0\) indicate partial subspace overlap, not shared eigenvectors. They are sums of squared cosines of principal angles between the two subspaces.

The exact commutator checks are:
\[
\operatorname{rank}[K,A_{Q_6}]=22,
\qquad \|[K,A_{Q_6}]\|_F^2=4663021120,
\]
\[
\operatorname{rank}[K,A_{C_4}]=22,
\qquad \|[K,A_{C_4}]\|_F^2=4111929472.
\]
Since \([K,L_{Q_6}]=-[K,A_{Q_6}]\), the first commutator result also applies to the Hamming Laplacian. In particular, even after C4-averaging Q6 adjacency, the resulting invariant operator does not commute with the incidence Gram operator \(K\).

**Interpretation boundary:** the overlap calculation is a precise finite-dimensional comparison of subspaces. It does not show that the incidence Gram operator approximates the Q6 Laplacian, nor that its eigenspaces represent physical modes. The one shared constant mode is expected for a balanced incidence construction and is not, by itself, evidence of a physical correspondence.


## 9. A C4-equivariant state-space construction: observability and controllability

The incidence operator can now be used as an observation map in a finite-dimensional linear system. This is a mathematical test-bed, not yet a fluid or AFC model.

Let the state be \(x\in\mathbb R^{64}\), the input \(u\in\mathbb R^{12}\), and the output \(y\in\mathbb R^{12}\):
\[
\dot x=-H x+M^T u,\qquad y=Mx.
\]
Use the dimensionless positive semidefinite operators
\[
K_*=\frac{M^TM}{45^2},\qquad
L_{C_4}=6I-A_{C_4},
\]
and a positive C4-invariant diagonal orbit-rate operator
\[
D_{ii}=d_{i\bmod16},\qquad d_b=b+1,\quad b=0,\ldots,15.
\]
Then set
\[
H=K_*+L_{C_4}+D.
\]
The 16 rates are repeated over the four positions in each C4 orbit. This makes D commute with the +16 Gate shift. Since K_* and L_C4 are positive semidefinite and D is positive definite, H is positive definite. Therefore the unforced dynamics are strictly dissipative:
\[
\frac{d}{dt}\frac12\|x\|^2=-x^THx<0\quad(x\ne0).
\]
The generator is C4-equivariant, and M remains the C4-intertwining output map. With B=M^T, the input map is the transpose-dual incidence map.

### Exact observability certificate

The integer matrix
\[
\widehat H=4050H
=2M^TM+4050L_{C_4}+4050D
\]
has integer entries. The observability matrix is
\[
\mathcal O=(M^T,(MH)^T,(MH^2)^T,\ldots)^T.
\]
Multiplying H by the nonzero scalar 4050 does not change its observability rank. A modular Gaussian-elimination certificate over \(\mathbb F_{101}\), using the first six block rows \(M,M\widehat H,\ldots,M\widehat H^5\), gives the cumulative ranks
\[
12,24,36,48,60,64.
\]
The final rank is full. Since \(\widehat H\) and M are integer matrices, a 64×64 minor nonzero modulo 101 is also a nonzero integer minor; hence
\[
\boxed{\operatorname{rank}_{\mathbb Q}\mathcal O=64.}
\]
Thus every state coordinate is observable from the 12 outputs over a finite observation horizon for this specified generator.

Because H is symmetric, the controllability matrix for input B=M^T is the transpose of the observability matrix. Therefore
\[
\boxed{\operatorname{rank}_{\mathbb Q}\mathcal C(H,M^T)=64.}
\]
The same construction is both controllable and observable as a finite-dimensional linear system.

### Why the orbit-rate term matters

**Correction and restoration (3 December 2026, second pass):** the earlier claim that the unaugmented choice \(H_0=K_*+L_{C_4}\) has exact rational Krylov rank 34 is **restored as correct**. An intermediate "correction" asserting modular ranks \(12,24,33,37,37,37\) and rational rank \(\ge37\) was itself erroneous: the uniform-rate profile \(d_b=1\) adds only the scalar \(I\) to \(H_0\), so its observability row space is identical to that of \(H_0\), and the correct modular profile is \(12,23,30,34,34,\ldots\). Exact rational computation settles the baseline:

- \(\operatorname{rank}_{\mathbb Q}\) of the stacked block rows \(M,MH_0,MH_0^2,MH_0^3\) is **34**;
- adding the block \(MH_0^4\) leaves the rank at **34**, so the 34-dimensional Krylov row space is \(H_0\)-invariant and no later block can increase it;
- therefore \(\operatorname{rank}_{\mathbb Q}\mathcal O(H_0,M)=\operatorname{rank}_{\mathbb Q}\mathcal O(H_{\mathrm{uniform}},M)=34\) exactly.

The positive C4-invariant D term in the exhibited model does yield full rank 64. The lesson recorded here is that a modular rank profile must be recomputed from the shipped script before being quoted; two successive hand-reported profiles (34, then 37) disagreed with the executable certificate.
For the unaugmented choice \(H_0=K_*+L_{C_4}\), exact rational Krylov-rank calculations stabilize at 34 (the rank is 34 after adding powers through \(H_0^6\), with no increase at the next step). That version leaves a 30-dimensional unobservable/uncontrollable subspace. The positive C4-invariant D term with rates \(1,2,\ldots,16\) removes this degeneracy in the exhibited model.
**Correction (3 December 2026):** the earlier statement that the unaugmented choice \\(H_0=K_*+L_{C_4}\\) has exact rational Krylov rank 34 is withdrawn. An independent reconstruction gives cumulative ranks \\(12,24,33,37,37,37\\) modulo 101 for \\(M,M\\widehat H_0,\\ldots,M\\widehat H_0^5\\), where \\(\\widehat H_0=4050H_0\\). In particular, rational rank 34 is impossible, because reduction modulo a prime cannot increase the rank of an integer matrix. The certified conclusion at present is only \\(\\operatorname{rank}_{\\mathbb Q}\\mathcal O(H_0,M)\\ge37\\); the exact rational rank and invariant Krylov closure must be recomputed before assigning a hidden-subspace dimension. The positive C4-invariant D term in the exhibited model does yield full rank 64.

The rate profile is an explicit symmetry-preserving heterogeneity, **not a result derived from the Rave Mandala, the 12-sector incidence, or a physical vessel**. Its numerical values are an existence witness chosen to establish that a C4-equivariant 64-state system with 12 incidence outputs can be made fully controllable and observable. To use it physically, the 16 orbit rates must be independently motivated, measured, or estimated; the model must also be compared with alternative profiles and subjected to parameter sensitivity tests.

### Reproducibility

The modular certificate is implemented in
research/audits/audit_human_design_c4_state_space.py.
It reads the checked-in incidence CSV and the King Wen convention from the existing audit script, constructs the Reynolds average and the integer-scaled generator, and asserts the exact rank profile modulo 101. No physical AFC parameters, fluid velocity fields, or experimental observations enter this calculation.


## 10. Two-valued C4-orbit-rate witness and corrected baseline screen

The 16 distinct positive rates in the first existence witness are not necessary. A second C4-invariant diagonal operator uses only two positive values:
\[
(d_0,\ldots,d_{15})=(1,2,2,2,1,2,2,1,2,1,1,1,1,2,2,1),
\]
i.e. rate 2 on the eight C4 orbits \(\{1,2,3,5,6,8,13,14\}\) and rate 1 on the other eight; each value is repeated at the four Gate positions in its orbit. With the same \(K_*\), \(L_{C_4}\), input/output maps and integer scaling as above, the cumulative observability ranks over \(\mathbb F_{101}\) are
\[
12,24,36,48,60,64.
\]
This is a full-rank modular certificate and therefore proves rational observability and, by symmetry of \(H\), rational controllability. It establishes that **two distinct positive rate values suffice**.

**Verification note (3 December 2026, second pass):** an earlier version of this section exhibited the pattern \((1,2,2,1,2,2,1,2,1,2,2,1,1,2,1,2)\) (nine orbits at rate 2). Recomputing with the shipped audit script shows that pattern reaches only rank **63** modulo 101 — it is not a certificate and has been replaced by the pattern above. The corrected uniform-rate screen gives ranks \(12,23,30,34,34,\ldots\), identical to the unaugmented \(D=0\) baseline, whose exact rational observability rank is **34** (proof in §9). It does not establish that eight exceptional orbits are minimal: every single-orbit deletion from the exhibited pattern drops the modular rank to 60–63, and a random sample of 300 subsets of size 4–7 found no rank-64 certificate, but neither fact is a minimality proof. Nor is the pattern canonical or physically motivated.

A canonical construction of \(D\) from \((M,K,C_4)\), an exact minimality proof, and any fluid or AFC identification remain open.
(d_0,\ldots,d_{15})=(1,2,2,1,2,2,1,2,1,2,2,1,1,2,1,2).
\]
Thus there are nine C4 orbits with rate 2 and seven with rate 1; each value is repeated at the four Gate positions in its orbit. With the same \(K_*\), \(L_{C_4}\), input/output maps and integer scaling as above, the cumulative observability ranks over \(\mathbb F_{101}\) are
\[
12,24,36,48,60,64.
\]
This is a full-rank modular certificate and therefore proves rational observability and, by symmetry of \(H\), rational controllability. It establishes that **two distinct positive rate values suffice**. It does not establish that nine exceptional orbits are minimal, nor that this binary pattern is canonical or physically motivated.

For comparison, a uniform positive rate profile \(d_b=1\) gives modular cumulative ranks \(12,24,33,37,37,37\). This is consistent with the scalar identity shift failing to remove the degeneracy; it also exposes the erroneous rank-34 statement corrected in Section 9. The modular rank 37 is a rigorous lower bound on the rational rank, not by itself an exact rational-rank calculation.

A search for a minimal support pattern, exact rational baseline rank, and a canonical construction of \(D\) from \((M,K,C_4)\) remains open. No fluid or AFC identification is implied.
