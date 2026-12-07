# T173 — Q6 vertex-sector spectral theorem and antipodal intertwining

**Status:** the vertex-pencil sector formulas, the scalarity of both mass and stiffness on each Hamming sector, the exact rational certificate, and the vertex–edge antipodal intertwining are **PROVED / EXACT** under the stated FEEC refinement hypotheses (numerical certificates in exact rational arithmetic; see §6). The uniformity of the signed-antipode parity on each *full* edge eigenspace is **NUMERICALLY VERIFIED** at refinement \(n=1\). Physical identification of the sectors with material modes, continuum limits, and any chirality interpretation remain **OPEN**.

**Scope warning:** this record concerns the finite two-skeleton FEEC pencil of the bare Q6 graph at refinement \\(n=1\\). It does not claim that the eigenvalues \\(\\mu(k)\\) are phonon frequencies or that the sectors are irreducible representations of a physical symmetry group. The earlier \\(\\mathrm{eigsh}(k=6)\\) basis alone did not define an operator-selected \\(3+3\\) grading. T178 now identifies 20 exact triple-flip involutions (10 complementary partitions) that split the full six-dimensional \\(12/7\\) eigenspace as \\(3+3\\); these choices are symmetry-related and are not yet identified with physical left/right chirality.

## 1. Setting and notation

Let \(Q_6=(\mathbb Z_2)^6\) with its cubical two-skeleton: \(64\) vertices, \(192\) edges (six coordinate-flip directions), \(240\) square faces. At refinement \(n=1\) the FEEC complex of [the Q6 singular refinement audit](../scripts/audit_q6_singular_feec_refinement.py) supplies:

- vertex mass matrix \(M_0\in\mathbb R^{64\times64}\), edge mass matrix \(M_1\in\mathbb R^{192\times192}\) (both SPD, assembled by [assemble_l2_masses](../scripts/audit_q6_feec_mass_isometry.py));
- coboundary \(d_0:\mathbb R^{64}\to\mathbb R^{192}\), \(d_1:\mathbb R^{192}\to\mathbb R^{240}\);
- vertex pencil
  \[
  L_0=d_0^{T}M_1d_0,\qquad
  \text{generalized problem } L_0\varphi=\mu M_0\varphi .
  \]

The vertex function space decomposes into Hamming-degree sectors
\[
V_k=\operatorname{span}\{\chi_T:\ |T|=k\},\qquad \dim V_k=\binom{6}{k},
\qquad k=0,\dots,6,
\]
where \(\chi_T(x)=\prod_{i\in T}(-1)^{x_i}\) are the Walsh characters of \((\mathbb Z_2)^6\). This is the degree grading of the Hamming association scheme.

**Mass-matrix convention (do not confuse).** The \(M_0,M_1,M_2\) of this record are the *stratified* L² masses assembled by [assemble_l2_masses](../scripts/audit_q6_feec_mass_isometry.py): each square face contributes its local Q1/Nédélec/constant Gram matrix, shared trace DOFs are identified globally, and the metric is the intrinsic Euclidean metric on each square stratum scaled by \(h=1/n\). They are **not** the flat-unit-6-cube Whitney Gram matrices \(G^{\otimes6}\) (0-forms) and \(\operatorname{diag}(G^{\otimes5})\) (1-forms) with \(G=\bigl(\begin{smallmatrix}1/3&1/6\\1/6&1/3\end{smallmatrix}\bigr)\) used in the companion repository `rgs-qlg-quaternion-bridge` (`src/q6_whitney_hodge.py`). Numerically the two differ already on the constant vector: \(G^{\otimes6}\mathbf 1=\tfrac1{64}\mathbf 1\), while the stratified \(M_0\) gives Rayleigh quotient \(m_0(0)=135/36=15\cdot\tfrac{4}{36}\) (15 faces per vertex). Any formula imported from the flat-cube construction must be re-derived for the stratified masses before use here.

## 2. Vertex-sector theorem (exact)

**Theorem (vertex pencil scalarity).** *On each sector \(V_k\), both \(M_0\) and \(L_0\) act as scalars:*
\[
M_0\big|_{V_k}=m_0(k)\,I,\qquad
L_0\big|_{V_k}=\ell_0(k)\,I,
\]
*with*
\[
m_0(k)=\frac{2(8-k)^2+7}{36},\qquad
\ell_0(k)=\frac{k(17-2k)}{3},\qquad
\mu(k)=\frac{\ell_0(k)}{m_0(k)}
      =\frac{12k(17-2k)}{2(8-k)^2+7}.
\]

In particular \(\mu(1)=12/7\), \(\mu(2)=24/13\), \(\mu(3)=132/19\), \(\mu(4)=144/13\), \(\mu(5)=84/5\), \(\mu(6)=24\), and \(\mu(0)=0\).

**Proof status.** Two independent certificates exist:

1. *Structural proof (association scheme).* Let \(A\) be the adjacency matrix of the Q6 graph (Hamming graph \(H(6,2)\)); \(A\) acts as \(\lambda_k=6-2k\) on \(V_k\). Direct assembly gives the **exact matrix identities**
   \[
   M_0=\frac{A^2+20A+114\,I}{72},\qquad
   L_0=\frac{-A^2-5A+66\,I}{6},
   \]
   **proved exactly in rational arithmetic** (entrywise \(\mathrm{Fraction}\) comparison, max defect \(0\)). Both matrices are polynomials in \(A\), hence belong to the Bose–Mesner algebra of the Hamming scheme and are scalar on every \(V_k\); substituting \(\lambda_k=6-2k\) reproduces \(m_0(k)\) and \(\ell_0(k)\) above. The sector scalarity is therefore *structural*, not accidental. (Both matrices couple only vertices at Hamming distance \(\le2\), i.e. vertices sharing a square face — consistent with the face-wise assembly.)
2. *Exact rational certificate.* [audit_q6_sector_exact_certification.py](../scripts/audit_q6_sector_exact_certification.py) verifies, in \(\mathrm{Fraction}\) arithmetic, zero Rayleigh-quotient variance on each sector and the closed forms at all seven sectors. The six tests in [test_q6_spectral_sectors.py](../tests/test_q6_spectral_sectors.py) pass. The certificate covers refinement \(n=1\); the adjacency-polynomial form suggests a structural route to \(n>1\) (**OPEN**: determine whether the refined masses remain low-degree polynomials in a refined adjacency operator).

## 3. Edge-spectrum consequences (numerically verified)

The edge pencil is the Hodge operator
\[
A_1=d_0M_0^{-1}L_0M_0^{-1}d_0^{T}M_1+d_1^{T}M_2d_1 ,
\]
with eigenproblem \(A_1\psi=\lambda M_1\psi\). Numerical diagonalization at \(n=1\) ([audit_q6_spectral_sectors.py](../scripts/audit_q6_spectral_sectors.py)) gives the following low clusters:

| sector \(k\) | \(\dim V_k\) | \(\mu(k)\) | edge cluster \(\lambda\) | dim | sector type |
|---|---|---|---|---|---|
| 1 | 6 | \(12/7\approx1.714\) | \(12/7\) | 6 | pure gradient \(d_0V_1\) |
| 2 | 15 | \(312/79\approx3.949\) | \(312/79\) | 15 | pure gradient \(d_0V_2\) |
| 3 | 20 | \(132/19\approx6.947\) | \(132/19\) | 20 | pure gradient \(d_0V_3\) |
| 4 | 15 | \(144/13\approx11.077\) | \(144/13\) | 15 | pure gradient \(d_0V_4\) |
| 5 | 6 | \(84/5=16.8\) | \(84/5\) | 6 | pure gradient \(d_0V_5\) |
| 6 | 1 | \(24\) | \(24\) | 1 | pure gradient \(d_0V_6\) |
| — | — | — | \(24/13\approx1.846\) | 15 | pure curl (coexact) |

The multiplicity correction is essential: the \(\lambda=12/7\) eigenspace has dimension \(6\) and lies entirely in \(\operatorname{im}d_0\); the \(\lambda=24/13\) eigenspace has dimension \(15\) and lies entirely in the coexact sector. There is no residual exact/coexact mixing. No canonical \(3+3\) split is selected by H1 or the antipode alone; see T178 for the non-unique triple-flip grading candidates.

**\(\sqrt5\) mechanism (exact).** For *every* unit vector \(\psi\) in the \(\lambda=12/7\) edge eigenspace,
\[
\bigl\|d_0^{T}M_1\psi\bigr\|^2=\ell_0(1)=5,
\]
independently of the basis chosen inside the eigenspace. The earlier proposed explanation through \(M_1\)-levels \(5/6\) and \(7/6\) is **falsified**: the eigenspace projects with weight \(\sim1\) onto the \(M_1\)-level \(5/2\) and \(\sim10^{-30}\) onto level \(7/6\). The integer \(5\) is the constant term structure of \(\ell_0(1)=1\cdot(17-2)/3=5\), not a spectral coincidence of the mass matrix.

## 4. Antipodal intertwining

Let \(P_v\) be the vertex antipode pullback \((P_vf)(x)=f(1-x)\) and let \(A_1=-P\) be the *signed* edge antipode induced on 1-cochains ([q6_edge_antipode.py](../scripts/q6_edge_antipode.py)): the bit-complement reverses the order of every canonical edge key, so the induced permutation carries sign \(-1\) on all \(192\) edges.

**Theorem (intertwining, exact).**
\[
d_0\,P_v \;=\; A_1\,d_0 \qquad\text{(residual }0.0\text{ in floating point).}
\]

**Corollary (grading transport).** The vertex antipode acts as the scalar \((-1)^k\) on \(V_k\) (since \(\chi_T(1-x)=(-1)^{|T|}\chi_T(x)\)), and the signed edge antipode acts as \((-1)^k\) on the edge eigenspace with eigenvalue \(\mu(k)\), for every \(k=1,\dots,6\) — verified cluster-by-cluster by [audit_q6_antipodal_intertwining.py](../scripts/audit_q6_antipodal_intertwining.py) (`all_gradings_match=true`). Thus the \(\mathbb Z_2\) grading \((-1)^k\) is transported by the discrete gradient from vertex sectors to edge eigenspaces.

**What this is not.** The vertex Hamming-parity operator \(G_v=SZ^{\otimes6}=\operatorname{diag}((-1)^{|x|})\) is *not* a pencil symmetry: it maps \(V_k\to V_{6-k}\) (the spectral mirror \(k\leftrightarrow 6-k\) of the combinatorial Laplacian, \(\lambda\mapsto12-\lambda\)). Its naive edge lift "tail parity" \(\operatorname{diag}((-1)^{|\mathrm{tail}(e)|})\) fails \(M_1\)-isometry by \(\approx0.33\); no canonical edge lift of \(G_v\) is currently known (**OPEN**). The unitary part of the antiunitary mirror \(\Theta_6=(i\sigma_2K)^{\otimes6}\) satisfies \(M_6=G_vP_v\) exactly, so its would-be edge analog decomposes as (mirror)\(\times\)(grading); the mirror factor has no established edge realization.

## 5. Negative results and falsified hypotheses

- **Cube automorphisms do not preserve the splitting.** The \(Q_6\) automorphism group commutes with the Hodge operator but leaks \(|\mathrm{leak}|_F\approx1.0\)–\(1.2\) of \(|GX|_F=1.6\) out of the low eigenspaces. The only certified edge symmetry of the pencil is the \(\mathbb Z_2\) antipode \(A_1=-P\).
- **The \(M_1\)-chain explanation of \(\sqrt5\) is numerology** (§3).
- **The original eigsh-selected \\(3+3\\) was basis-dependent;** T178 supplies operator-defined triple-flip candidates, but no unique partition is selected.
- **Chirality intertwiner \(W\Gamma_{Q6}W^{-1}=C_{RL}\):** no such transport is constructed here. The grading \(P_{\mathrm{signed}}\) is uniform \(-1\) on the whole \(12/7\) space and does not itself split it. T178 constructs a family of triple-flip involutions with \(3+3\) restrictions, but no preferred member or Lorentzian left/right identification is established (**OPEN**).

## 6. Certificate and reproduction

| artifact | role |
|---|---|
| [scripts/audit_q6_spectral_sectors.py](../scripts/audit_q6_spectral_sectors.py) | numerical eigensystem, cluster table, parity traces, \(M_1\)-projection diagnostics |
| [scripts/audit_q6_sector_exact_certification.py](../scripts/audit_q6_sector_exact_certification.py) | exact \(\mathrm{Fraction}\) certificate of §2 |
| [scripts/audit_q6_antipodal_intertwining.py](../scripts/audit_q6_antipodal_intertwining.py) | exact intertwining + grading matching + negative tests of §4–§5 |
| [scripts/q6_edge_antipode.py](../scripts/q6_edge_antipode.py) | shared signed-antipode helper |
| [tests/test_q6_spectral_sectors.py](../tests/test_q6_spectral_sectors.py) | 6 regression tests (exact + numerical) |

Run: `python3 -m pytest tests/test_q6_spectral_sectors.py -x -q` and `python3 scripts/audit_q6_antipodal_intertwining.py`.

## 7. Open obligations

1. Extend the exact certificate to refinement \(n>1\) or prove sector scalarity structurally (representation-theoretic argument on the Hamming scheme).
2. Construct the edge realization of the mirror factor \(G_v\) (sector exchange \(\mu(k)\leftrightarrow\mu(6-k)\)) or prove its non-existence as a pencil symmetry.
3. Identify whether any operator on the \(12/7\) eigenspace yields a genuine \(3+3\) chiral splitting compatible with the Lorentzian \(C_{RL}=\gamma^5\otimes\tau_3\) structure of [T169](T169-q6-lorentzian-sl2c-cartan-links.md).
4. Promote the numerical cluster-parity uniformity to an exact certificate.
