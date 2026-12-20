# Q6 / torus face-ring bridge: exact combinatorial and Lefschetz audit

## 1. Concrete triangulation

Use the 7-vertex Csaszar triangulation. Vertices are \(\mathbb Z/7\mathbb Z\), and its 14 facets are the translates of \(\{0,1,3\}\) and \(\{0,2,3\}\):
\[
F=\{\{i,i+1,i+3\},\{i,i+2,i+3\}:i\in\mathbb Z/7\}.
\]
All indices are modulo 7. The 1-skeleton is \(K_7\): 21 edges, each in exactly two facets. Every vertex link is a connected 6-cycle. Thus the complex has \(7-21+14=0\) Euler characteristic and is the classical 7-vertex triangulated torus.

## 2. Stanley–Reisner face ring

Over \(\mathbb Q\), define
\[
R=\mathbb Q[\Delta]=\mathbb Q[x_0,\ldots,x_6]/I_\Delta,\qquad
I_\Delta=(x_ax_bx_c:\{a,b,c\}\notin F).
\]
Since every pair is an edge, the minimal nonfaces are exactly the 21 triples that are not facets. The Krull dimension is 3. The face-ring h-vector is
\[
h(\Delta)=(1,4,10,-1).
\]
The negative final entry matters: this is not the Cohen–Macaulay face ring of a sphere.

## 3. Explicit l.s.o.p.

Choose
\[
\theta_0=\sum_{i=0}^6x_i,\quad
\theta_1=\sum_{i=0}^6i\,x_i,\quad
\theta_2=\sum_{i=0}^6i^2x_i.
\]
For every facet \(\{i,j,k\}\), the restriction determinant is
\[
(j-i)(k-i)(k-j)\ne0.
\]
All 14 restrictions are checked exactly. Put \(A=R/(\theta_0,\theta_1,\theta_2)\).

Eliminating \(x_4,x_5,x_6\) gives
\[
\begin{aligned}
x_4&=-15y_0-10y_1-6y_2-3y_3,\\
x_5&=24y_0+15y_1+8y_2+3y_3,\\
x_6&=-10y_0-6y_1-3y_2-y_3,
\end{aligned}
\]
where \(y_i=x_i\) for \(0\le i\le3\). Consequently \(A_1\) has basis \(y_0,\ldots,y_3\) and \(A_2=\operatorname{Sym}^2(A_1)\) has dimension 10.

The 21 squarefree nonface cubics become a \(21\times20\) rational relation matrix in \(\operatorname{Sym}^3(\mathbb Q^4)\), of exact rank 19. Hence
\[
\operatorname{Hilb}(A;t)=1+4t+10t^2+t^3.
\]

## 4. Interior socle and quotient \(B\)

The exact multiplication pairing \(A_1\times A_2\to A_3\) is a \(4\times10\) matrix of rank 4. Its right kernel is the degree-2 interior socle, of dimension 6. The degree-1 interior socle is zero. Thus
\[
\operatorname{Hilb}(B;t)=1+4t+4t^2+t^3,\qquad B=A/\operatorname{Soc}^{\circ}(A).
\]

This agrees with the homological dimension calculation: for the torus,
\(\widetilde\beta_0=0\), \(\widetilde\beta_1=2\), and
\(\widetilde\beta_2=1\). Schenzel's formula gives
\(\operatorname{Hilb}(A;t)=1+4t+10t^2+t^3\), while Adiprasito
Proposition 3.9 predicts the interior-socle dimensions \(0,6\) in
degrees 1 and 2.

## 5. Explicit fixed-parameter Lefschetz witness

In the basis \(y_0,\ldots,y_3\), take
\[
\ell=y_0+y_1+y_2+y_3.
\]
Using the top-degree normalization \([y_0y_1y_3]=1\), the symmetric
matrix representing \(B^1\xrightarrow{\ell}B^2\) under the perfect
pairing is
\[
Q_\ell=
\begin{pmatrix}
-\frac{181}{1200}&\frac3{10}&-\frac18&0\\
\frac3{10}&-\frac{89}{300}&-\frac7{10}&1\\
-\frac18&-\frac7{10}&\frac{103}{48}&-1\\
0&1&-1&-\frac83
\end{pmatrix}.
\]
Its exact determinant and the top multiplication scalar are
\[
\det Q_\ell=\frac{20401}{2592000}\ne0,\qquad
\deg(\ell^3)=-\frac{1211}{600}\ne0.
\]
Therefore the two fixed-parameter maps
\[
\ell:B^1\longrightarrow B^2,\qquad
\ell^3:B^0\longrightarrow B^3
\]
are isomorphisms, with ranks 4 and 1 respectively. This is an
**EXACT_RATIONAL_WITNESS** for the displayed l.s.o.p. and \(\ell\).

## 6. Scope and caveats

Adiprasito's Theorem 9.2 is a generic/open-dense theorem. The exact
calculation above proves the Lefschetz maps for this particular
parameter system and this particular \(\ell\); it does not separately
identify the parameter system as a point in the theorem's generic
open-dense locus. Nor does the combinatorial calculation alone verify
every rational geometric-realization hypothesis needed for a direct
geometric application of that theorem.

The separate Q6 quotient decomposition
\[
60=6+6+6+6+36
\]
is a representation-theoretic result from the GAP audit. No
isomorphism between it and a graded component or quotient of the
Csaszar face ring is asserted. The optical/physiological interpretation
also remains open.

## 7. Reproducibility and status

- Triangulation, face counts, vertex links, and face-ring presentation: **EXACT_COMBINATORIAL**.
- Vandermonde l.s.o.p. and Artinian dimensions: **EXACT_RATIONAL**.
- Interior-socle dimension and exact rational Lefschetz witness: **EXACT_RATIONAL_WITNESS**.
- GitHub Actions push run 50683703043 and pull-request run 50683709471: **SUCCESS**.
- Artifact: q6-torus-lefschetz-exact-rational-witness (ID 17389556017).
- Direct geometric application of Theorem 9.2: **CONDITIONAL/OPEN** pending realization hypotheses.
- Comparison with Q6's 60-dimensional GAP quotient and physical interpretation: **OPEN**.

Run: python scripts/audits/q6_torus_lefschetz_exact_witness.py.
The script writes audits/Q6_TORUS_LEFSCHETZ_EXACT_WITNESS.json.
