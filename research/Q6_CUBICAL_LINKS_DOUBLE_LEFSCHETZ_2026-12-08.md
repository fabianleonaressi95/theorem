# Exact Q6 cubical links, their double, and the Lefschetz gate

**Date:** 2026-12-08  
**Status:** exact finite combinatorics; exact Artinian Hard Lefschetz rank certificates for the actual barycentric rings in dimensions 0–3; Hodge–Riemann and dimensions 4–5 remain open.

## 1. Which complex is being audited?

The standard Q6 object here is the single six-dimensional cube \([0,1]^6\), with all of its faces. A face is encoded by a word in \(\{-1,0,1\}^6\): \(-1\) denotes a free coordinate and 0 or 1 fixes that coordinate. Hence the number of k-faces is
\[
f_k=\binom{6}{k}2^{6-k},
\]
and the complete f-vector is
\[
(64,192,240,160,60,12,1).
\]
The total number of nonempty cubical faces is \(3^6=729\), and the Euler characteristic is 1. This is a PL 6-ball.

The 64-vertex, 192-edge, 240-square data are its 2-skeleton, not its complete cell structure.

## 2. The cubical link of every face

Let \(F\) be a k-face. It has \(6-k\) fixed coordinates. A coface is obtained by freeing any subset of these fixed coordinates. Thus the transverse cubical link is the full simplex on those \(6-k\) directions:
\[
\operatorname{Lk}(F)\cong\Delta^{5-k}.
\]
Its f-vector is
\[
f_j(\operatorname{Lk}(F))=\binom{6-k}{j+1},
\qquad 0\leq j\leq 5-k.
\]
For the top 6-cell, the link is empty (dimension \(-1\)). In particular, the vertex link is a 5-simplex, a 5-ball, not \(S^5\).

This is the key correction: **the links of the single cube are balls, not spherical links of a closed manifold.** The cubical link calculation is exhaustive over all 729 faces.

## 3. A closed comparison model: the topological double

Take two copies of the 6-cube and identify their entire boundaries by the identity. The result is the topological double of a PL ball, hence a PL 6-sphere:
\[
D([0,1]^6)\cong S^6.
\]
Its CW f-vector is
\[
(64,192,240,160,60,12,2),
\]
with Euler characteristic 2.

For every boundary k-cell, its link is two copies of \(\Delta^{5-k}\) glued along their boundary:
\[
\operatorname{Lk}_{D(Q_6)}(F)
\cong D(\Delta^{5-k})\cong S^{5-k}.
\]
Thus a vertex link is \(S^5\), a square-cell link is \(S^3\), and a 5-cell link is \(S^0\). The two top 6-cells have empty link \(S^{-1}\) in the usual augmented convention.

The mod-two cellular boundary matrices of these doubled-simplex links have been constructed and row-reduced exactly. For dimensions \(d=1,\ldots,5\), their boundary-rank sequences are respectively
\[
(1),\quad(2,1),\quad(3,3,1),\quad(4,6,4,1),\quad(5,10,10,5,1).
\]
They give \(\mathbb F_2\)-Betti vectors \((1,1)\) for \(S^1\), and \((1,0,\ldots,0,1)\) for each \(S^d\), \(d\geq2\); the \(S^0\) link has \((2)\). This is an actual finite chain-rank calculation, not merely an Euler-characteristic check.

This is an exact topological double, useful as a closed combinatorial comparison model. **It is not yet the PSU–Anti-Twin geometry:** gluing two cubes along their complete boundaries is not the same as identifying the PSU throat at \(l=0\). The physical gluing locus and its incidence data must be specified independently.

## 4. Barycentric subdivision and the candidate face-ring package

The double of a d-simplex along its boundary is the suspension of its boundary. Its barycentric subdivision is therefore
\[
K_d=\operatorname{Susp}(\operatorname{sd}(\partial\Delta^d)),
\]
a simplicial d-sphere. For the Q6 cell links, \(d=5-k\), so only dimensions 0 through 5 occur.

The exact f-vectors and h-vectors computed from the face poset are:

| Link dimension d | f-vector of K_d | h-vector |
|---:|---|---|
| 0 | (2) | (1, 1) |
| 1 | (4, 4) | (1, 2, 1) |
| 2 | (8, 18, 12) | (1, 5, 5, 1) |
| 3 | (16, 64, 96, 48) | (1, 12, 22, 12, 1) |
| 4 | (32, 210, 540, 600, 240) | (1, 27, 92, 92, 27, 1) |
| 5 | (64, 664, 2640, 4920, 4320, 1440) | (1, 58, 359, 604, 359, 58, 1) |

All six h-vectors are symmetric, nonnegative and unimodal, as expected for these simplicial spheres. These are exact combinatorial calculations, not numerical eigenvalue fits.

There is also a natural balanced coloring. A barycenter of a proper r-face of \(\Delta^d\) receives color r, for \(r=1,\ldots,d\); the two top-cell barycenters receive color \(d+1\). Every maximal simplex has exactly one vertex of each color. Thus a natural candidate linear system of parameters is
\[
\theta_r=\sum_{v\,\text{of color }r}x_v,
\qquad r=1,\ldots,d+1.
\]
The candidate face ring is
\[
A_{K_d}=\mathbb Q[x_v:v\in K_d]/I_{K_d},
\]
followed by the Artinian reduction \(\overline A_{K_d}=A_{K_d}/(\theta_1,\ldots,\theta_{d+1})\). A Lefschetz element \(\ell\) must then be chosen and its multiplication maps certified.

## 5. An auxiliary cross-polytope realization with exact HL/HR

There is a second, deliberately separate realization of the same standard sphere topology. For a link of dimension \(d\), set \(n=d+1\) and use the boundary of the n-dimensional cross-polytope, a simplicial \(d\)-sphere PL-homeomorphic to the doubled simplex link.

Its Stanley–Reisner ring is
\[
R=\mathbb Q[x_1,\ldots,x_n,y_1,\ldots,y_n]/(x_1y_1,\ldots,x_ny_n).
\]
The balanced linear system of parameters \(\theta_i=x_i+y_i\) gives
\[
A=R/(\theta_1,\ldots,\theta_n)
\cong\mathbb Q[x_1,\ldots,x_n]/(x_1^2,\ldots,x_n^2).
\]
Choose the ample class \(\ell=x_1+\cdots+x_n\). In the square-free monomial bases, the Hard Lefschetz map
\[
\ell^{n-2k}:A^k\longrightarrow A^{n-k}
\]
has matrix entry \((n-2k)!\) when the source k-subset is contained in the target (n-k)-subset, and zero otherwise. Exact rational row reduction gives full rank \(\binom nk\) for every \(0\leq k\leq\lfloor n/2\rfloor\), for all \(n=1,\ldots,6\).

The primitive space has dimension
\[
\dim P^k=\binom nk-\binom n{k-1},
\]
with \(\binom n{-1}=0\). For
\[
Q_k(a,b)=(-1)^k\deg(a b\ell^{n-2k}),
\]
the exact rational Gram matrices pass Sylvester's criterion for positive definiteness on every primitive space. Thus this **auxiliary toric model** has both Hard Lefschetz and Hodge–Riemann signatures certified in dimensions 0 through 5.

For the largest local link, \(d=5\), the h-vector is \((1,6,15,20,15,6,1)\). The ranks of the Lefschetz maps for \(k=0,1,2,3\) are \(1,6,15,20\), all full; the primitive dimensions are \(1,5,9,5\), with the Hodge form respectively positive, negative, positive, negative definite.

**Important limitation:** the cross-polytope boundary is an auxiliary PL triangulation of the sphere. Its face ring is not the Stanley–Reisner ring of the barycentric subdivision \(K_d=\operatorname{Susp}(\operatorname{sd}(\partial\Delta^d))\) computed in the previous section. The HL/HR certificate therefore proves the existence of a concrete Hodge–Lefschetz algebra on a PL-equivalent sphere model; it does not transfer automatically to the barycentric face ring or define a canonical PSU Lefschetz class. That transfer/canonicality question is exactly what must be discussed with Adiprasito.

## 6. What remains unproved for the barycentric link ring?

No. We have now specified the simplicial sphere, its exact f/h-vectors and a balanced candidate l.s.o.p.; we have **not** computed the Artinian quotient or certified the ranks/signatures of the Lefschetz maps.

The concrete maps to test are
\[
\ell^{d-2i}:\overline A_{K_d}^{,i}
\longrightarrow\overline A_{K_d}^{\,d-i},
\qquad 0\leq i\leq\lfloor d/2\rfloor.
\]
The Hodge–Riemann part additionally requires the primitive subspaces and the prescribed signs of the induced bilinear forms. A generic \(\ell\) may be the right theorem-level choice, but no particular coefficient vector is being claimed as canonical.

The exact local link enumeration does not by itself prove these isomorphisms or Hodge–Riemann signs. This is now a sharply specified question for Adiprasito: does his link-wise framework apply to these balanced barycentric spheres with the rank-color l.s.o.p., and what is the correct Lefschetz class and bilinear form?


## 7. What must be asked of Adiprasito?

1. Is the barycentric subdivision of this regular CW double the right simplicial object for his link-wise framework?
2. Which face ring/sheaf and l.s.o.p. should be used for each link?
3. Is there a canonical Lefschetz element compatible across all links, or is an auxiliary fan/realization required?
4. Which theorem gives Hard Lefschetz and Hodge–Riemann for this precise class of links?
5. What extra data are needed to replace full-boundary doubling by the PSU throat gluing?

## 8. Reproducibility

The module `src/q6_cubical_links.py` enumerates all 729 faces and certifies:
- the face counts and the cube f-vector;
- the simplex structure and f-vector of each cubical link;
- the doubled-link sphere dimensions and \(\mathbb F_2\) Betti numbers;
- the double f-vector and Euler characteristic.

Tests: `tests/test_q6_cubical_links.py`.

**Epistemic boundary:** cubical links, the topological double, mod-two cellular homology, barycentric f/h-vectors, balanced coloring, and the auxiliary cross-polytope toric HL/HR certificate are exact. The HL/HR maps for the barycentric face ring, PSU throat gluing, physical operator and ZPE derivation remain open.


## 9. Direct Artinian calculation for the actual barycentric face ring

A second exact-algebra pass now constructs the Stanley–Reisner ring of
\[
K_d=\operatorname{Susp}(\operatorname{sd}(\partial\Delta^d))
\]
itself. It does not substitute the cross-polytope face ring. The proper nonempty
faces of \(\Delta^d\) form the vertices of the order complex
\(\operatorname{sd}(\partial\Delta^d)\); its minimal nonfaces are precisely
the incomparable pairs. The rank-colour parameters are
\[
\theta_r=\sum_{|F|=r}x_F,\quad 1\leq r\leq d,
\qquad \theta_{d+1}=x_++x_-.
\]
After eliminating one variable in each colour class, the suspension relation
\(x_+x_-=0\) gives the factorization
\[
\overline A_{K_d}\cong B_d\otimes_{\mathbb Q}\mathbb Q[z]/(z^2).
\]
The Artinian socle degree is \(d+1\), not \(d\). This also corrects the
degree in the displayed Lefschetz maps above.

The new module \texttt{src/q6_barycentric_link_lefschetz.py} builds the actual
rank-colour quotient over \(\mathbb Q\), computes a Groebner basis, enumerates
its standard monomial basis, and forms multiplication matrices for a
deterministic rational linear-form witness. Exact rank calculations give:

| Sphere dimension d | Hilbert vector of the Artinian ring | Hard Lefschetz map ranks |
|---:|---|---|
| 0 | (1, 1) | (1) |
| 1 | (1, 2, 1) | (1, 2) |
| 2 | (1, 5, 5, 1) | (1, 5) |
| 3 | (1, 12, 22, 12, 1) | (1, 12, 22) |

Every listed map has equal source and target dimensions and full rank. These
are exact computations over \(\mathbb Q\) for the actual barycentric rings
in dimensions 0 through 3, with the fixed reproducible coefficient seed 2.
The linear form is a computational witness, not a canonical geometric or
PSU observable.

**Limits:** SymPy's exact Groebner elimination becomes resource-intensive at
\(d=4\); dimensions 4 and 5 are therefore not claimed. The implementation
does not yet construct primitive subspaces or compute Hodge–Riemann Gram
signatures, even in dimensions 0–3. In particular, symmetry/unimodality of
the h-vector and full-rank Lefschetz maps do not constitute an HR certificate.
The auxiliary cross-polytope HR result remains separate and cannot be
transferred to this ring.

Test: \texttt{tests/test_q6_barycentric_link_lefschetz.py}. The CI workflow
installs SymPy explicitly and runs the barycentric algebra tests alongside the
cubical-link and auxiliary toric tests.
