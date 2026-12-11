# T245 — Mathematical formalization of the archived anisotropic triplets

**Epistemic status.** The definitions and equivariance identities below are exact. The finite-group order and archive-array stabilizer statements are covered by the companion exact audit. The four directed transporter sets remain OPEN until their exact replay report is generated. No physical PSU/Anti-Twin conclusion is presumed.

## 1. Exact data and scalar field

Let \(\mathbb D=\mathbb Z[1/2]\subset\mathbb Q\) be the dyadic rationals. Each finite IEEE-754 binary64 entry is an exact element of \(\mathbb D\). Interpreting an archived binary64 array as a dyadic matrix certifies the stored array, not an unknown symbolic procedure that may have produced it.

The archive matrices have dimensions
\[
J_A,J_B\in\mathbb D^{188\times3},\quad K_0\in\mathbb D^{188\times188},
\quad Q_t\in\mathbb D^{192\times188},\quad X\in\mathbb D^{64\times3}.
\]
The Q6 adjacency matrix is \(Adj\in\{0,1\}^{64\times64}\), and its edge list has 192 oriented rows \(e=(i_e,j_e)\).

Define nodal frames and their column spaces by
\[
Z_s=Q_tJ_s\in\mathbb D^{192\times3},\qquad
V_s=\operatorname{col}_{\mathbb Q}(Z_s),\quad s\in\{A,B\}.
\]
Rows are vertex-major: row \(3i+c\) is coordinate \(c\) at vertex \(i\). A frame is a basis of its column space exactly when its rational rank is three.

## 2. Nodal and edge-cochain spaces

The nodal displacement space is
\[
\mathcal N=\bigoplus_{i=0}^{63}\mathbb Q^3\cong\mathbb Q^{192},
\]
and the oriented edge-cochain space is
\[
\mathcal C^1(Q_6;\mathbb Q)\cong\mathbb Q^{192}.
\]
For an oriented edge \(e=(i,j)\), define the midpoint/edge-contraction map
\[
B_1:\mathcal N\to\mathcal C^1(Q_6;\mathbb Q),\qquad
(B_1u)_e=\frac12(u_i+u_j)\cdot(x_j-x_i).
\tag{2.1}
\]
Its matrix is \(192\times192\), with nonzero entries
\[
(B_1)_{e,3i+c}=(B_1)_{e,3j+c}
=\frac12(x_{j,c}-x_{i,c}),\quad c=1,2,3.
\tag{2.2}
\]
Set
\[
Y_s=B_1Z_s,\qquad W_s=\operatorname{col}_{\mathbb Q}(Y_s).
\tag{2.3}
\]
The map \(B_1\) is not assumed injective on all of \(\mathcal N\), so nodal and edge transporter questions must be distinguished.

## 3. The finite group and its two representations

Let \(\mathcal O\) be the 48 signed permutation matrices in dimension three. A matrix \(S\in\mathcal O\) induces a permutation \(p_S\) of the 64 archived points if
\[
Sx_i=x_{p_S(i)}\quad\text{for all }i.
\]
Retain those preserving Q6 adjacency:
\[
G=\{(S,p_S):Adj_{p_S(i),p_S(j)}=Adj_{i,j}\text{ for all }i,j\}.
\tag{3.1}
\]
The archive audit checks 48 point-set-preserving transformations and exactly 16 adjacency-preserving elements, with
\[
G\cong D_8\times C_2.
\]
A concrete set of spatial generators is
\[
r=\begin{pmatrix}-1&0&0\\0&0&1\\0&-1&0\end{pmatrix},\quad
s=\operatorname{diag}(-1,-1,1),\quad z=-I_3,
\]
satisfying
\[
r^4=s^2=z^2=1,\quad srs=r^{-1},\quad [z,r]=[z,s]=1,\quad
z\notin\langle r,s\rangle.
\tag{3.2}
\]
Thus the subgroup has order 16 and index 3 in the signed-permutation group; it is not asserted to be normal in that ambient group.

For \(g=(S,p)\), the nodal representation \(D_g\) is
\[
(D_gu)_{p(i)}=Su_i,\qquad
(D_g)_{3p(i)+a,3i+b}=S_{ab}.
\tag{3.3}
\]
It is a \(192\times192\) signed-permutation block matrix.

For an oriented edge \(e=(i,j)\), let \(q_g(e)\) be the index of the image unoriented edge and let \(\epsilon_g(e)=+1\) or \(-1\) according as the stored orientation agrees or disagrees with \((p(i),p(j))\). The edge representation is
\[
(T_g\alpha)_{q_g(e)}=\epsilon_g(e)\alpha_e.
\tag{3.4}
\]
The orientation sign is essential: \(T_g\) is a signed, not unsigned, edge permutation.

Since \(S\) is orthogonal and \(x_{p(i)}=Sx_i\), direct substitution into (2.1) gives
\[
\boxed{B_1D_g=T_gB_1\quad\text{for every }g\in G.}
\tag{3.5}
\]
This is the exact intertwining identity connecting the nodal and edge-cochain representations.

## 4. Stabilizers versus transporters

For a \(G\)-space \(U\),
\[
\operatorname{Stab}_G(U)=\{g:\rho(g)U=U\},\qquad
\operatorname{Trans}_G(U_A,U_B)=\{g:\rho(g)U_A=U_B\}.
\tag{4.1}
\]
A stabilizer is a subgroup; a transporter is either empty or a coset of a stabilizer. Trivial stabilizers of \(U_A\) and \(U_B\) do not decide whether a transporter exists.

For full-column-rank frames \(F_A,F_B\in\mathbb Q^{m\times3}\),
\[
\rho(g)\operatorname{col}(F_A)=\operatorname{col}(F_B)
\iff
\exists!\ R_g\in GL_3(\mathbb Q):\quad \rho(g)F_A=F_BR_g.
\tag{4.2}
\]
The matrix \(R_g\) is unique because \(F_B\) is injective as a map from \(\mathbb Q^3\). The four exact finite problems are
\[
\begin{array}{ll}
D_gZ_A=Z_BR_g^{(n)} &(n:A\to B),\\
D_gZ_B=Z_AR_g^{(n)} &(n:B\to A),\\
T_gY_A=Y_BR_g^{(e)} &(e:A\to B),\\
T_gY_B=Y_AR_g^{(e)} &(e:B\to A).
\end{array}
\tag{4.3}
\]
For each of the 16 group elements, determine \(R_g\) from an exact nonsingular three-row minor of the target frame and then check the entire residual matrix is zero. A floating-point least-squares residual is not an exact certificate.

By (3.5), a nodal transporter implies the corresponding edge transporter:
\[
D_gZ_A=Z_BR\ \Longrightarrow\ T_gY_A=Y_BR.
\tag{4.4}
\]
The converse requires injectivity of \(B_1\) on the relevant subspace and is not assumed. This is why the edge test remains an independent audit.

## 5. Exact arithmetic on stored binary64 matrices

Every finite binary64 entry has an exact ratio \(m/2^k\). For a finite matrix choose a common denominator:
\[
M=2^{-k_M}\widehat M,\qquad \widehat M\in\mathbb Z^{a\times b}.
\tag{5.1}
\]
Consequently
\[
Z_s=Q_tJ_s
=2^{-(k_Q+k_J)}\widehat Q\,\widehat J_s.
\tag{5.2}
\]
The common nonzero scalar does not alter the column space, so ranks and transporter identities can be checked using exact integer matrices. The same applies to \(B_1Z_s\); the factor \(1/2\) in (2.1) is retained in the mathematical definition even if a common scalar is suppressed in a subspace-only calculation.

The archive certificate should record exact ranks, nonzero pivot minors, exact successful coefficient matrices \(R_g\), and for each failed transporter a nonzero rational entry of the full residual.

## 6. The actual anisotropy tensors

The archived quadratic form \(K_0\) induces
\[
H_A=J_A^TK_0J_A,\qquad H_B=J_B^TK_0J_B.
\tag{6.1}
\]
If stored asymmetry is present, the quadratic form depends only on the symmetric part:
\[
H_s^{sym}=\frac12(H_s+H_s^T).
\]
Separate its isotropic and traceless parts:
\[
\mu_s=\frac13\operatorname{tr}(H_s^{sym}),\qquad
\mathsf A_s=H_s^{sym}-\mu_sI_3,\qquad \operatorname{tr}\mathsf A_s=0.
\tag{6.2}
\]
The two scalar invariants
\[
I_{2,s}=\operatorname{tr}(\mathsf A_s^2),\qquad
I_{3,s}=\det(\mathsf A_s)
\tag{6.3}
\]
give the characteristic polynomial
\[
\chi_{\mathsf A_s}(\lambda)
=\lambda^3-\frac12I_{2,s}\lambda-I_{3,s}.
\tag{6.4}
\]
These invariants describe anisotropy without choosing principal axes. They can be computed exactly over \(\mathbb Q\) from the dyadic entries; floating-point eigenvalues are secondary summaries.

The cross-energy block is an independent datum:
\[
C_{AB}^{(K_0)}=J_A^TK_0J_B\in\mathbb D^{3\times3}.
\tag{6.5}
\]
It is not generally symmetric. If \(K_0\) is symmetric, the reverse block is its transpose. Separate spectra of \(H_A,H_B\) do not determine this coupling.

These tensors describe the archived seed frames relative to \(K_0\). They are not automatically identical to the abstract six-bit sign tensors.

## 7. The six-bit tensor model and the required bridge

For a six-bit word \(b=(A_1A_2A_3B_1B_2B_3)\), put
\[
a=2(A_1,A_2,A_3)^T-\mathbf1,\quad
c=2(B_1,B_2,B_3)^T-\mathbf1,
\]
and define
\[
D_A(b)=aa^T-I_3,\quad D_B(b)=cc^T-I_3,\quad C(b)=ac^T.
\tag{7.1}
\]
Let
\[
P=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix},\quad P^2=I_3.
\]
For reversal \(\iota(b_1,\ldots,b_6)=(b_6,\ldots,b_1)\), direct substitution yields
\[
D_A(\iota b)=PD_B(b)P^T,\quad
D_B(\iota b)=PD_A(b)P^T,\quad
C(\iota b)=PC(b)^TP^T.
\tag{7.2}
\]
These are exact identities of the abstract combinatorial sign-tensor model only.

To identify reversal with an archived symmetry, one must construct a specified representation bridge \(\Phi:W_{hex}\to W_{arch}\) and an element \(g_\iota\in G\) satisfying
\[
\Phi\,\rho_{hex}(\iota)=\rho_{arch}(g_\iota)\,\Phi.
\tag{7.3}
\]
Equal tensor dimensions or similar numerical invariants do not supply such a map. A nonempty archive transporter proves a finite group-theoretic relation between the actual triplet subspaces; it does not alone prove a continuum or physical PSU/Anti-Twin theorem.

## 8. Status ledger

| Claim | Status |
|---|---|
| Fibonacci counts and the 21-word encoding | EXACT_CERTIFICATE |
| Three reversal-fixed words and 12 reversal orbits | EXACT_CERTIFICATE |
| Six-bit tensor reversal identities (7.2) | EXACT_CERTIFICATE |
| Archived group \(G\cong D_8\times C_2\), order 16 | EXACT_CERTIFICATE for the stored configuration |
| Trivial stabilizers of the six archived frames | EXACT_CERTIFICATE for stored dyadic arrays |
| Four directed transporter sets and exact \(R_g\) matrices | OPEN until replay report is emitted |
| Identification with physical PSU/Anti-Twin symmetry | OPEN; requires (7.3) and further physical dynamics |

No transporter count, exact Gram entry, or new spectral value is asserted here without the corresponding replay output.

## 9. Repository implementation

The executable calculation is in scripts/audit_t245_fibonacci_q6_triplets.py. The base group, nodal lift, oriented edge lift, and dyadic conversion are in scripts/audits/rgs_q6_oh16_stabilizer_classification.py. The manual GitHub Actions workflow t245-archive-matrix-replay.yml verifies the two archive SHA-256 identities before evaluating (4.3) and (6.1)–(6.5).

The archives are source data used to instantiate the matrices, not the mathematical result. The formal definitions, exact algorithms, theorem statements, and certificates belong in the repository. Raw source bundles may remain controlled research data as long as provenance and hashes are recorded.
