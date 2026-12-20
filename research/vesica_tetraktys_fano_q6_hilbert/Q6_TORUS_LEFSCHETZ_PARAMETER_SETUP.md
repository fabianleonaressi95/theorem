# Explicit parameter system and exact Lefschetz witness for the Csaszar torus

Let \(\Delta\) be the 7-vertex Csaszar triangulation with facets the
mod-7 translates of \(\{0,1,3\}\) and \(\{0,2,3\}\). Work over
\(\mathbb Q\) and put
\[
R=\mathbb Q[\Delta]=\mathbb Q[x_0,\ldots,x_6]/I_\Delta.
\]

Choose
\[
\theta_0=\sum_{i=0}^6x_i,\quad
\theta_1=\sum_{i=0}^6i\,x_i,\quad
\theta_2=\sum_{i=0}^6i^2x_i.
\]
For every facet \(\{i,j,k\}\), the restriction determinant is
\((j-i)(k-i)(k-j)\ne0\). Thus the restrictions are invertible on
all 14 facets and these forms are an exact l.s.o.p.

## Artinian quotient

Set \(A=R/(\theta_0,\theta_1,\theta_2)\). Solving the three parameter
equations gives
\[
\begin{aligned}
x_4&=-15y_0-10y_1-6y_2-3y_3,\\
x_5&=24y_0+15y_1+8y_2+3y_3,\\
x_6&=-10y_0-6y_1-3y_2-y_3,
\end{aligned}
\]
where \(y_i=x_i\) for \(0\le i\le3\). Hence \(A_1\) has basis
\(y_0,y_1,y_2,y_3\), and \(A_2\) has the ten quadratic monomials in
these variables.

The 21 nonface cubic relations become a \(21\times20\) matrix over
\(\mathbb Q\) of rank 19. Thus \(\dim A_3=1\), and
\[
\operatorname{Hilb}(A;t)=1+4t+10t^2+t^3.
\]

## Interior socle

The exact pairing \(A_1\times A_2\to A_3\) has matrix size \(4\times10\)
and rank 4. Its right kernel is the six-dimensional degree-2 interior
socle; the degree-1 interior socle is zero. Quotienting by this socle
gives
\[
\operatorname{Hilb}(B;t)=1+4t+4t^2+t^3.
\]

## Explicit Lefschetz class

Take \(\ell=y_0+y_1+y_2+y_3\). Normalize the top degree by
\[
[y_0y_1y_3]=1.
\]
The induced symmetric pairing matrix is
\[
Q_\ell=
\begin{pmatrix}
-\frac{181}{1200}&\frac3{10}&-\frac18&0\\
\frac3{10}&-\frac{89}{300}&-\frac7{10}&1\\
-\frac18&-\frac7{10}&\frac{103}{48}&-1\\
0&1&-1&-\frac83
\end{pmatrix}.
\]
The exact certificates are
\[
\det Q_\ell=\frac{20401}{2592000}\ne0,\qquad
\deg(\ell^3)=-\frac{1211}{600}\ne0.
\]
Therefore \(\ell:B^1\to B^2\) and
\(\ell^3:B^0\to B^3\) are isomorphisms for this fixed l.s.o.p. and
this fixed rational linear form.

## Relation to Adiprasito's theorem

Adiprasito's Theorem 9.2 is a generic/open-dense statement. The
calculation gives a direct exact witness for the chosen parameter
system; it does not separately prove that this point belongs to the
specific open-dense locus invoked in the theorem. The required rational
geometric-realization hypotheses for a direct geometric application
must also be checked separately.

The result does not identify this quotient with the independent
Q6 representation quotient \(6+6+6+6+36\), and it does not establish
an optical or physical realization.

## Reproducibility

The exact computation is implemented in
scripts/audits/q6_torus_lefschetz_exact_witness.py.
GitHub Actions passed on commit
b00c73156e9dc629d93181beaaa5c5dabf4c7fc8 (push run 50683703043
and pull-request run 50683709471). The uploaded certificate is
q6-torus-lefschetz-exact-rational-witness, artifact ID 17389556017.
