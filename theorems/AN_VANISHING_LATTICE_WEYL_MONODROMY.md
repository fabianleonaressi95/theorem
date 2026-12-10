# The A_n vanishing lattice, Weyl reflections, and monodromy

## Scope and conventions

Fix an integer \(n\geq 1\). Consider the \(A_n\) surface singularity
\[
X_0=\{(x,y,z)\in\mathbb C^3:xy=z^{n+1}\}
\]
and its one-parameter smoothing
\[
X_\mu=\{xy=z^{n+1}+\mu\},\qquad \mu\in\mathbb C.
\]
All homology groups below are integral. Intersection products are those of the oriented real four-dimensional Milnor fiber; with this convention vanishing spheres have self-intersection \(-2\).

This note proves the integral root-lattice and monodromy statements. It distinguishes (i) the monodromy of this one-dimensional slice, (ii) the full braid-group monodromy of the miniversal deformation, and (iii) the Weyl/Cartan base change used for simultaneous resolution. It does not identify any of these lattices with Q6 or an AHK Chow group.

## Theorem 1 (Milnor lattice is the negative A_n root lattice)

For sufficiently small nonzero \(\mu\), let \(F_\mu\) be the Milnor fiber of \(xy-z^{n+1}=\mu\) in a sufficiently small Milnor ball. Then
\[
H_2(F_\mu,\mathbb Z)\cong \mathbb Z^n.
\]
There is a distinguished basis of vanishing cycles
\(\delta_1,\ldots,\delta_n\) for which
\[
\delta_i\cdot\delta_j=
\begin{cases}
-2,&i=j,\\
1,&|i-j|=1,\\
0,&|i-j|>1.
\end{cases}
\]
Thus the intersection lattice is the negative Cartan lattice
\(-A_n\), and its determinant has absolute value \(n+1\).

### Proof

The hypersurface \(xy-z^{n+1}\) is an isolated hypersurface singularity with Milnor number
\[
\mu_{\mathrm{Milnor}}
=\dim_{\mathbb C}\frac{\mathbb C[x,y,z]}
{(y,x,(n+1)z^n)}=n.
\]
The Milnor fiber therefore has the homotopy type of a bouquet of \(n\) real 2-spheres, giving \(H_2(F_\mu,\mathbb Z)\cong\mathbb Z^n\).

The standard distinguished vanishing paths for the \(A_n\) morsification give a chain of vanishing spheres: consecutive spheres meet transversely once, nonconsecutive spheres are disjoint, and each sphere has self-intersection \(-2\) in the complex surface Milnor fiber. Orient the spheres successively so that adjacent intersection numbers are \(+1\). This gives exactly the displayed negative Cartan matrix. Its determinant is \((-1)^n(n+1)\), by the standard determinant recurrence for the tridiagonal Cartan matrix. \(\square\)

## Theorem 2 (simple Picard–Lefschetz reflections and Weyl group)

For each simple vanishing cycle define
\[
s_i(\gamma)=\gamma+(\gamma\cdot\delta_i)\delta_i,
\qquad 1\leq i\leq n.
\]
Then each \(s_i\) is an integral isometry of the Milnor intersection lattice, satisfies \(s_i^2=1\), and the operators satisfy
\[
s_is_j=s_js_i\quad (|i-j|>1),
\]
\[
s_is_{i+1}s_i=s_{i+1}s_is_{i+1}.
\]
The group they generate is the Weyl group
\[
W(A_n)\cong S_{n+1}.
\]

### Proof

Since \(\delta_i^2=-2\), direct substitution gives
\[
s_i^2(\gamma)
=\gamma+(\gamma\cdot\delta_i)\delta_i+
\big((\gamma+(\gamma\cdot\delta_i)\delta_i)\cdot\delta_i\big)\delta_i
=\gamma.
\]
The same formula, using bilinearity and \(\delta_i^2=-2\), shows that \(s_i\) preserves the intersection pairing. If \(|i-j|>1\), then \(\delta_i\cdot\delta_j=0\), so the two reflections commute. If \(|i-j|=1\), then \(\delta_i\cdot\delta_j=1\), and the two-dimensional span has the \(A_2\) Cartan matrix; direct application of the reflection formula gives the braid relation of length three. These are precisely the Coxeter relations of type \(A_n\). The standard realization sends \(\delta_i\) to \(e_i-e_{i+1}\) in
\[
\{(m_1,\ldots,m_{n+1})\in\mathbb Z^{n+1}:\sum m_i=0\}
\]
with the negative Euclidean form. The reflection \(s_i\) swaps coordinates \(i\) and \(i+1\); these adjacent transpositions generate \(S_{n+1}\). \(\square\)

## Theorem 3 (monodromy of the one-parameter \(A_n\) smoothing)

For the one-parameter family \(xy=z^{n+1}+\mu\), geometric monodromy around a positively oriented small loop about \(\mu=0\) acts on the Milnor lattice as a Coxeter element
\[
T=s_1s_2\cdots s_n
\]
up to conjugacy and the convention for the order of composition. In particular its characteristic polynomial is
\[
\chi_T(\lambda)=\frac{\lambda^{n+1}-1}{\lambda-1}
=1+\lambda+\cdots+\lambda^n,
\]
its order is exactly \(n+1\), and
\[
T^{n+1}=1.
\]
For \(n=1\), this reduces to the A1 reflection \(T=s_1\) established in the companion simultaneous-resolution note.

### Proof

The geometric monodromy of an isolated hypersurface singularity is the product of the Picard–Lefschetz transformations associated with a distinguished basis of vanishing paths. For the \(A_n\) morsification these paths form the linear chain above, so the product is a Coxeter element. Under the identification of the root lattice with the sum-zero sublattice of \(\mathbb Z^{n+1}\), this Coxeter element is an \((n+1)\)-cycle on coordinates. Its eigenvalues on the sum-zero subspace are the nontrivial \((n+1)\)-st roots of unity, giving the displayed characteristic polynomial and exact order \(n+1\). Reversing the loop or the product convention replaces \(T\) by a conjugate or inverse Coxeter element and does not change its order or characteristic polynomial. \(\square\)

## Corollary 3.1 (the cyclic one-parameter base change)

Under the base change
\[
\mu=t^{n+1},
\]
a loop once around \(t=0\) maps to \(n+1\) turns around \(\mu=0\). Hence the monodromy of the pulled-back one-parameter Milnor family is
\[
T_t=T^{n+1}=1.
\]
This is the cyclic monodromy-killing base change for this particular one-dimensional slice.

**Important distinction.** For \(n>1\), this cyclic base change is not the full Weyl/Cartan cover of the miniversal deformation. It kills the Coxeter monodromy of the selected one-parameter slice, not every possible Weyl monodromy in the full deformation base.

## Theorem 4 (full miniversal base and Weyl cover)

A convenient form of the miniversal \(A_n\) deformation is
\[
xy=\prod_{j=1}^{n+1}(z-a_j),\qquad
\sum_{j=1}^{n+1}a_j=0.
\]
The parameter space
\[
\mathfrak h=\{(a_1,\ldots,a_{n+1})\in\mathbb C^{n+1}:
\sum a_j=0\}
\]
is the Cartan space of type \(A_n\). The symmetric group \(S_{n+1}=W(A_n)\) acts by permuting the \(a_j\), and the quotient \(\mathfrak h/W(A_n)\) is the coefficient space of the miniversal polynomial deformation. The discriminant is the image of the root hyperplanes \(a_i=a_j\).

Over the complement of the discriminant, the fundamental group of the coefficient-space complement is the braid group \(B_{n+1}\). Its geometric monodromy on the Milnor lattice sends the standard braid generators to the simple reflections \(s_i\). Consequently the induced finite reflection representation is
\[
B_{n+1}\longrightarrow W(A_n)\cong S_{n+1}.
\]
Pulling the family back from \(\mathfrak h/W(A_n)\) to the Cartan cover \(\mathfrak h\), and restricting to the complement of the root hyperplanes, kills this finite Weyl monodromy. The Brieskorn simultaneous-resolution theorem supplies a simultaneous resolution after this Cartan base change.

### Proof and interpretation

The coefficients of a monic polynomial with zero \(z^n\)-coefficient are the elementary symmetric functions in \(a_1,\ldots,a_{n+1}\), subject to \(\sum a_j=0\). Thus the quotient by coordinate permutations is precisely the coefficient base. The discriminant occurs when two roots coincide, namely on the images of the hyperplanes \(a_i=a_j\). The complement of the discriminant is the configuration space of \(n+1\) unordered distinct points in the plane with center of mass zero; its fundamental group is the braid group. A standard half-twist interchanging adjacent roots produces the Picard–Lefschetz reflection in the corresponding simple vanishing sphere. The map from the braid group to permutations forgets the pure braiding and records only the permutation of roots; this is the Weyl representation. On the ordered-root cover \(\mathfrak h\) the roots are globally labelled, so this permutation representation is trivial. The existence of a simultaneous resolution over this Cartan cover is the Brieskorn simultaneous-resolution theorem for rational double points of type \(A_n\). This last existence assertion is cited as that theorem; it is not being presented as a new explicit blow-up construction here. \(\square\)

## Consequences for the A1 construction

For \(A_1\), \(\mathfrak h\cong\mathbb C_t\), \(W(A_1)=\mathbb Z/2\), and the quotient map is \(t\mapsto\mu=t^2\). Thus the quadratic base change in the companion note is exactly the full Cartan/Weyl cover.

For \(A_n\) with \(n>1\), the full Cartan cover has dimension \(n\) and is not the same object as the one-dimensional cyclic cover \(\mu=t^{n+1}\). The former removes the full Weyl permutation monodromy and is the base change relevant to simultaneous resolution; the latter only kills the Coxeter monodromy on the chosen one-parameter slice.

## Status ledger

- **Proved here:** Milnor number and rank \(n\); negative \(A_n\) intersection matrix; integral reflection formula; Coxeter relations and \(W(A_n)\cong S_{n+1}\); Coxeter monodromy and its order; triviality after the cyclic degree-\((n+1)\) base change.
- **Standard theorem invoked with hypotheses stated:** existence of the simultaneous resolution after the full Cartan/Weyl base change.
- **Not claimed:** an explicit global blow-up sequence for every \(A_n\); an identification with Q6, its 240 square cells, its Bergman matroid, or an AHK Chow class; effectivity of generic vanishing classes.
