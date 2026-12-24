# Q6 discrete torsion: exact global square-face audit

**Status: EXACT_CERTIFICATE** for the finite integer calculations.
**Status: OPEN** for identifying the construction with a geometric Cartan coframe,
for sheaf curvature, and for physical interpretation.

## 1. Cellulation and orientations

Let the vertices of the 6-cube be \(x\in\{0,1\}^6\), encoded by integers
\(0\le x<64\). Its 2-skeleton has 64 vertices, 192 positively oriented edges,
and 240 square faces. An edge \((x,i)\) is present when \(x_i=0\), and is
oriented from \(x\) to \(x+e_i\).

A square is indexed by \(x\) and \(i<j\), with \(x_i=x_j=0\). Its oriented
boundary is
\[
e_i(x)+e_j(x+e_i)-e_i(x+e_j)-e_j(x).
\]

## 2. Explicit global cochain

For each pair \(i<j\), set
\[
A_{ij}=(i+1,j+1)\in\mathbb Z^2.
\]
Define an edge cochain \(\theta\in C^1(Q_6^{(2)};\mathbb Z^2)\) by
\[
\theta_i(x)=\sum_{j>i}x_j A_{ij}.
\]
This assigns a vector to each of the 192 oriented edges.

For the square \((x;i,j)\), its cellular coboundary is
\[
\begin{aligned}
(d\theta)(x;i,j)
 &=\theta_i(x)+\theta_j(x+e_i)
   -\theta_i(x+e_j)-\theta_j(x)\\
 &=-A_{ij}=(-i-1,-j-1).
\end{aligned}
\]
Thus every one of the 240 square faces has nonzero Burgers vector. There are
16 faces for each of the 15 coordinate pairs, and exactly 15 distinct
Burgers vectors.

## 3. Positive test weights

For a transparent positive weighting of the 64 vertices, use
\[
q(x)=F_{\operatorname{wt}(x)+2},
\]
where \(F_k\) is the Fibonacci sequence and \(\operatorname{wt}(x)\) is
Hamming weight. For each square, let \(q_f\) be the sum of its four vertex
weights. The exact weighted Burgers energy is
\[
E_q=\sum_f q_f\,\lVert(d\theta)(f)\rVert^2.
\]
The integer audit gives
\[
\sum_f q_f=5655,\qquad E_q=171535.
\]

**Important:** this is a newly defined Q6 test weight. It is not the
seven-entry vector \((1,6,11,8,11,6,1)\) from the bipyramid sheaf example.
The audit does not transfer Example 5.3's sheaf or its positive sheaf-Ricci
curvature to Q6.

## 4. Exact flat-cochain checks

Run:

    python3 scripts/audits/q6_discrete_torsion_global_audit.py

The dependency-free script checks:
- 64 vertices, 192 oriented edges, and 240 oriented squares;
- the formula \(d\theta(f)=-A_{ij}\) on every square;
- nonzero Burgers vector on all 240 faces;
- 16 faces for each coordinate pair and 15 distinct Burgers vectors;
- positivity of every vertex/face weight and of \(E_q\);
- the chain identity \(D_1D_0=0\) on every square boundary.

All arithmetic is exact over the integers.

## 5. Discrete connection and gauge covariance

Assign a copy of \(\mathbb Z^2\) to each vertex and a transport
\(U_i(x)\in SL(2,\mathbb Z)\) to each positive edge \(x\to x+e_i\).
The face defect based at \(x\) is
\[
T_{ij}(x)=\theta_i(x)+U_i(x)^{-1}\theta_j(x+e_i)
-\theta_j(x)-U_j(x)^{-1}\theta_i(x+e_j).
\]
The inverse transports bring the far-edge coframes back to the base fibre.

For arbitrary vertex frames \(g_x\in SL(2,\mathbb Z)\), set
\[
\theta'_i(x)=g_x\theta_i(x),\qquad
U'_i(x)=g_{x+e_i}U_i(x)g_x^{-1}.
\]
Then the algebraic identity is
\[
\boxed{T'_{ij}(x)=g_xT_{ij}(x).}
\]
Hence the vanishing/nonvanishing of each face defect is gauge invariant.

Run:

    python3 scripts/audits/q6_discrete_gauge_covariance_audit.py

For the explicit test connection and vertex gauges, the exact audit checks
the covariance identity on all 240 faces. It finds:
- 240 of 240 faces have nonzero torsion;
- 165 distinct coordinate vectors occur in the chosen gauge.

The number of nonzero faces is gauge invariant. The number of distinct
coordinate vectors is not: a change of local frames can change their
components and their equality pattern.

The same audit also computes the connection plaquette holonomy. Let
\[
P_{ij}(x)=U_j(x+e_i)U_i(x),\qquad
P_{ji}(x)=U_i(x+e_j)U_j(x),
\]
and
\[
H_{ij}(x)=P_{ji}(x)^{-1}P_{ij}(x)\in SL(2,\mathbb Z).
\]
Under a vertex gauge change,
\[
H'_{ij}(x)=g_xH_{ij}(x)g_x^{-1}.
\]
The exact audit checks this conjugation law on all 240 faces. For the chosen
connection, 229 face holonomies are nonidentity and 34 distinct matrices
occur. This is a separate connection-curvature/holonomy diagnostic; it is
not the same quantity as the coframe torsion \(T_{ij}(x)\).

## 6. Cohomology and interpretation

The cochain is deliberately not closed: \(d\theta\ne0\). This is consistent
with \(H^1(Q_6^{(2)};\mathbb Z^2)=0\): every closed 1-cochain is exact, but
not every 1-cochain is closed. This construction therefore does not
introduce torsion into homology.

Here “Burgers vector” means the oriented, parallel-transported closure
defect of a \(\mathbb Z^2\)-valued discrete edge field. To identify it with
Cartan torsion, the model must specify a bundle-valued coframe, its
evaluation on tangent directions, the structure-group representation,
and the discrete Cartan structure equation. That identification remains
OPEN.

The positive weights do not by themselves imply positive sheaf-Ricci
curvature. No sheaf restriction maps, stalk metrics, adjoints, sheaf
Laplacian, or Bochner curvature operator are defined here. Those must be
constructed and audited separately.

## 7. Hypercube symmetry: a rigorous restricted no-go result

The automorphism group of the 6-cube contains the translation subgroup
\((\mathbb Z_2)^6\). Suppose it acts trivially on the coefficient fibre.
Invariance under translations in every coordinate transverse to an edge
direction forces the cochain \(\theta_i(x)\) to be independent of the
base vertex \(x\) whenever \(x_i=0\). Thus \(\theta_i(x)=a_i\), and every
square defect is
\[
a_i+a_j-a_i-a_j=0.
\]
Consequently, a cochain with nonzero square defect cannot be invariant under
the full translation subgroup with trivial fibre action, and hence cannot
be fully \(B_6\)-equivariant in that restricted sense.

The representation-theoretic analysis in Section 8.1 strengthens this:
for every rank-two rational fibre representation, full B6-equivariance
forces the edge cochain to be sign-alternating and therefore closed.
Higher-rank representations and proper symmetry subgroups remain OPEN.

## 8. Exact obstruction to a \(B_6\)-intertwiner for the chosen coframe and connection

The previous translation argument assumed the trivial fibre action. We can
make a stronger, construction-specific statement without classifying all
representations of \(B_6\): the present coframe admits no linear intertwiner
even for the single coordinate flip \(t_0\).

For three positive edges, encoded by \((x,i)\), the coframe values and their
transformed oriented values are
\[
\begin{array}{c|c|c}
(x,i)&\theta_i(x)&t_0\cdot\theta_i(x)\\ \hline
(2,0)&(1,2)&(-1,-2)\\
(4,0)&(1,3)&(-1,-3)\\
(4,1)&(2,3)&(2,3).
\end{array}
\]
If a \(2\times2\) matrix \(M=\begin{pmatrix}a&b\\c&d\end{pmatrix}\)
intertwined the cochain with this flip, its first row would satisfy
\[
a+2b=-1,\qquad a+3b=-1,\qquad 2a+3b=2,
\]
which is inconsistent. The Lean theorem flip0_no_linear_intertwiner
formalizes this contradiction. Thus the chosen coframe cannot be made
\(B_6\)-equivariant by any linear action on the rank-two coefficient fibre.

The exact audit goes further: for each of the 11 standard generators
(six coordinate flips and five adjacent coordinate swaps), it checks all
192 positive edges. The coefficient system has
\[
\operatorname{rank}(A)=4,\qquad
\operatorname{rank}([A\mid b])=5,
\]
so no \(2\times2\) rational linear intertwiner exists for any generator.

For the chosen link connection, equivariance would require an invertible
matrix \(M_g\) satisfying
\[
M_g U_e=U_{g e}M_g
\]
for every positive edge, using the inverse link when the image edge is
reversed. For each of the same 11 generators, the homogeneous exact
intertwiner system has rank 4 in four unknowns, hence only the zero solution.
Therefore the chosen connection also has no nonzero linear intertwiner for
any standard generator.

Run:

    python3 scripts/audits/q6_b6_intertwiner_obstruction_audit.py

This is an exact integer/rational rank certificate. It rules out full
\(B_6\)-equivariance for the current chosen coframe and connection under
any rank-two linear fibre representation. It does not rule out constructing
a different coframe/connection that is \(B_6\)-equivariant, nor does it
classify all \(B_6\)-equivariant sheaves or higher-rank coefficient systems.

### 8.1. Stronger representation-theoretic no-go: rank-two equivariant cochains have zero torsion

This statement is broader than the certificate for the selected cochain.
Wilson's double-partition classification gives, for a bipartition
\((\lambda^+,\lambda^-)\) with \(m=|\lambda^+|\),
\[
\dim V_{(\lambda^+,\lambda^-)}
=\binom{6}{m} f^{\lambda^+}f^{\lambda^-},
\]
where \(f^\lambda\) is the Specht dimension. The exact hook-length
enumeration gives the possible irreducible dimensions:
\[
\begin{array}{c|c}
m&\text{dimensions}\\\hline
0,6&1,5,9,10,16\\
1,5&6,24,30,36\\
2,4&15,30,45\\
3&20,40,80
\end{array}
\]
There are no two-dimensional irreducibles. Since the coefficient field has
characteristic zero, every two-dimensional rational representation is a
direct sum of two one-dimensional characters.

The four one-dimensional characters are
\[
\chi_{\alpha,\beta}(b,\sigma)
=(-1)^{\alpha\,\mathrm{parity}(b)+
       \beta\,\mathrm{sgn}(\sigma)},
\qquad \alpha,\beta\in\{0,1\}.
\]
Fix a canonical edge along coordinate 0 at the origin. Its unoriented
stabilizer contains \(S_5\) permuting the transverse coordinates and the
flip of coordinate 0, which reverses the edge orientation. A nonzero
equivariant cochain value must be fixed by every transverse transposition
and negated by the axial flip. Among the four characters, only
\(\chi_{1,0}\), the parity of coordinate flips, satisfies both conditions.

Transitivity on edges then forces every equivariant 1-cochain with this
rank-two coefficient representation to have the form
\[
\theta_i(x)=(-1)^{\mathrm{wt}(x)}v
\]
for a fixed vector \(v\) in the \(\chi_{1,0}\)-isotypic subspace (the other
character components vanish). On every square,
\[
\begin{aligned}
(d\theta)_{ij}(x)
&=s v-s v-(-s v)-s v\\
&=0,\qquad s=(-1)^{\mathrm{wt}(x)}.
\end{aligned}
\]
Therefore:
\[
\boxed{\text{Every }B_6\text{-equivariant rank-two edge cochain has }d\theta=0.}
\]
In particular, nonzero Burgers torsion and full \(B_6\)-equivariance cannot
coexist in coefficient rank two. This is a theorem about the entire rank-two
representation class, not merely about the particular cochain selected in
the earlier audit.

The Lean lemma alternatingCochain_squareDefect_zero formalizes the final
cubical cancellation. The exact script
scripts/audits/q6_b6_equivariant_cochain_no_torsion.py enumerates the
bipartition dimensions, the four characters, the edge-stabilizer
constraints, and all 240 square defects.

This no-go does not apply to coefficient rank at least three, to a smaller
symmetry subgroup, or to equivariance with additional geometric data outside
the stated linear fibre representation.

## 10. Minimal-rank \(B_6\)-equivariant construction with nonzero torsion

The rank-two no-go is sharp: the first possible coefficient rank is five,
and a concrete equivariant construction exists.

### 10.1 Fibre and representation

Use the \(A_5\) root lattice
\[
\Lambda=A_5=\{z\in\mathbb Z^6:\ z_0+\cdots+z_5=0\},
\]
which has rank five. For \(g=(b,\sigma)\in B_6=(\mathbb Z_2)^6\rtimes S_6\),
define
\[
\rho(g)=(-1)^{\operatorname{wt}(b)}P_\sigma\big|_{\Lambda}.
\]
This is an integral representation: coordinate permutations preserve
\(\Lambda\), and multiplication by \(-1\) does too.

For each coordinate direction set
\[
v_i=6e_i-\mathbf 1\in\Lambda.
\]
Its \(i\)-th coordinate is \(5\), and its other five coordinates are
\(-1\). Define the edge cochain, for \(x_i=0\), by
\[
\boxed{\theta_i(x)=(-1)^{\operatorname{wt}(x)}v_i.}
\]
Choose the trivial link connection \(U_i(x)=I_\Lambda\). It is
\(B_6\)-equivariant because conjugation fixes the identity.

### 10.2 Equivariance and torsion

The signed action on an oriented edge includes a minus sign exactly when
the flip in its image direction reverses the positive orientation. With
this convention,
\[
\theta(g e)=\rho(g)\theta(e).
\]
The exact audit checks this on all 192 positive edges for the six coordinate
flips and five adjacent transpositions. These generators generate \(B_6\),
so the cochain is equivariant under the full group. The identity connection
is equivariant as well.

For a square with \(i<j\) and \(x_i=x_j=0\), write
\(s=(-1)^{\operatorname{wt}(x)}\). Then
\[
\begin{aligned}
T_{ij}(x)
&=\theta_i(x)+\theta_j(x+e_i)
  -\theta_i(x+e_j)-\theta_j(x)\\
&=s v_i-s v_j+s v_i-s v_j\\
&=2s(v_i-v_j)\\
&=\boxed{12(-1)^{\operatorname{wt}(x)}(e_i-e_j)}.
\end{aligned}
\]
Thus all 240 square defects are nonzero and lie in the \(A_5\) lattice.
There are 30 distinct Burgers vectors: two signs for each of the 15
coordinate pairs. Their squared Euclidean norm in the ambient
\(\mathbb Z^6\) is 288.

The connection holonomy is the identity on every square, while the
coframe defect is nonzero. This cleanly separates connection curvature
from the discrete coframe closure defect; it is not, by itself, a proof
that the data arise from a continuum Cartan coframe.

With the same positive Fibonacci face weights used in the earlier audit,
\[
\sum_f q_f=5655,\qquad
\sum_f q_f\|T_f\|^2=1\,628\,640.
\]

### 10.3 Minimality

The double-partition dimension list in Section 8.1 shows that \(B_6\)
has no irreducible representations of dimensions 2, 3, or 4. Every
rational representation of total dimension at most four therefore
splits into one-dimensional characters. The edge-stabilizer argument
then forces every equivariant 1-cochain to be sign-alternating and closed.

The five-dimensional representation
\[
V_{(\varnothing,(5,1))}
\cong \varepsilon\otimes V_{(5,1)}
\]
is the first non-linear irreducible representation. The construction
above realizes nonzero equivariant torsion in exactly this rank. Hence
\[
\boxed{\text{minimal coefficient rank for nonzero full }B_6
\text{-equivariant square torsion}=5.}
\]

Run:

    python3 scripts/audits/q6_b6_rank5_equivariant_torsion.py

The script checks the representation and cochain equivariance on every
generator-edge pair, the 240 exact torsion vectors, the 30-vector count,
the \(A_5\) lattice condition, and the weighted energy.

## 11. Literature and formalization

See LITERATURE_AND_FORMALIZATION.md for the source-by-source comparison:
- Dimakis–Müller-Hoissen, arXiv:math-ph/0207014 and arXiv:math-ph/0212054;
- Twining–Marsland, Phys. Rev. E 85, 066708 (2012),
  DOI: 10.1103/PhysRevE.85.066708;
- Chen, SIAM J. Discrete Math., DOI: 10.1137/0406028;
- Guadagnuolo–Borgi–Thanou–Liò, arXiv:2610.28455 (2026).

Lean formalization:
- lean/Q6DiscreteTorsion/GaugeCovariance.lean
- lean/lakefile.toml
- lean/lean-toolchain

CI:
- .github/workflows/q6-discrete-torsion-audit.yml

**No claim of a completed sheaf-curvature calculation or physical model is made.**
