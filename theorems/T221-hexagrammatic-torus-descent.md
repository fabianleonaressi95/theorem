# T221 — Exact hexagrammatic descent to the Kähler 3-torus

**Status:** EXACT FINITE ALGEBRA / CLASSICAL TORUS COHOMOLOGY  
**Depends on:** [T212](T212-torus-lefschetz.md), [T220](T220-kahler-torus-q6-bridge.md), [TSMR-C-I](TSMR-C-I_iching_golden_q6_lift.md)  
**Purpose:** determine precisely which parts of the two-trigram Walsh decomposition are retained by the opposite-face quotient, and distinguish literal descent from cohomological realization.

## 1. Cubical quotient chain map

Write the six coordinates as three lower-trigram coordinates and three upper-trigram coordinates:
\[
I^6=I^3_{\rm inf}\times I^3_{\rm sup},\qquad
T^6=(I^3/\partial_{\rm opp})_{\rm inf}\times
(I^3/\partial_{\rm opp})_{\rm sup}.
\]
Here opposite endpoints in each coordinate are identified. The quotient map is \(q:I^6\to T^6\).

A cubical \(k\)-cell of \(I^6\) is specified by a free-axis set \(S\subseteq\{1,\ldots,6\}\), \(|S|=k\), and a choice \(\epsilon\in\{0,1\}^{S^c}\) of fixed endpoints. Orient every cell by increasing coordinate order. Define
\[
q_k:C_k(I^6;\mathbb Z)\longrightarrow C_k(T^6;\mathbb Z),
\qquad e_{S,\epsilon}\longmapsto e_S.
\]
There are \(\binom 6k2^{6-k}\) source cells and \(\binom 6k\) target cells. The cubical boundary of \(e_{S,\epsilon}\) has, for each free axis, two opposite facets. Their images under \(q_{k-1}\) are the same target cell with opposite signs. Hence
\[
q_{k-1}\partial=\partial q_k=0.
\]
The target cellular differential is zero, and \(q_*\) is a surjective chain map. Its degreewise kernel dimensions are
\[
\dim\ker q_k=\binom 6k(2^{6-k}-1),
\]
namely \(63,186,225,140,45,6,0\) for \(k=0,\ldots,6\). These are exact cell-count identities.

The quotient has one cell for each free-axis set, hence Betti numbers \(\binom 6k\) and cohomology algebra \(\Lambda^*\langle a_1,\ldots,a_6\rangle\), as in T212.

## 2. Walsh decomposition of the 64 hexagrams

Identify the 64 vertices with \(x=(x_1,\ldots,x_6)\in\{0,1\}^6\), with \(x_1,x_2,x_3\) the lower trigram and \(x_4,x_5,x_6\) the upper trigram. For \(S\subseteq[6]\), define the Walsh character
\[
\chi_S(x)=(-1)^{\sum_{j\in S}x_j}.
\]
These 64 characters are an orthogonal basis of functions on the vertices. Put
\[
V_{\rm inf}=\operatorname{span}\{\chi_S:\varnothing\ne S\subseteq\{1,2,3\}\},
\quad
V_{\rm sup}=\operatorname{span}\{\chi_S:\varnothing\ne S\subseteq\{4,5,6\}\}.
\]
Then the exact two-trigram splitting is
\[
\mathbb R^{64}=\mathbf1\oplus V_{\rm inf}\oplus V_{\rm sup}
\oplus(V_{\rm inf}\otimes V_{\rm sup}),
\qquad 64=1+7+7+49.
\]
The 49-dimensional term is the mixed sector; its basis consists of \(\chi_{S\cup R}=\chi_S\chi_R\), with nonempty lower \(S\) and nonempty upper \(R\).

## 3. What descends as a vertex function

A function on \(T^6\)'s single 0-cell pulls back to a constant function on the 64 cube vertices. Therefore the vertex-level pullback has image exactly \(\mathbf1\). Equivalently, the quotient identifies all 64 vertices and kills the 63-dimensional mean-zero subspace:
\[
\ker(q_0:\mathbb R^{64}\to\mathbb R)=
V_{\rm inf}\oplus V_{\rm sup}\oplus
(V_{\rm inf}\otimes V_{\rm sup}).
\]
Thus none of the 7, 7, or 49 sectors descends literally as a nonconstant function on quotient vertices. This is a statement about degree zero only; it does not say that their coordinate information cannot represent higher-degree torus classes.

## 4. The six singleton Walsh modes encode the six torus periods

Let \(u_j(x)=x_j\) be the \(j\)-th coordinate function on the cube vertices. Since
\[
u_j=\frac{1-\chi_{\{j\}}}{2},
\]
its nonconstant Walsh component is precisely the singleton character \(\chi_{\{j\}}\).

Let \(\alpha_j\) be the torus cellular 1-cochain that takes value \(1\) on the positively oriented \(j\)-th circle edge. Its pullback \(q^*\alpha_j\) takes value \(1\) on every cube edge parallel to axis \(j\) and zero on other axes. On the cube,
\[
q^*\alpha_j=du_j.
\]
Consequently the six singleton Walsh modes are exactly the six vertex potentials whose coboundaries are the pullbacks of the six torus period generators. They split canonically by the coordinate product:
\[
\operatorname{span}\{\chi_1,\chi_2,\chi_3\}
\oplus
\operatorname{span}\{\chi_4,\chi_5,\chi_6\}
\cong H^1(T^3_{\rm inf})\oplus H^1(T^3_{\rm sup}).
\]
This is the precise surviving \(3+3\) structure. It is not a surviving 6-dimensional subspace of \(H^0(T^6)\): the characters are potentials on the covering cube, while their coboundaries represent the torus 1-periods.

Within each 7-dimensional trigram fluctuation sector, exactly the three singleton Walsh directions furnish these coordinate potentials. The four weight-2/weight-3 Walsh directions in that factor do not furnish additional independent torus 1-periods.

## 5. The mixed 49 sector: a canonical 9-dimensional cohomological part

For \(i\in\{1,2,3\}\) and \(j\in\{4,5,6\}\), the products
\[
\chi_{\{i\}}\chi_{\{j\}}=\chi_{\{i,j\}}
\]
are the nine mixed singleton-pair Walsh characters. They are the tensor-product part
\[
U_{\rm inf}\otimes U_{\rm sup}\subset
V_{\rm inf}\otimes V_{\rm sup},
\qquad
U_{\rm inf}=\operatorname{span}\{\chi_1,\chi_2,\chi_3\},\
U_{\rm sup}=\operatorname{span}\{\chi_4,\chi_5,\chi_6\}.
\]
Under the coordinate-potential correspondence of §4, their pairwise products generate the nine mixed degree-two classes
\[
\{a_i\wedge a_j:1\le i\le3,\ 4\le j\le6\}
\subset H^2(T^6),
\]
which form \(H^1(T^3_{\rm inf})\otimes H^1(T^3_{\rm sup})\), of dimension \(3\cdot3=9\).

Thus the exact dimension-level correspondence is
\[
49= (3\cdot3)+(3\cdot4)+(4\cdot3)+(4\cdot4),
\qquad
\boxed{49\longrightarrow 9}
\]
for the mixed degree-two cohomological channel selected by the two coordinate-period factors. The remaining 40 mixed Walsh directions do not produce additional independent mixed \(H^2\) periods under this construction. This is a specified projection/realization, not a claim that the entire 49-dimensional representation is a quotient representation on torus cohomology.

Together, the six degree-one periods and their exterior products give
\[
H^*(T^6)=\Lambda^*(A\oplus B),\qquad
\dim A=\dim B=3.
\]
In degree \(k\),
\[
H^k(T^6)=\bigoplus_{p+q=k}\Lambda^pA\otimes\Lambda^qB,
\]
with dimensions \(1,6,15,20,15,6,1\). In particular degree two splits as \(3+9+3\), and degree three as \(1+9+9+1\).

## 6. Exact conclusion and limits

**Proved by the explicit cubical construction and exterior algebra:**
1. The opposite-face quotient chain map has the stated kernel dimensions and induces the torus cell structure.
2. Only the constant sector descends as a vertex function.
3. The six singleton Walsh modes, three from each trigram, are the coordinate potentials for the six torus period generators.
4. Their nine cross-products give the mixed \(3\times3\) component of \(H^2(T^6)\).
5. The resulting graded cohomology has the \(3+3\) product decomposition and the Betti numbers in T212.

**Not proved here:**
1. That all 7-dimensional fluctuation sectors, or the full 49-dimensional mixed sector, descend as invariant representations of the full symmetry group \(G_0\).
2. A canonical equivariant map from the full 64-state I Ching/TSMR Markov dynamics to torus cohomology.
3. That the golden scalar observable or its 33-value collision quotient is compatible with the torus quotient or is Markov-lumpable.
4. Survival of the PSU throat class or the T208 primal/dual Hodge-star structure.
5. The Adiprasito face-ring realization of Theorem 9.2.

**Verdict:** the toroidal quotient erases the nonconstant hexagram labels at the vertex level, but retains a precise coordinate shadow: \(3+3\) singleton modes become the six torus periods, and their nine cross-products realize the mixed \(3\times3\) part of the 49-sector in degree two. This is a chain/cohomology statement, not a descent of the entire 64-state representation.
