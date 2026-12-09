# The A_n plumbing lattice, exceptional curves, and braid-group monodromy

## 1. Setup and conventions

Let
\[
X_0=\{xy=z^{n+1}\}\subset\mathbb C^3,\qquad n\geq1,
\]
be the surface singularity of type \(A_n\). Let
\(\pi:\widetilde X_0\to X_0\) be its minimal resolution, and let
\[
E=E_1\cup\cdots\cup E_n
\]
be the exceptional divisor. Let \(F\) be a Milnor fiber in a sufficiently small Milnor ball. All homology is integral. The intersection form is the oriented four-dimensional intersection form; the exceptional curves and vanishing spheres have square \(-2\).

The purpose of this note is to identify the Milnor lattice with the exceptional-curve lattice, and then to describe the braid-group action on this common lattice. The identification is an integral isometry after choices of compatible distinguished bases; it is not asserted to be canonical independently of those choices.

## 2. The exceptional-curve lattice

### Theorem 2.1 (intersection matrix of the minimal resolution)

The exceptional divisor is a chain of smooth rational curves, and
\[
E_i\simeq\mathbb P^1,\qquad
E_i^2=-2,\qquad
E_i\cdot E_j=
\begin{cases}
1,&|i-j|=1,\\
0,&|i-j|>1.
\end{cases}
\]
The classes \([E_1],\ldots,[E_n]\) form a basis of
\(H_2(N(E),\mathbb Z)\), where \(N(E)\) is a sufficiently small plumbing neighborhood of the exceptional divisor. Its intersection lattice is \(-A_n\).

**Justification.** The minimal resolution of the cyclic quotient singularity
\(\mathbb C^2/\mu_{n+1}\), equivalently \(xy=z^{n+1}\), has Hirzebruch–Jung chain with continued fraction
\((n+1)/n=[2,\ldots,2]\) (with \(n\) entries). The corresponding exceptional curves have self-intersection \(-2\) and meet according to the \(A_n\) Dynkin chain. The plumbing construction gives the stated basis and intersection matrix. \(\square\)

## 3. Identification with the Milnor lattice

### Theorem 3.1 (plumbing identification)

The Milnor fiber \(F\) of the \(A_n\) singularity is diffeomorphic, as an oriented four-manifold with boundary, to the plumbing of \(n\) disk bundles over \(S^2\), each of Euler number \(-2\), according to the \(A_n\) chain. The same plumbing is a neighborhood \(N(E)\) of the exceptional divisor in the minimal resolution. Consequently there exists an integral isometry
\[
\Phi:H_2(F,\mathbb Z)\xrightarrow{\ \cong\ }H_2(N(E),\mathbb Z)
\]
such that, for compatible distinguished bases of vanishing spheres
\(\delta_1,\ldots,\delta_n\),
\[
\Phi(\delta_i)=[E_i],\qquad
\delta_i\cdot\delta_j=E_i\cdot E_j=-(A_n)_{ij}.
\]

**Proof.** The Milnor fiber of a rational double point of type \(A_n\) has the standard \(A_n\) plumbing description: it is obtained by plumbing the cotangent disk bundles of \(n\) two-spheres along the linear Dynkin graph. Each cotangent disk bundle has Euler number \(-2\), and adjacent core spheres intersect once. The tubular neighborhood of the exceptional chain in the minimal resolution is, by the definition of plumbing, the same oriented disk-bundle plumbing. Identifying the corresponding plumbing pieces gives an orientation-preserving diffeomorphism and hence the asserted isomorphism on integral second homology. Choosing the vanishing-sphere orientations to make adjacent intersections \(+1\) gives \(\Phi(\delta_i)=[E_i]\). The construction depends on the chosen plumbing identification and distinguished bases, so no canonical map independent of choices is claimed. \(\square\)

### Corollary 3.2 (boundary and discriminant group)

The boundary of either plumbing is the link of the \(A_n\) singularity, a lens space of order \(n+1\) (with the orientation convention determined by the negative plumbing). The determinant of the lattice is \(n+1\), and its discriminant group is
\[
A_{A_n}=Q(A_n)^*/Q(A_n)\cong\mathbb Z/(n+1)\mathbb Z.
\]
Thus the Milnor lattice is not unimodular for \(n\geq1\); its discriminant records the first homology of the link up to the boundary-orientation convention.

**Proof.** The determinant of the tridiagonal matrix \(-A_n\) has absolute value \(n+1\). For a nonsingular integral lattice, the order of its discriminant group is the absolute determinant. The boundary of a negative-definite plumbing has first homology of the same order, and the \(A_n\) link is the corresponding lens space. \(\square\)

## 4. Root reflections on both geometric realizations

Put \(L=H_2(F,\mathbb Z)\), with its negative intersection pairing. Under the isometry \(\Phi\), write
\[
\alpha_i=\delta_i\longleftrightarrow [E_i].
\]
For each simple root define
\[
s_i(\gamma)=\gamma+(\gamma\cdot\alpha_i)\alpha_i.
\]

### Theorem 4.1 (compatibility of the two reflection actions)

The same formula defines an integral isometry on the exceptional-curve lattice:
\[
s_i([E_j])=[E_j]+(E_j\cdot E_i)[E_i].
\]
Under \(\Phi\), the reflection on vanishing homology and the reflection on the exceptional-curve lattice intertwine:
\[
\Phi\circ s_i^{\mathrm{Milnor}}
=s_i^{\mathrm{exc}}\circ\Phi.
\]
The reflections satisfy the Coxeter relations of type \(A_n\), and generate \(W(A_n)\cong S_{n+1}\).

**Proof.** The formula is the ordinary root reflection for the positive form \((u,v)=-u\cdot v\), written using the negative intersection pairing and roots of square \(-2\). Since \(\Phi\) preserves the pairing and maps each \(\delta_i\) to \(E_i\), the intertwining identity follows by substitution. The Coxeter relations follow from the \(A_n\) intersection matrix: nonadjacent roots are orthogonal and adjacent roots have pairing \(1\) in the negative convention. The standard realization \(\alpha_i=e_i-e_{i+1}\) identifies the generated group with adjacent coordinate transpositions in \(S_{n+1}\). \(\square\)

## 5. Braid-group monodromy

Let \(\mathfrak h\) be the Cartan space
\[
\mathfrak h=\{(a_1,\ldots,a_{n+1})\in\mathbb C^{n+1}:
\textstyle\sum_i a_i=0\},
\]
and let \(\mathfrak h^{\mathrm{reg}}\) be the complement of the root hyperplanes \(a_i=a_j\). The quotient by \(W(A_n)=S_{n+1}\) is the regular part of the miniversal coefficient base. Its fundamental group is the braid group \(B_{n+1}\), while
\(\pi_1(\mathfrak h^{\mathrm{reg}})\) is the pure braid group \(P_{n+1}\).

### Theorem 5.1 (integral monodromy representation)

The geometric monodromy representation on the Milnor lattice is
\[
\rho:B_{n+1}\longrightarrow\operatorname{Aut}(L,\cdot),
\qquad
\rho(\sigma_i)=s_i,
\]
where \(\sigma_i\) is the standard braid generator and \(s_i\) is the Picard–Lefschetz reflection in \(\delta_i\). It factors as
\[
B_{n+1}\longrightarrow W(A_n)\cong S_{n+1}
\hookrightarrow\operatorname{Aut}(L,\cdot).
\]
Its kernel is the pure braid group \(P_{n+1}\). Under the plumbing isometry \(\Phi\), the same representation acts on the exceptional-curve lattice by the reflections in \([E_i]\).

**Proof.** A positive half-twist exchanging two adjacent ordered roots in the Cartan configuration gives the standard Picard–Lefschetz transformation in the corresponding simple vanishing cycle. Hence the standard braid generators act by \(s_i\). The operators satisfy the braid relations, so this defines a representation of \(B_{n+1}\). Since \(s_i^2=1\), the representation factors through the quotient of the braid group by the relations \(\sigma_i^2=1\), namely \(S_{n+1}=W(A_n)\). The resulting reflection representation of \(S_{n+1}\) on the \(A_n\) root lattice is faithful; therefore the kernel of \(\rho\) is exactly the kernel of \(B_{n+1}\to S_{n+1}\), which is \(P_{n+1}\). The final assertion follows from Theorem 4.1. \(\square\)

### Corollary 5.2 (what the Cartan cover kills)

The ordered-root cover
\[
\mathfrak h^{\mathrm{reg}}\longrightarrow
\mathfrak h^{\mathrm{reg}}/W(A_n)
\]
has deck group \(W(A_n)\). Pulling the family back to this cover removes the finite Weyl permutation monodromy on \(L\): the residual fundamental group is the pure braid group, which acts trivially on \(L\) under \(\rho\). This is the homological monodromy statement relevant to the Brieskorn simultaneous-resolution theorem.

This does **not** say that pure braids act trivially on every invariant of the family: the conclusion here concerns only the integral second-homology representation.

## 6. The one-parameter Coxeter slice

For the special slice
\[
xy=z^{n+1}+\mu,
\]
a loop around \(\mu=0\) produces a Coxeter element
\(c=s_1\cdots s_n\), up to conjugacy and inverse. It acts on the root lattice with characteristic polynomial
\[
\chi_c(\lambda)=1+\lambda+\cdots+\lambda^n
\]
and order \(n+1\). The cyclic base change \(\mu=t^{n+1}\) kills this slice monodromy. For \(n>1\), this one-dimensional cyclic cover is not the full Cartan cover \(\mathfrak h\to\mathfrak h/W\).

## 7. A2 check

For \(n=2\), in the ordered basis \((\delta_1,\delta_2)\), the two simple reflections are
\[
[s_1]=\begin{pmatrix}-1&1\\0&1\end{pmatrix},
\qquad
[s_2]=\begin{pmatrix}1&0\\1&-1\end{pmatrix}.
\]
They satisfy
\[
s_1^2=s_2^2=I,\qquad
s_1s_2s_1=s_2s_1s_2,
\]
and \(s_1s_2\) has order three. Under \(\Phi\), exactly the same matrices act on the exceptional basis \(([E_1],[E_2])\). This is the first nontrivial case in which the braid-group action is not a single reflection.

## 8. Status and scope

- **Established in this note:** the integral plumbing-lattice identification (after choices); the common \(-A_n\) intersection matrix; compatibility of root reflections under the identification; the braid-group representation and its Weyl quotient; the trivial action of pure braids on this homology lattice.
- **Standard geometric input:** the \(A_n\) Milnor-fiber plumbing description, the \(A_n\) minimal-resolution plumbing description, Picard–Lefschetz theory, and Brieskorn's simultaneous-resolution theorem.
- **Not claimed:** a canonical choice-free identification of all bases; triviality of pure braid action on derived/Fukaya categories or other structures; an explicit global blow-up sequence for arbitrary \(n\); an identification of this lattice with Q6, its 240 square cells, its Bergman matroid, or an AHK Chow class.


## References for the standard geometric inputs

1. J. Milnor, *Singular Points of Complex Hypersurfaces*, Annals of Mathematics Studies 61, Princeton University Press, 1968. In particular, the Milnor fibration, Milnor number, and vanishing-cycle construction.
2. E. Brieskorn, “Die Auflösung der rationalen Singularitäten holomorpher Abbildungen,” *Mathematische Annalen* 178 (1968), 255–270. Simultaneous resolution of rational double points after the Cartan/Weyl base change.
3. P. Slodowy, *Simple Singularities and Simple Algebraic Groups*, Lecture Notes in Mathematics 815, Springer, 1980. ADE root systems, discriminant/Cartan covers, and braid-group monodromy.

The plumbing and reflection statements above use these standard ADE results. The explicit lattice matrices and the intertwining identity are written out in this note; no new general simultaneous-resolution theorem is claimed.
