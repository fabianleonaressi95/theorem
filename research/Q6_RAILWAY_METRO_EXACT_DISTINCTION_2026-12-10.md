# Railway and métro in Adiprasito: exact distinction and Q6 obligations

**Date:** 2026-12-10  
**Status:** source-checked terminology correction and Q6 proof-obligation map.  
**Primary source:** K. Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, §§7.1 and 9.3, pp. 57–58 and 80–81.

## 1. The objects are not synonyms

The railway is the ordered geometric package. In §7.1 its data are:
- an orientable simplicial rational \((d-1)\)-manifold \(U\subset\mathbb R^d\), with induced boundary;
- an induced \((k-1)\)-dimensional subcomplex \(\Delta\subset U^\circ\);
- a linear order on \(V(\Delta)\).

The triple \((U,\Delta,\prec)\) is a **railway of degree \(k\)** when Conditions (1)–(4) hold.

The complex \(\Delta\) is the **tabula**. The railway is not merely the order or the sequence of prefixes: it includes the ambient manifold \(U\), the tabula, the order, and all four conditions.

The **métro** is the ambient manifold \(U\) satisfying Conditions (1), (2), and (3). Thus the métro is a geometric object inside the railway package, not a synonym for the ordered railway.

## 2. Conditions (1)–(4) in §7.1

For every initial segment \(W\subseteq V(\Delta)\), Condition (1) requires a regular-neighbourhood realization
\[
N_WU=\bigcup_{w\in W}\operatorname{st}_w U
     =\bigcup_{v\in V(U[W])}\operatorname{st}_v U,
\]
where \(U[W]\subset U^\circ\) is the prescribed induced subcomplex, together with the required strong deformation-retraction compatibility between \(N_WU\), \(U[W]\), and the corresponding neighbourhood
\[
N_W\Delta=\bigcup_{w\in W}\operatorname{st}_w\Delta.
\]
These identities must hold in one common triangulated realization, not merely up to matching Euler characteristics.

Condition (2): the restriction of \(N_WU\) to \(\partial U\) is a regular neighbourhood in \(\partial U\).

Condition (3): if \(w\) is the terminal vertex of \(W\) and \(W'=W\setminus\{w\}\), then
\[
U_w=(\operatorname{lk}_w U)\cap(\partial U\cup N_WU)
\]
is a regular-neighbourhood submanifold in \(\operatorname{lk}_w U\), and its complement \(CU_w\) is a regular neighbourhood homotopy equivalent to
\[
(\operatorname{lk}_w U)\cap(\Delta-W').
\]

Condition (4): the envelope identity in degree \(k\),
\[
\mathcal A^k(U)=\mathcal A^k(\Delta).
\]

Therefore:
\[
\boxed{\text{railway in §7.1}=(U,\Delta,\prec)\text{ satisfying (1)--(4)}}
\]
and
\[
\boxed{\text{métro in §7.1}=U\text{ satisfying (1)--(3)}.}
\]

In particular, Condition (4) is a railway/envelope requirement; it is not part of the three-condition definition of a métro in §7.1.

## 3. Octavian and hereditary are further qualifiers

In §7.1, “octavian” adds topological simplicity:
\[
N_{W'}U\text{ is }(k-2)\text{-acyclic},
\qquad
U\setminus N_{W'}U\text{ is }(k-2)\text{-acyclic},
\]
for the prescribed initial segments.

“Hereditary” is a further recursive condition: at each terminal vertex, the link piece \(U_w\) must itself be a hereditary métro of degree \(k-1\) in the corresponding vertex link, with the required compatibility of the preceding initial segment.

These words are not synonyms for “eight-state”, “two tetrahedra”, or a local link being a sphere. In particular, the two Jitterbug tetrahedra in the Q6 trigram fibres do not establish octavianity.

## 4. The manifold version in §9.3

Section 9.3 changes the last, octavian homology conditions by using maps into the ambient manifold \(M\). It retains Conditions (1)–(4) for a railway and replaces (5)–(6) by:

\[
(5')\quad H_i(N_{W'}U;\mathbb Q)\longrightarrow H_i(M;\mathbb Q)
\quad\text{is injective for }i\le k-2,
\]
and
\[
(6')\quad H_i(C_{W'};\mathbb Q)\longrightarrow H_i(M;\mathbb Q)
\quad\text{is injective for }i\le k-2,
\]
where \(C_{W'}\) is the complementary manifold piece specified there.

The §9.3 definition then calls a codimension-zero métro in \(M\) one satisfying Conditions (1)–(3), (5′), and (6′). The explicit list omits Condition (4). Accordingly, the correct bookkeeping is:

- a **railway** carries the envelope condition (4);
- a **métro** carries the geometric conditions (1)–(3);
- a **manifold métro** additionally carries the ambient homology-injection conditions (5′)–(6′);
- the envelope identity must be separately recorded when the proof needs the full railway, and must not be silently inferred from the métro definition.

This distinction follows the explicit definitions in §§7.1 and 9.3; it is not a metaphorical distinction.

## 5. Q6: two separate applications

### Track A: genus-129 3-manifold double

\[
M_3=D(H)\cong\#^{129}(S^1\times S^2),\qquad
\Delta=K,\quad \dim K=1,\quad d=4,\quad k=2.
\]
The ambient injection conditions stop at
\[
k-2=0.
\]
Thus the homological métro gate is \(H_0\)-injectivity. The existing cubical block/handle model provides a candidate geometric system and connectedness checks, but the complete star-based railway, Conditions (1)–(3), hereditary terminal-link equivalences, envelope, and Lefschetz algebra remain separate proof obligations.

### Track B: six-dimensional sphere and cubical 2-skeleton

\[
M_6=D([0,1]^6)\cong S^6,\qquad
\Delta=[0,1]^{6\,(2)},\quad \dim\Delta=2,\quad d=7,\quad k=3.
\]
The ambient injection conditions stop at
\[
k-2=1.
\]
Since \(H_1(S^6;\mathbb Q)=0\), every actual neighbourhood and complementary piece in the required filtration must have vanishing \(H_1\):
\[
H_1(N_{W'}U;\mathbb Q)=H_1(C_{W'};\mathbb Q)=0.
\]
A connectedness-only test cannot certify this gate.

The target Lefschetz maps for this \(d=7\) application are
\[
\ell^7:B^0(M_6)\to B^7(M_6),\quad
\ell^5:B^1(M_6)\to B^6(M_6),
\]
\[
\ell^3:B^2(M_6)\to B^5(M_6),\quad
\ell:B^3(M_6)\to B^4(M_6).
\]

The local link screens and core homology calculations are not a construction of one global codimension-zero métro. In particular, they do not prove the simultaneous star-union identities, strong deformation retractions, terminal complementary-link homotopy equivalences, or the actual inclusion maps (5′)–(6′).

## 6. Non-transfer rules for the Q6 register

1. The 3D \(H_0\) gate does not imply the 6D \(H_0+H_1\) gate.
2. A local link sphere/disk recognition does not construct the global métro.
3. Connected prefixes do not prove Condition (1)'s strong deformation retractions.
4. A métro satisfying (1)–(3) does not by itself prove the railway envelope identity (4).
5. The Jitterbug tetrahedra are separate local geometric data and do not prove octavianity.
6. No Theorem 9.2 application is marked proved until the required global PL and algebraic conditions are established.

## 7. Immediate next construction

For each target independently, freeze:
1. the ambient triangulation and the tabula as an actual induced subcomplex;
2. one codimension-zero PL métro \(U\) in that triangulation;
3. all prefix star unions and their strong deformation-retraction certificates;
4. boundary regular-neighbourhood certificates;
5. terminal link pieces and complementary homotopy equivalences;
6. exact rational chain maps for (5′)–(6′);
7. separately, the degree-\(k\) envelope equality (4) wherever the railway transfer requires it.

Only after these geometric certificates are attached to the same triangulation should the corresponding Artinian/socle and Lefschetz calculations be promoted.

## References

- K. Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, §7.1, pp. 57–58.
- Ibid., §9.3, pp. 80–81.
- https://arxiv.org/abs/1812.10454
