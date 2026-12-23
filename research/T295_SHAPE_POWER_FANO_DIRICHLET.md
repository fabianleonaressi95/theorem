# T295 — Shape Power: Fano–Dirichlet Convergence Audit

**Status:** reproducible mathematical audit; no physical ether claim.  
**Repository task:** T295.  
**Branch:** `research/T295-shape-power-fano-dirichlet`.

## 1. Question

Dan A. Davidson's *Shape Power*, §1.4.4, argues that two intersecting/converging lines produce an increasingly intense interaction near their intersection and interprets this as an aetheric vortex. T295 separates the mathematically testable field-concentration statement from that physical interpretation.

The relevant source passage is identified in the book's contents as §1.4.4, “Shape Power of Two Intersecting Lines” (p. 11 in the PDF pagination). The claim about aether and vortices is an author's hypothesis, not a consequence of the geometry alone.

## 2. Continuum calculation: a wedge with a vertex cutoff

Let
[
\Omega_{a,R,\theta}=\{(r,\phi):a<r<R,\ 0<\phi<\theta\},
\qquad 0<a<R,\quad 0<\theta<\pi.
]
Take constant isotropic conductivity \(\kappa>0\), and impose Dirichlet data
\(u(r,0)=0\), \(u(r,\theta)=V\). The harmonic solution is
[
u(r,\phi)=V\frac{\phi}{\theta},\qquad
|\nabla u|=\frac{|V|}{r\theta}.
]
The Dirichlet energy is therefore
[
\mathcal E[u]=\frac{\kappa}{2}\int_a^R\int_0^\theta
|\nabla u|^2 r\,d\phi\,dr
=\frac{\kappa V^2}{2\theta}\log\frac{R}{a}.
]
Thus, **for fixed voltage and fixed positive inner cutoff**, the energy scales as
\(1/\theta\) as the wedge narrows. The local gradient also grows as
\(1/(r\theta)\). This is a standard conductivity/Laplace phenomenon.

The cutoff matters: as \(a\to0\), the idealized wedge energy diverges logarithmically. The result is not a finite-energy point-intersection theorem. Different boundary conditions (for example fixed total current rather than fixed voltage) change the scaling interpretation.

## 3. Fano plane and Heawood graph

Index the seven points and seven lines by nonzero vectors of \(\mathbb F_2^3\), using the standard dot product:
[
N_{a,b}=1\quad\Longleftrightarrow\quad a\cdot b=0,
\qquad a,b\in\mathbb F_2^3\setminus\{0\}.
]
Every row and column of \(N\) has three ones, and
[
NN^T=2I_7+J_7.
]
The Levi/incidence graph is the Heawood graph, with 14 vertices and 21 edges. The Gram identity gives adjacency eigenvalues
\(\pm3\) (once each) and \(\pm\sqrt2\) (six times each); hence its Laplacian spectrum is
[
0^{(1)},\quad 6^{(1)},\quad(3-\sqrt2)^{(6)},\quad
(3+\sqrt2)^{(6)}.
]
This is the discrete incidence/spectral side of the comparison. It does not by itself encode a physical wedge angle.

## 4. Q6 embedding and the two coordinate channels

Represent the 64 states as
\(\mathbb F_2^3\times\mathbb F_2^3\), with the Hamming graph \(Q_6\).
The sector sizes are exactly
[
1+7_L+7_R+49_{LR}=64.
]
The left and right nonzero coordinate sectors are
\((a,0)\) and \((0,b)\), respectively. The exchange
\((a,b)\mapsto(b,a)\) is an involution and commutes with the Q6 cube Laplacian.
The Q6 graph has 64 vertices, 192 edges, degree 6, and spectrum
\(2k\) with multiplicity \(\binom 6k\), for \(k=0,\ldots,6\).

The Fano incidence matrix can be labelled on the left-point/right-covector sectors by
\(a\cdot b=0\). This is an explicit **incidence overlay** on the two seven-element sectors. It is not the same as claiming that Heawood edges are Q6 cube edges, and no unproved intertwiner is asserted.

## 5. What this establishes — and what it does not

### PROVED by exact finite checks / analytic calculation
- Fano incidence degrees and \(NN^T=2I+J\).
- Heawood graph counts and Laplacian spectrum derived from that identity.
- Q6 counts, sector partition, exchange involution, and cube spectrum.
- Wedge harmonic potential and Dirichlet energy for the stated domain and boundary conditions.

### MODEL-DEPENDENT
- Interpreting \(\kappa|\nabla u|^2\) as physical energy density.
- The \(1/\theta\) law assumes fixed voltage and constant isotropic conductivity.

### OPEN
- Whether drawing two ink lines on paper produces a measurable field effect beyond ordinary material/electromagnetic effects.
- Any aether, vortex, or energy-generation interpretation.
- A canonical Fano-to-Q6 operator intertwiner beyond the stated label/incidence map.
- Any derivation of electromagnetic or gravitational energy generation.

## 6. Reproduction

Run:
```bash
python3 audits/t295_shape_power_fano_dirichlet.py
python3 -m unittest tests.test_t295_shape_power_fano_dirichlet -v
```
The audit uses only the Python standard library. The test suite checks the exact incidence and graph counts plus the analytic angle-scaling formula.


## 7. Angle-dependent Q6 operator and exchange symmetry

To make the proposed bridge explicit, define an additional weighted incidence operator on the 64 states. Let \(L_{Q6}\) be the ordinary cube Laplacian. Embed the 21 Fano incidences between the two seven-state sectors:
\[
(a,0)\longleftrightarrow(0,b)
\quad\text{when }a\cdot b=0.
\]
Let \(L_F\) be the graph Laplacian of this 21-edge overlay, extended by zero on the other 50 Q6 states, and define
\[
H(\theta)=L_{Q6}+\gamma(\theta)L_F,
\qquad \gamma(\theta)=\gamma_0/\theta,\quad \gamma_0\geq0.
\]

This is an explicit **coupling ansatz** inspired by the fixed-voltage wedge law. It is not claimed to be the unique discretization of the wedge PDE.

### Exact consequences

- \(L_F\succeq0\), since it is a graph Laplacian.
- The Fano overlay has 21 edges, trace \(\operatorname{tr}L_F=42\), and maximum degree 3.
- \(\operatorname{tr}L_{Q6}=384\), hence
  \[
  \operatorname{tr}H(\theta)=384+42\gamma_0/\theta.
  \]
- Coordinate exchange \(S(a,b)=(b,a)\) preserves both the cube edges and the Fano incidence overlay, so \([H,S]=0\).
- The exchange has 8 fixed states \((a,a)\); consequently its even and odd eigenspaces have dimensions 36 and 28. The operator splits into these two invariant blocks.
- By the min–max principle, every ordered eigenvalue of \(L_{Q6}+\gamma L_F\) is nondecreasing in \(\gamma\geq0\). This also holds separately in each exchange-parity block.
- Since \(\|L_F\|\leq2\Delta=6\), Weyl's inequality gives
  \[
  \lambda_k(L_{Q6})\leq\lambda_k(H)
  \leq\lambda_k(L_{Q6})+6\gamma.
  \]

Thus, under this declared ansatz, decreasing the wedge angle increases the coupling coefficient and cannot decrease any ordered eigenvalue. This is a rigorous spectral monotonicity statement for the constructed matrix family, not evidence that physical ink lines modify energy or that the continuum PDE forces this exact matrix family.

The script reports trace and Weyl data for sample angles and tests the exchange symmetry, overlay edge count, parity dimensions, and exact trace identities.


## 8. Exchange symmetry, diagonal GL(3,2), and the GAP characteristic issue

Let \(S(a,b)=(b,a)\). The diagonal subgroup
\[
\Delta GL(3,2)=\{(g,g):g\in GL(3,2)\}
\]
commutes with \(S\). This is the finite-group analogue of the fixed-subgroup picture for the factor-exchange involution on \(G\times G\). It is a **symmetric-pair pattern**, not a Cartan decomposition of a Lie algebra: \(GL(3,2)\) is finite and has no underlying real Lie algebra in this construction.

The diagonal action on ordered pairs has five orbits, with sizes
\[
1,\ 7,\ 7,\ 7,\ 42.
\]
They are represented by \((0,0)\), \((a,0)\), \((0,b)\), \((a,a)\), and an independent nonzero pair \((a,b)\). The swap interchanges the two one-zero orbits and fixes the other three. Therefore the diagonal-group invariant subspaces inside the characteristic-zero swap sectors have dimensions
\[
\dim (V^+)^{\Delta GL(3,2)}=4,\qquad
\dim (V^-)^{\Delta GL(3,2)}=1.
\]
For the full product action \(GL(3,2)\times GL(3,2)\), the four orbits have sizes \(1,7,7,49\), giving a 4-dimensional fixed space, consistent with the previously recorded four invariant vectors in the 64-state permutation module.


### Fano-compatible action and the (S_3) fixed subgroup

There are two different actions on (V\times V\), and they must not be conflated.

1. The **untwisted diagonal action** \((a,b)\mapsto(ga,gb)\) commutes with coordinate exchange, but a general \(g\in GL(3,2)\) does not preserve the dot-product Fano incidence relation. It is useful for the abstract swap-orbit calculation, not as an automorphism of the Fano overlay.
2. The **Fano-compatible contragredient action** is
   \[
   g\cdot(a,b)=(ga,g^{-T}b),
   \]
   where the second coordinate is a covector. It preserves \(a^Tb\), hence preserves the Fano incidence relation.

Under this contragredient action the five orbit sizes are
\[
1,\ 7,\ 7,\ 21,\ 28,
\]
corresponding to the zero pair, the two one-zero sectors, nonzero incident pairs, and nonzero nonincident pairs. In particular, the 21 Fano incidences form one orbit.

The exchange \(S(a,b)=(b,a)\), after identifying vectors and covectors by the chosen dot product, twists the group action by
\[
g\longmapsto g^{-T}.
\]
Thus the swap eigenspaces are invariant under the fixed subgroup, but not generally under the full contragredient \(GL(3,2)\) action. The fixed subgroup is
\[
\{g\in GL(3,2):g=g^{-T}\}=O(3,2)\cong S_3,
\]
of order 6. This is precisely the small symmetry intersection already familiar from the linear and Hamming-cube symmetry descriptions. The full \(GL(3,2)\) preserves the Fano pairing only in the contragredient action; the swap commutes with the group only on the fixed subgroup \(S_3\), while it normalizes the full action by the inverse-transpose twist.

This gives a more precise bridge:
\[
GL(3,2)\text{ on }V\oplus V^*
\quad\xrightarrow{\text{Fano pairing}}\quad
a^Tb=0,
\qquad
S:g\mapsto g^{-T},
\qquad
G^S\cong S_3.
\]
It is a finite symmetric-pair structure compatible with Fano incidence. It still does not turn the finite group into a Lie algebra or prove a Cartan decomposition.

### Crucial distinction: characteristic zero versus characteristic two

The dimensions \(36+28\) are a direct-sum eigenspace decomposition over a field where 2 is invertible (for example \(\mathbb Q\) or \(\mathbb R\)). They cannot be transferred unchanged as a plus/minus decomposition to the GAP module over \(\mathbb F_2\).

In characteristic two, \(+1=-1\), and
\[
(S-I)^2=0.
\]
The permutation of the 64 basis states consists of 8 fixed states and 28 transposed pairs. Consequently
\[
\operatorname{rank}(S-I)=28,\quad
\dim\ker(S-I)=36,\quad
\operatorname{im}(S-I)\subseteq\ker(S-I).
\]
The Jordan form has eight blocks of size 1 and 28 blocks of size 2. Thus the 36-dimensional kernel and 28-dimensional image form a **nested modular structure**, not a direct sum of plus and minus eigenspaces.

This is why the 36-dimensional characteristic-zero swap-plus space must **not** be identified with the 36-dimensional composition factor in the earlier GAP quotient. The latter belongs to a 60-dimensional \(\mathbb F_2[GL(3,2)\times GL(3,2)]\)-module after quotienting a 4-dimensional invariant submodule; the former belongs to the characteristic-zero 64-dimensional permutation representation. Equal dimensions do not establish an isomorphism.

### Exact status

- **PROVED by the audit:** \(|GL(3,2)|=168\), the five diagonal orbit sizes, the 36/28 characteristic-zero split, and the rank/kernel/image/Jordan data in characteristic two.
- **PROVED from the orbit action:** the diagonal fixed-space dimensions 4 and 1 in the two characteristic-zero swap sectors.
- **OPEN:** a Cartan/Lie-algebra interpretation, or an explicit intertwiner identifying any swap sector with the 36-dimensional GAP composition factor.

## References

1. Dan A. Davidson, *Shape Power*, §1.4.4, “Shape Power of Two Intersecting Lines” (source copy and table of contents: https://www.rexresearch.com/davidson/DavidsonShapePower.pdf).
2. J. A. Bondy and U. S. R. Murty, *Graph Theory*, Graduate Texts in Mathematics 244, Springer (2008), discussion of incidence graphs and the Fano/Heawood construction.
3. The Heawood graph is the Levi graph of the Fano plane; its spectral structure is also discussed in the literature on spectra of token graphs.



## 9. Fuller–Q6: Synergetics, tensegrity, IVM and Jitterbug

This section translates Fuller's vocabulary into candidate mathematical objects without treating the vocabulary as proof of a physical mechanism. Fuller’s *Synergetics* describes a geometric system centered on tetrahedral coordination, 60-degree vector relations and nested polyhedra; the Buckminster Fuller Institute summarizes the concentric hierarchy and the role of the tetrahedron as a volume unit. The Institute describes tensegrity as the structural separation of discontinuous compression members and a continuous tension network. See the references below and the original *Synergetics* text.

### 9.1 Concept-to-Q6 map

| Fuller concept | Candidate Q6 object | Required test | Status |
|---|---|---|---|
| Synergy / Synergetics | Coupled operator (H(\theta)=L_{Q6}+(\gamma_0/\theta)L_F) from §7 | Compare coupled and uncoupled spectra and eigenvectors | MODEL-DEPENDENT |
| Tensegrity | Bar-and-cable framework with rigidity matrix (R(p)) and signed member stresses (sigma) | Solve nodal equilibrium (R(p)^T\sigma=0), with cable/strut sign constraints | OPEN |
| Isotropic vector matrix (IVM) | Six selected 3D cube face-diagonal axes versus six orthonormal Q6 coordinate axes | Compare Gram matrices exactly | EXACT_OBSTRUCTION for the naive identification |
| Jitterbug | Parameterized family of geometric realizations with changing symmetry and tracked edge lengths | Construct a continuous path and verify endpoint polyhedra | OPEN |
| Concentric hierarchy | Nested polyhedra/subcomplexes compared with (1+7_L+7_R+49_{LR}) | Define actual inclusions and compute induced homology/spectra | ANALOGY_ONLY |
| Ephemeralization | Resource-cost functional for a specified implementation | Compare performance per edge, degree of freedom, material or energy | OPEN |
| Syntropy | Candidate concentration or entropy-production functional on a specified dynamics | Derive it from a stated stochastic/thermodynamic model | OPEN |

The synergy row is the one already connected to an exact Q6 construction: the Fano overlay is a model-dependent coupling ansatz, and the min–max monotonicity result applies to that matrix family. It does **not** establish that a physical whole always has more energy or capability than the sum of its parts.

### 9.2 Exact obstruction: six Q6 axes are not the six 3D IVM axes

A naive identification would map the six orthonormal coordinate axes of \\(\mathbb R^6\\) to six selected antipodal axes of the cube's face diagonals in \\(\mathbb R^3\\). The audit chooses the representatives
\[
(1,1,0),\ (1,-1,0),\ (1,0,1),\ (1,0,-1),\ (0,1,1),\ (0,1,-1).
\]
The Gram matrix of these six vectors has rational rank 3, while the Gram matrix of the six Q6 coordinate axes is (I_6), of rank 6. Since a Gram-preserving linear identification must preserve Gram rank, **no such identification exists**.

This is an EXACT_CERTIFICATE of failure for this particular six-vector identification. It does not rule out a higher-dimensional embedding, a nonlinear map, a quotient, or a different choice of Fuller vectors. The IVM is a three-dimensional closest-packing vector system; the six Q6 axes are an orthonormal basis in six dimensions. The distinction must remain explicit.

### 9.3 Tensegrity is a rigidity problem, not merely a graph Laplacian

For a framework with vertex positions (p_i\in\mathbb R^d), the rigidity matrix (R(p)) linearizes edge-length constraints. A self-stress is a vector of member stresses \\(\sigma\\) satisfying
\[
R(p)^T\sigma=0.
\]
To model tensegrity rather than an arbitrary self-stress, one must also specify which members are cables and which are struts, their sign conventions, and admissible inequalities. The Q6 cube graph alone supplies incidence but not a spatial realization, cable/strut partition, or constitutive law. Therefore a Q6 tensegrity realization remains OPEN.

### 9.4 Jitterbug and concentric hierarchy

Fuller's Jitterbug is a geometric transformation of a vector-equilibrium assembly; a Q6 connection requires an explicit path of realizations, not a visual resemblance. Along such a path we should record edge lengths, face incidences, symmetry groups, degeneracies and endpoint polyhedra. Likewise, the Q6 sector sizes (1,7,7,49) are not automatically a concentric hierarchy: nested inclusions must first be constructed, then their homology and spectra computed.

### 9.5 Ephemeralization and syntropy

“Doing more with less” can become a mathematical optimization only after a cost model is fixed. A possible functional is performance divided by a declared resource cost, but no universal Q6 cost is assumed here. Similarly, Fuller's use of “syntropy” is not treated as an established physical law opposite to entropy. A legitimate test would require a specified dynamics and a derived entropy-production or concentration functional.

### 9.6 Reproduction

Run:
```bash
python3 audits/t295_fuller_q6_synergetics.py
python3 -m unittest discover -s tests -p "test_t295_shape_power_fano_dirichlet.py" -v
```
The new audit uses exact rational Gaussian elimination and the Python standard library. The test suite checks the Gram-rank obstruction and guards against promoting the open physical/geometric claims to proved results.

### Fuller references

4. R. Buckminster Fuller and E. J. Applewhite, *Synergetics: Explorations in the Geometry of Thinking* (1975), especially the discussions of the isotropic vector matrix and 60-degree coordination. Online text: https://www.rwgrayprojects.com/synergetics/intro/explicit.html
5. Buckminster Fuller Institute, [Synergetics](https://www.bfi.org/about-fuller/big-ideas/synergetics/) and [Tensegrity](https://www.bfi.org/about-fuller/big-ideas/tensegrity/).
6. *A Fuller Explanation*, chapter 11, [Jitterbug](https://future.buckyverse.org/read/a_fuller_explanation/a_fuller_explanationch11/).


## 10. Fuller Jitterbug: an explicit 24-bar flex and its Q6 2-skeleton lift

The Jitterbug is no longer left as a visual analogy. We now audit an explicit one-parameter Euclidean framework with 12 indexed vertices and 24 fixed bars. This matches the classical description of the vector-equilibrium framework contracting through an icosahedral checkpoint to a doubled-edge octahedron. The primary geometric account describes the flexible 24-dowel/12-connector model and its continuous contraction; Fuller's Synergetics also records the vector-equilibrium, icosahedron and octahedron phases. See references [7–9].

### 10.1 Exact coordinate family

Let a,b >= 0, and index the twelve vertices by signs s,t,u,v,w,q in {-1,+1}:
\[
\begin{aligned}
A_{s,t}&=(0,sa,tb),\\
B_{u,v}&=(vb,0,ua),\\
C_{w,q}&=(wa,qb,0).
\end{aligned}
\]
The 24 bars are
\[
\begin{aligned}
&A_{s,t}B_{t,u}, && A_{s,t}C_{w,s}, && B_{u,v}C_{v,q},
\end{aligned}
\]
for all independent choices of the three free signs in each family. Each family contributes eight bars.

The bar-length identity is
\[
|A_{s,t}-B_{t,u}|^2
=|A_{s,t}-C_{w,s}|^2
=|B_{u,v}-C_{v,q}|^2
=a^2+b^2+(a-b)^2.
\]
Thus all 24 bars have unit length precisely on the ellipse
\[
a^2+b^2+(a-b)^2=1.
\]
Put U=a+b and V=a-b. Then U^2+3V^2=2, and a rational-circle parameter tau gives
\[
U=\sqrt2\frac{1-\tau^2}{1+\tau^2},\qquad
V=\sqrt{\frac23}\frac{2\tau}{1+\tau^2},\qquad
a=\frac{U+V}{2},\quad b=\frac{U-V}{2}.
\]
This identity proves constant bar length throughout the analytic family; the Python audit additionally samples the path as a numerical regression check.

### 10.2 Three geometric checkpoints

- **Vector equilibrium / cuboctahedron:** tau=0, a=b=1/sqrt(2). The 12 indexed vertices are distinct and the 24 bars are the 24 cuboctahedron edges.
- **Icosahedron:** a=1/2, b=phi/2, where phi=(1+sqrt(5))/2. This occurs at tau approximately -0.1965434522. The audit verifies the 30 unit-distance pairs exactly in Q(sqrt(5)) arithmetic, giving the 30 edges of the regular icosahedron; the 24 framework bars are a fixed subset of those pairs. A floating-point pass is retained only as a regression check.
- **Doubled-edge octahedron:** tau=-1/sqrt(3), a=0, b=1/sqrt(2). The 12 indexed vertices collapse pairwise to the six vertices of an octahedron. The 24 bars collapse pairwise to its 12 edges, each represented twice.

The two signs +tau and -tau define mirror-related coordinate branches. This is a geometric handedness pair; it is **not** yet identified with Q6's left/right Fano channels.

### 10.3 Exact combinatorial lift into Q6

A direct graph embedding of the cuboctahedron 1-skeleton into the Q6 1-skeleton is impossible: the cuboctahedron graph contains triangles, whereas the six-cube graph is bipartite. The correct lift uses the **2-skeleton**.

The audit gives an explicit injective assignment of the twelve framework vertices to twelve even-parity Q6 words:
| Framework vertex | Q6 word | Framework vertex | Q6 word |
|---|---|---|---|
| A(-,-) | 000000 | B(-,-) | 000011 |
| A(-,+) | 000110 | B(-,+) | 010010 |
| A(+,-) | 010001 | B(+,-) | 001100 |
| A(+,+) | 011101 | B(+,+) | 001111 |
| C(-,-) | 000101 | C(-,+) | 001001 |
| C(+,-) | 001010 | C(+,+) | 010111 |

For each of the 24 cuboctahedron bars, the assigned Q6 words differ in exactly two bit positions. They are therefore opposite vertices of a unique square 2-face of the six-cube. The audit verifies 12 distinct even vertices, 24 bars, Hamming distance two for every bar, and 24 distinct square faces. In this precise sense, the cuboctahedron framework graph is represented by square diagonals in the Q6 2-skeleton.

**Important boundary:** this is a combinatorial lift of the framework labels and bars. The moving Euclidean coordinates above are attached to those labels, but no isometric embedding of the entire moving 3D polyhedron into the unit 6-cube is claimed. Nor does the present code assignment identify the two mirror branches with the previously defined 7L and 7R sectors. Those are separate compatibility problems.

### 10.4 Reproduction

    python3 audits/t295_fuller_q6_synergetics.py
    python3 -m unittest discover -s tests -p "test_t295_shape_power_fano_dirichlet.py" -v

The new tests check the constant-length family, the 12/24/30/6/12 checkpoint counts, and the 24 distinct Q6 square-diagonal assignments. The Euclidean length identity is algebraic; the finite codeword assignment and all graph counts are exact integer checks.

### Jitterbug references

7. *A Fuller Explanation*, chapter 11, [Jitterbug](https://future.buckyverse.org/read/a_fuller_explanation/a_fuller_explanationch11/), especially the 24 dowels, 12 connectors and three significant geometric checkpoints.
8. R. Buckminster Fuller, *Synergetics: Explorations in the Geometry of Thinking*, Fig. 460.08, [Symmetrical Contraction of Vector Equilibrium](https://synergetics.pages.dev/corpus).
9. R. Buckminster Fuller, *Synergetics 2*, Fig. 470.02C, [space-filling Jitterbug transformation](https://rwgrayprojects.com/synergetics/print/p400.pdf#page=174).


### 10.5 Mirror exchange versus Q6 automorphisms: an exact obstruction

The two Euclidean branches are obtained by exchanging the generic parameters \(a\) and \(b\). To test whether their handedness exchange is already a symmetry of the chosen Q6 lift, the audit enumerates all 48 signed coordinate permutations of \(\mathbb R^3\), retaining the 24 that carry every labelled vertex of the minus branch to a labelled vertex of the plus branch.

For each induced permutation of the twelve framework labels, it compares all
\[
\binom{12}{2}=66
\]
pairwise Hamming distances between the assigned six-bit words. Every automorphism of the six-cube preserves Hamming distance. The exact integer audit finds:

- 48 signed coordinate permutations enumerated;
- 24 branch-to-branch labelled correspondences;
- **zero** correspondences preserving all 66 Hamming distances;
- each of the 24 correspondences changes at least 18 pairwise Hamming distances (the maximum in this enumeration is 30).

Therefore none of the audited Euclidean mirror correspondences extends to an automorphism of the current Q6 codeword assignment. In particular, it cannot preserve the Fano overlay through such a direct Q6 automorphism.

This is a genuine negative result, but its scope is precise: it excludes the current twelve-word lift together with the enumerated octahedral signed-coordinate correspondences. It does **not** exclude a redesigned twelve-word assignment, a different lift into the Q6 2-skeleton, or a more indirect relation between mirror handedness and the \(7_L,7_R\) sectors. The mirror-channel identification remains OPEN; the present direct identification is now marked **EXACT_OBSTRUCTION**.


### 10.6 Equivariant lift: mirror exchange becomes a Q6/Fano symmetry

The obstruction in §10.5 concerned the first, arbitrary twelve-word assignment. It is not an obstruction to every possible lift. We now replace that assignment by a canonical construction using the fact that the cuboctahedron graph is the line graph of the 3-cube.

**Step 1 — cuboctahedron as a line graph.** Identify its 12 framework vertices with the 12 edges of \(Q_3\), by the explicit endpoint table returned by the audit. Two framework vertices are adjacent exactly when their corresponding cube edges share an endpoint. This identifies the 24 cuboctahedron bars with the 24 adjacent edge-pairs of \(Q_3\).

**Step 2 — six-bit code.** For a cube edge, write its endpoints uniquely as \(x\) (even Hamming parity) and \(y\) (odd parity). Assign
\[
\boxed{\quad c(e)=(x,\,y+\mathbf 1)\in\mathbb F_2^3\times\mathbb F_2^3,\quad}
\]
where \(\mathbf 1=(1,1,1)\), and addition is mod 2. Both blocks have even parity, so all 12 words lie in the even-parity half of \(Q_6\). The encoding is injective. If two cube edges share their even endpoint, their codes differ in exactly two positions in the second block; if they share their odd endpoint, they differ in exactly two positions in the first block. Hence all 24 bars are diagonals of 24 distinct square faces in the Q6 2-skeleton.

**Step 3 — mirror symmetry.** The signed Euclidean coordinate transformation
\[
(x,y,z)\longmapsto(-x,-z,-y)
\]
exchanges the Jitterbug parameters \(a\) and \(b\) and induces the following automorphism on cube vertices:
\[
h(x_0,x_1,x_2)=(1-x_0,1-x_2,1-x_1).
\]
It exchanges the even and odd cube bipartition classes. On the six-bit code, the induced Q6 automorphism is
\[
\boxed{\quad g(u,v)=(P v,P u),\qquad P(u_0,u_1,u_2)=(u_0,u_2,u_1).\quad}
\]
It is an involution, and the audit verifies equivariance on all twelve framework labels:
\[
g(c(w))=c(\mu(w)),
\]
where \(\mu\) is the induced mirror-label permutation.

**Step 4 — Fano overlay.** The Q6 left/right Fano overlay consists of the 21 ordered pairs of nonzero vectors \((a,b)\in\mathbb F_2^3\times\mathbb F_2^3\) with \(a\cdot b=0\). Since \(P\) is a coordinate permutation,
\[
(Pb)\cdot(Pa)=b\cdot a=a\cdot b.
\]
Thus \(g\) exchanges the two seven-point sectors and preserves the 21 Fano incidence pairs exactly.

This closes the **combinatorial mirror-channel identification** for the new lift: **EXACT_CERTIFICATE** for the line-graph isomorphism, 12-word injection, 24 square diagonals, mirror equivariance, and Fano overlay invariance. It does not assert an isometric embedding of the continuously moving Euclidean Jitterbug in the unit 6-cube. That metric/continuous realization remains **OPEN**.

The earlier §10.5 negative result remains correct for its original arbitrary code assignment only; it is superseded as a general conclusion by this redesigned equivariant lift.
