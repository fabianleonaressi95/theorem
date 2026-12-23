# T326 — Adiprasito–Giesler bridge on an elliptic torus

**Status:** exact finite Artinian/Lefschetz input inherited from the toroidal 4×3 audit; exact Newton-polygon and Fermat-cubic checks added here. The comparison map between the two algebras remains **OPEN**.

## 1. The common topological carrier

Let M₄,₃ be the periodic 4×3 triangulation used by the existing Adiprasito torus audits. Its vertices are (j,i), j in Z/4, i in Z/3, and each periodic square is split along the same diagonal.

The exact incidence data are
\[
(f_0,f_1,f_2)=(12,36,24),\qquad \chi(M_{4,3})=12-36+24=0.
\]
Every edge belongs to two triangles, every vertex link is a single cycle, and the periodic orientation is coherent. Thus this is a closed connected orientable PL surface of genus one:
\[
M_{4,3}\cong_{\rm PL}T^2.
\]
The induced four-cycle C₄ on row i=0 is the subcomplex used by the existing stress/restriction computation.

## 2. Adiprasito side: the actual Theorem 9.2 degree

For a closed triangulated surface, d=3. Theorem 9.2 therefore has only k=1 in its Lefschetz range:
\[
\ell:\mathcal B^1(M_{4,3})\longrightarrow\mathcal B^2(M_{4,3}).
\]
It is important not to call the previously computed degree-two stress calculation itself an application of Theorem 9.2: that calculation is a direct exact audit of the Artinian/stress definitions. The generic Lefschetz witness is the separate k=1 computation.

The existing exact rational audits establish the following data for the specified l.s.o.p.:
- dim A¹=9, dim A²=15, dim A³=1;
- the degree-one interior socle vanishes, so B¹=A¹;
- the degree-two socle has dimension 6, so dim B²=15−6=9;
- the perfect multiplication pairing identifies B² with (A¹)*;
- an explicitly searched rational ℓ gives a symmetric 9×9 matrix Qℓ=(deg(xᵢxⱼℓ)) of nonzero determinant.

That one exact nonzero determinant proves that the determinant polynomial is not identically zero. Consequently the Lefschetz elements contain a Zariski-open dense subset of the admissible degree-one parameter space for this fixed reduction. The new workflow reruns the source audits rather than treating a copied dimension table as fresh evidence. This certifies the generic Lefschetz clause for the specified reduction; it does **not** by itself verify the separate biased Poincaré non-degeneracy clause for every squarefree monomial ideal in Theorem 9.2. T326 is therefore a partial, explicit Theorem 9.2 application, not a claim that the full theorem package has been discharged.

## 3. Giesler side: an explicit elliptic curve in the algebraic torus

Take
\[
\Delta=\operatorname{conv}\{(0,0),(3,0),(0,3)\}\subset\mathbb Z^2,
\qquad f(x,y)=1+x^3+y^3.
\]
The Laurent hypersurface Z_f={f=0} in (C*)² is nondegenerate:
- on the dense torus, f_x=3x² and f_y=3y² cannot vanish;
- each of the three edge polynomials has three simple roots in its one-dimensional torus;
- the vertex face polynomials are nonzero monomials.

Its closure in P² is the Fermat cubic
\[
E:\ X^3+Y^3+Z^3=0.
\]
The gradient (3X²,3Y²,3Z²) has no projective common zero, so E is smooth. A smooth plane cubic has genus
\[
g(E)=\frac{(3-1)(3-2)}2=1.
\]
The three coordinate lines meet E in three distinct points each, with no overlap at the coordinate vertices. Hence Z_f=E\setminus D, where |D|=9, and its smooth compactification is a genus-one curve, topologically T².

The Newton polygon gives the same genus count by Pick's formula:
\[
\operatorname{Area}(\Delta)=\frac92,\qquad
|\partial\Delta\cap\mathbb Z^2|=9,\qquad
|\operatorname{Int}(\Delta)\cap\mathbb Z^2|=1.
\]
For n=2, Giesler's mixed-Hodge/Jacobian identification (his equation (2)) concerns
\[
H^{2-k,k-1}(Z_f,\mathbb C)\cong R^k_{\mathrm{Int},f},
\quad k=1,2.
\]
The weight-one Hodge components of the punctured elliptic curve are H^{1,0}(E) and H^{0,1}(E), each one-dimensional. Thus the corresponding interior-Jacobian pieces have dimension one in these two degrees.

**Scope correction:** Giesler's infinitesimal Torelli theorem 1.4 in the 2026 article is stated for n≥4. It is not being invoked for this n=2 elliptic-curve example. The example uses the mixed-Hodge/interior-Jacobian identification, not the higher-dimensional ITT conclusion.

## 4. The decisive comparison: same genus, different algebras

The two constructions have the same underlying topological genus-one carrier, but their relevant graded pieces have different dimensions:
\[
\begin{array}{c|cc}
&\text{degree 1}&\text{degree 2}\\\hline
\text{Adiprasito }\mathcal B^*(M_{4,3})&9&9\\
\text{Giesler }R^*_{\mathrm{Int},f}&1&1
\end{array}
\]
Therefore there is **no degree-preserving vector-space isomorphism** between the full Adiprasito Lefschetz pieces and the corresponding Giesler interior-Jacobian pieces in this example.

This is not a contradiction between the theorems: they encode different structures. Adiprasito's B* is a socle-reduced face-ring algebra attached to a chosen PL triangulation and l.s.o.p.; Giesler's R_Int,f records weight-one Hodge components of a nondegenerate Laurent hypersurface. A homeomorphism of their compact genus-one carriers does not identify these algebras.

## 4A. Exact rank-one paired subquotient (T326 extension)

The 9-dimensional perfect pairing gives a precise rank-one construction without pretending that the full 9-dimensional Poincaré pairing descends to a quotient on both sides.

For the fixed l.s.o.p. and the certified free-column basis of \(A^1\), the nine basis classes are represented by vertex indices
\[
(2,3,5,6,7,8,9,10,11).
\]
Mark the first one, \(u=[x_{v_2}]\), and set
\[
L=\mathbb Q u\subset\mathcal B^1.
\]
The exact multiplication pairing identifies
\[
\mathcal B^2\cong(\mathcal B^1)^*.
\]
Let
\[
\operatorname{Ann}(L)=\{\beta\in\mathcal B^2:
\langle u,\beta\rangle=0\}.
\]
Since the pairing is perfect and \(L\) is a line, \(\dim\operatorname{Ann}(L)=8\), and
\[
\mathcal B^2/\operatorname{Ann}(L)\cong L^*
\]
is one-dimensional. Thus the paired subquotient is \(L\) and its dual quotient. This is not a quotient of both 9-dimensional spaces preserving the entire original pairing.

The exact audit constructs the \(9\times15\) multiplication matrix \(B\), verifies \(\operatorname{rank}_{\mathbb Q}B=9\) and \(\dim\ker B=6\), and solves \(B\beta=e_1\) over \(\mathbb Q\). In the certified 15-element degree-two quotient basis, one exact solution is
\[
\beta=(0,72,100,0,48,60,-7,8,0,0,0,0,39,0,0)^T.
\]
It satisfies
\[
B\beta=e_1,\qquad
\langle u,\beta\rangle=1,\qquad
\langle x_i,\beta\rangle=0\quad(i=2,\ldots,9).
\]
The annihilator has dimension 14 in \(A^2\), contains the 6-dimensional socle, and therefore has dimension 8 in \(\mathcal B^2\). The rank-one quotient has dimension \(9-8=1\).

On the Giesler side, the Fermat cubic has the nonzero holomorphic residue form
\[
\omega=\operatorname{Res}_{E}\frac{dx\wedge dy}{1+x^3+y^3}
=\frac{dx}{3y^2},
\]
interpreted as the global holomorphic one-form on its smooth projective compactification. Its conjugate spans \(H^{0,1}(E)\). Via Giesler's mixed-Hodge/Jacobian identification, choose the comparison isomorphisms by
\[
u\longmapsto\omega,\qquad
[\beta]\longmapsto
\frac{\overline{\omega}}{\int_E\omega\wedge\overline{\omega}}.
\]
The induced Hodge cup pairing is normalized to \(1\), matching the exact Artinian pairing \(\langle u,\beta\rangle=1\).

**Status and boundary.** The rank-one paired subquotient and its rational dual representative are **EXACT_CERTIFICATE** for the chosen l.s.o.p. and marked vertex. The Hodge-line comparison is an explicitly normalized, choice-dependent identification. It is not a canonical map independent of the marking, not an isomorphism of the full graded algebras, not a ring homomorphism, and not an infinitesimal Torelli theorem in dimension two. Compatibility with the period map under variation of the Laurent polynomial remains **OPEN**.

## 4B. One-parameter Hesse deformation: what varies and what stays rank one

The Fermat fiber is the member \(\lambda=0\) of the Hesse pencil
\[
E_\lambda:\ X^3+Y^3+Z^3-3\lambda XYZ=0.
\]
On the affine chart \(Z=1\), this is the Laurent-torus curve
\[
f_\lambda(x,y)=1+x^3+y^3-3\lambda xy=0.
\]
Its Newton polygon is the same triangle \(\Delta\), with the same unique interior lattice point. The residue generator is
\[
\omega_\lambda=\operatorname{Res}_{E_\lambda}
\frac{dx\wedge dy}{f_\lambda}
=\frac{dx}{3(y^2-\lambda x)}.
\]

The projective partial derivatives vanish simultaneously exactly when
\[
X^2=\lambda YZ,\quad Y^2=\lambda XZ,\quad Z^2=\lambda XY.
\]
A projective solution has all three coordinates nonzero; multiplying the equations gives \(\lambda^3=1\). Conversely, for \(\lambda^3=1\), \((X:Y:Z)=(1:1:\lambda^{-1})\) is singular. Hence the pencil is smooth precisely on \(\lambda^3\ne1\). In particular, it contains a smooth open one-parameter family through the Fermat cubic.

For this Hesse normalization, the classical elliptic invariant is
\[
j(E_\lambda)=
27\frac{\lambda^3(\lambda^3+8)^3}{(\lambda^3-1)^3}.
\]
This is a nonconstant rational function: \(j(E_0)=0\), while
\[
j(E_{1/2})=-\frac{7414875}{2744}.
\]
Thus the family is not isotrivial; its elliptic isomorphism class, and therefore its period data modulo the integral symplectic change of basis, genuinely vary.

What remains fixed is the **rank** of the Giesler weight-one pieces: every smooth fiber is a genus-one curve, so \(h^{1,0}=h^{0,1}=1\). The residue form supplies a fiberwise generator of \(H^{1,0}\), and its conjugate spans \(H^{0,1}\). The T326 Adiprasito line \(L=\mathbb Q u\) and its exact dual quotient remain fixed because the triangulation, l.s.o.p., and marked vertex have not been varied. Fiberwise one can normalize the Hodge pairing to one, but that normalization uses the fiber-dependent period integral.

**Conclusion.** This upgrades the comparison from one Fermat fiber to a rank-one comparison over the smooth Hesse parameter locus, but only fiberwise and after choices. The exact statement is: constant one-dimensional ranks on both sides, a non-isotrivial elliptic family on the Giesler side, and a fiberwise normalized pairing. A flat/canonical identification compatible with Gauss–Manin transport, monodromy, and the varying period map is still **OPEN**. In particular, this audit does not claim that the fixed rational Artinian line is a variation of Hodge structure.

## 4C. Projective discriminant and local monodromy of the Hesse pencil

Write the pencil projectively as
\[
\mathcal E_{[s:t]}:\quad
s(X^3+Y^3+Z^3)-3tXYZ=0,
\qquad [s:t]\in\mathbb P^1.
\]
Its discriminant is, up to a nonzero scalar,
\[
\Delta(s,t)=s^3(s^3-t^3)^3.
\]
There are exactly four singular parameters: \[0:1\] and the three points \[1:\zeta\] with \(\zeta^3=1\). Each discriminant zero has multiplicity three. The corresponding singular cubics are triangles of three lines; after resolving the nine base points of the pencil, these give four semistable fibers of Kodaira type \(I_3\). The elliptic fibration therefore has configuration \(I_3^4\).

For positively oriented local loops around the four punctures, the integral Gauss–Manin representation on \(H_1(E_\lambda,\mathbb Z)\) has local monodromies
\[
M_i\sim_{\mathrm{SL}_2(\mathbb Z)}
T^3,\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
\]
The conjugating matrices depend on the chosen paths; this is a local conjugacy statement, not four matrices in one common basis. The ordered product of the four local monodromies is the identity.

The exact audit certifies the homogeneous discriminant and its four triple zeros. The identification of the resolved fibers as \(I_3\) uses the standard semistable Kodaira/Picard–Lefschetz description of a triangle fiber. It does not compute explicit simultaneous integral matrices or the period matrix as a function of \(\lambda\).

This is a genuine monodromy-level result on the Giesler side. The fixed Adiprasito line has rank one and does not itself carry the rank-two integral local system \(H_1(E_\lambda,\mathbb Z)\). Therefore the current paired subquotient cannot yet be a flat Gauss–Manin comparison. A rank-two integral enhancement on the Adiprasito side, and a period-compatible map, remain **OPEN**.

## 5. Möbius and Kabai: keep the categories separate

The word “Möbius” in the Kabai/Jessen discussion refers to Möbius transformations acting on circle configurations, not to the topology of a torus. A Möbius transformation of the Riemann sphere cannot identify a genus-one compact curve with P¹: genus is a birational invariant for smooth projective curves. The T312 incidence audit separately rules out an incidence-preserving Möbius identification between the Kabai K₂,₂,₂,₂ circle family and any tested eight-subset of the Jessen family.

Likewise, Mathematica's Torus[{r,r+0.03}] is a rendered tube around a centerline circle; it is not, by itself, the complex algebraic torus (C*)², nor the compact elliptic curve E. The bridge here is the shared genus-one topology, not an equality of geometric objects.

## 6. Reproduction and epistemic labels

The workflow runs:
1. the original exact Artinian audit;
2. the degree-three multiplication/socle audit;
3. the geometric stress/restriction audit;
4. the generic Lefschetz determinant witness;
5. the Newton polygon / Fermat cubic / toroidal-incidence audit;\n6. the exact rational rank-one paired-subquotient audit and its regression tests;\n7. the Hesse j-variation and projective discriminant-factorization audits, with regression tests.

Labels:
- **EXACT_CERTIFICATE:** 4×3 toroidal triangulation incidence, coherent orientation, Newton polygon lattice counts, Fermat cubic smoothness and nine boundary points.
- **EXACT_CERTIFICATE (existing audits, rerun in CI):** stated rational Artinian, socle, stress and 9×9 Lefschetz witness data.
- **PROVED:** genus-one compactification and the dimension obstruction to a direct graded isomorphism, under the stated Giesler mixed-Hodge identification.
- **CHOICE-DEPENDENT:** the marked rank-one paired subquotient and its normalized identification with the two Fermat-cubic Hodge lines.
- **OPEN:** a canonical marking-independent comparison; product/period compatibility under variation; any transfer of Adiprasito's Lefschetz element to Giesler's period map.
- **NOT CLAIMED:** Giesler ITT for n=2, an Adiprasito–Giesler algebra isomorphism, or a Möbius equivalence between the toric hypersurface and the Kabai/Jessen circle families.

## Primary references

- K. Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorem 9.2 and §§3, 9.2–9.3: https://arxiv.org/abs/1812.10454
- J. Giesler, *Jacobian rings and the infinitesimal Torelli Theorem* (2026), especially equation (2), Theorems 1.2 and 1.4: https://arxiv.org/abs/2601.17765
- V. V. Batyrev, *Variations of the mixed Hodge structure of affine hypersurfaces in algebraic tori*, Duke Math. J. 69 (1993).
- Existing repository input: docs/ADIPRASITO_TORUS_C4_GEOMETRIC_STRESS_BRIDGE.md and scripts/audits/adiprasito_torus_c4_generic_lefschetz.py.
