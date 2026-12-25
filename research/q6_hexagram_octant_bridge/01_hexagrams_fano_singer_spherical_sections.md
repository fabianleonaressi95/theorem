# Hexagrams, Q6, octants, and finite projective geometry

**Status: OPEN research bridge.** The coordinate identifications and the octant-section criterion below are exact. The proposed global synthesis with Pappus, Desargues, Fano, and Singer is a program of equivariant maps, not a theorem asserting that all these geometries are identical.

## 1. Six binary lines are the 64 vertices of Q6

Encode each yin/yang line by a bit in \(\mathbb F_2\). An ordered hexagram is therefore a word
\[
h=(b_1,b_2,b_3,b_4,b_5,b_6)\in\mathbb F_2^6.
\]
Splitting the lower and upper trigrams gives the canonical product decomposition
\[
\mathbb F_2^6
=\underbrace{\mathbb F_2^3}_{\text{lower trigram}}
\times
\underbrace{\mathbb F_2^3}_{\text{upper trigram}}.
\]
Consequently the 64 hexagrams are exactly the vertices of the 6-cube \(Q_6\), with Hamming adjacency corresponding to changing one line. This is the same product set used in the Q6 representation audit:
\[
Q_6=\mathbb F_2^3\times\mathbb F_2^3.
\]
The two factors must remain distinguished: they are not automatically one and the same three-dimensional coordinate system.

## 2. From a trigram to an octant

For a trigram \(t=(b_1,b_2,b_3)\), define its sign vector
\[
\epsilon(t)=((-1)^{b_1},(-1)^{b_2},(-1)^{b_3})\in\{\pm1\}^3.
\]
This is a bijection between the eight trigrams and the eight sign octants of \(\mathbb R^3\). The associated closed spherical octant is
\[
\mathcal O_\epsilon
=\{x\in S^2:\epsilon_i x_i\geq0,\ i=1,2,3\}.
\]
Thus a hexagram determines an ordered pair of octants,
\[
h=(t_-,t_+)\longmapsto
(\mathcal O_{\epsilon(t_-)},\mathcal O_{\epsilon(t_+)}).
\]
There are \(8\times8=64\) such ordered pairs, in bijection with the 64 hexagrams.

**Important distinction.** A single point of \(S^2\) has only three sign coordinates and hence records one trigram, not a full six-line hexagram. To represent the full hexagram geometrically one must retain both trigram factors (for example as a pair of octant labels, or through an explicitly specified coupling/diagonal map). Any collapse from the pair to one octant is extra structure and must be stated and tested for equivariance.

## 3. Exact relation with the Fano plane

The nonzero vectors of \(\mathbb F_2^3\) are the seven points of
\[
\mathrm{PG}(2,2).
\]
Its lines are the two-dimensional linear subspaces of \(\mathbb F_2^3\); each line contains three points, each point lies on three lines, and there are seven lines. This is the Fano plane.

The zero vector is not a projective point. Therefore the eight trigrams split canonically as
\[
\mathbb F_2^3=\{0\}\sqcup(\mathbb F_2^3\setminus\{0\})
=\{\text{zero trigram}\}\sqcup\{\text{seven Fano points}\}.
\]
The seven nonzero sign octants inherit the Fano-point labels through the bit/sign bijection. This is a labeling correspondence; it does not make the spherical octants themselves the Fano lines or points as incidence-geometric objects.

The group \(\mathrm{GL}(3,2)\) acts on the seven nonzero vectors and preserves Fano incidence. A Singer subgroup is cyclic of order
\[
2^2+2+1=7
\]
and acts regularly on the seven points (and, dually, on the seven lines). This is the precise finite-projective component of the proposed bridge.

## 4. Where Desargues and Pappus enter

- **Desargues:** \(\mathrm{PG}(2,2)\) is a Desarguesian projective plane, since it is defined over the field \(\mathbb F_2\). The theorem is an incidence theorem in this finite plane; it is not a metric statement about Euclidean octants or spherical sections.
- **Pappus:** the general Pappus theorem belongs naturally to projective planes over commutative fields. In the very small plane \(\mathrm{PG}(2,2)\), many textbook Pappus configurations collapse or become degenerate. A nondegenerate Pappus comparison should therefore be made in \(\mathrm{PG}(2,q)\) with a sufficiently large field, and connected to the Fano case by an explicitly defined subgeometry or specialization—not by silently assuming a nondegenerate six-point configuration exists in the Fano plane.
- **Singer:** the order-seven cyclic action is intrinsic to the Fano plane. Its action on the seven nonzero trigram labels is a natural candidate symmetry to compare with the cyclic orderings used in the geometric construction.

The research task is to write down the actual maps and commuting diagrams between these actions. Similar cardinalities or visual arrangements alone do not prove an incidence-preserving or equivariant identification.

## 5. Hyperplane sections of the sphere and the eight octants

Let \(n=(n_1,n_2,n_3)\in S^2\) be generic (all \(n_i\ne0\)), and let
\[
\Pi(n,c)=\{x\in\mathbb R^3:n\cdot x=c\},\qquad 0<c<1.
\]
The plane cuts the unit sphere in a circle. Count an octant only when the section has a two-dimensional relative interior in that spherical octant; contacts confined to an edge or vertex are not counted.

After flipping coordinate signs, assume \(a_i=|n_i|>0\). Octants whose signs are mixed relative to \(n\) are indexed by nonempty proper subsets \(A\subsetneq\{1,2,3\}\), where \(A\) is the set of positive coefficients in the signed linear form. Such an octant is crossed with interior exactly when
\[
c^2<\sum_{i\in A}a_i^2.
\]
The fully aligned octant is crossed with interior exactly when
\[
c>\min(a_1,a_2,a_3),
\]
and the fully opposed octant is not crossed for \(c>0\). Hence the exact generic count is
\[
N(n,c)=
\sum_{\varnothing\ne A\subsetneq\{1,2,3\}}
\mathbf 1\!\left(c^2<\sum_{i\in A}n_i^2\right)
+\mathbf 1\!\left(c>\min_i|n_i|\right).
\]
In particular \(N(n,c)\leq6\). For \(c=0\), a generic central plane meets exactly six octants with two-dimensional relative interior. Boundary coincidences (some \(n_i=0\), or equality at a threshold) must be treated separately.

## 6. Conditional distribution under a specified measure

If \(n\) is uniform on \(S^2\) and \(c\) is independent and uniform on \((-1,1)\), the probability law is well-defined. By sign symmetry it suffices to take \(u=|c|\) uniform on \([0,1]\).

Put \(p_i=n_i^2\), and sort them as \(a\leq b\leq d\). Since \(p_1+p_2+p_3=1\), the smallest singleton threshold and the fully aligned-octant threshold cancel in the count, away from a measure-zero equality:
\[
N=1+
\mathbf1\{u^2<b\}+\mathbf1\{u^2<d\}
+\mathbf1\{u^2<1-a\}
+\mathbf1\{u^2<1-b\}
+\mathbf1\{u^2<1-d\}.
\]
Let \(r_1\leq\cdots\leq r_5\) be the sorted list
\[
\{b,d,1-a,1-b,1-d\},\qquad s_j=\sqrt{r_j}.
\]
Conditionally on \(n\), the probabilities are therefore
\[
\begin{aligned}
\Pr(N=6\mid n)&=s_1,\\
\Pr(N=5\mid n)&=s_2-s_1,\\
\Pr(N=4\mid n)&=s_3-s_2,\\
\Pr(N=3\mid n)&=s_4-s_3,\\
\Pr(N=2\mid n)&=s_5-s_4,\\
\Pr(N=1\mid n)&=1-s_5.
\end{aligned}
\]
Averaging these expressions over \(n\) gives an exact integral representation of the distribution \(P_3(k)\). No closed-form evaluation of those integrals is claimed here.

The conditional mean has the exact reduction
\[
\mathbb E[N]
=\frac52+\frac{3\pi}{4}
-\mathbb E\!\left[\min(|n_1|,|n_2|,|n_3|)\right],
\]
where \(n\) is uniform on \(S^2\). Any decimal value obtained by Monte Carlo must be labeled NUMERIC, not exact.

## 7. Lift back to the 64 hexagrams

The octant count is a trigram-level observable. For a full hexagram \(h=(t_-,t_+)\), one may define, for example,
\[
N_-(h;n,c)=N(\epsilon(t_-),n,c),\qquad
N_+(h;n,c)=N(\epsilon(t_+),n,c),
\]
or a joint observable \(F(N_-,N_+)\). The choice of \(F\) is part of the model, not a consequence of the bit encoding.

The Q6 product action \(\mathrm{GL}(3,2)\times\mathrm{GL}(3,2)\) acts separately on the two trigram factors. The sign-octant realization is not automatically equivariant for the full linear group: coordinate sign changes and arbitrary elements of \(\mathrm{GL}(3,2)\) are different actions. An equivariant realization must specify the representation on the geometric target and prove the intertwining identity.

## 8. Proof obligations / next checkpoints

1. **PROVED (elementary encoding):** six binary lines are \(\mathbb F_2^6=\mathbb F_2^3\times\mathbb F_2^3\), giving 64 ordered pairs of trigrams.
2. **PROVED (finite incidence):** the seven nonzero vectors of \(\mathbb F_2^3\) with two-dimensional subspaces form \(\mathrm{PG}(2,2)\), the Fano plane; \(\mathrm{GL}(3,2)\) preserves incidence.
3. **PROVED (section criterion):** the formula for \(N(n,c)\) holds for generic \(n\) and \(0<c<1\), with the stated interior-count convention.
4. **OPEN:** construct an incidence- or action-preserving map linking the spherical section data to the Fano incidence structure.
5. **OPEN:** compare the Singer \(C_7\) action with the cyclic orderings in the Pappus/Desargues constructions already present in the project; compute stabilizers and orbit data rather than relying on diagrams.
6. **OPEN:** define the two-factor lift from one-trigram observables to all 64 hexagrams and prove the required equivariance.
7. **OPEN:** formalize the finite statements in Lean and add an independent executable certificate for the exact octant count. No Lean compilation or CI result is asserted by this document.

## References / conventions

- The finite projective plane \(\mathrm{PG}(2,2)\) is used with points as one-dimensional subspaces and lines as two-dimensional subspaces of \(\mathbb F_2^3\). Over \(\mathbb F_2\), each nonzero vector is its own projective point.
- The Q6 repository convention is \(Q_6=\mathbb F_2^3\times\mathbb F_2^3\), with the two factors kept distinct.
- This note records a research bridge and proof obligations; it does not claim that Pappus, Desargues, Fano, Singer, spherical octants, and the 64 hexagrams are one identical structure.
