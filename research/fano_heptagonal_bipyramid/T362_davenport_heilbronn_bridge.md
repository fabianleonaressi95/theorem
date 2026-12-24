# T362 — Davenport–Heilbronn and the Jessen–Fano–Császár operator system

## Scope

Davenport–Heilbronn is an arithmetic-statistics theorem, not a theorem about
the Fano plane or Császár triangulations. Its classical cubic-field counting
problem is parametrized by integral binary cubic forms
\[
f(x,y)=ax^3+bx^2y+cxy^2+dy^3,
\]
under the change-of-variables action of \(GL_2(\mathbb Z)\). The discriminant
\[
\operatorname{Disc}(f)=b^2c^2-4ac^3-4b^3d-27a^2d^2+18abcd
\]
is preserved by determinant-one substitutions and transforms by
\(\det(g)^6\) under a general linear substitution. The Delone–Faddeev
correspondence relates suitable equivalence classes of binary cubic forms
to cubic rings; maximal irreducible rings give cubic fields.

Davenport–Heilbronn's 1971 theorem gives
\[
N_3(0,X)\sim \frac{X}{12\zeta(3)},\qquad
N_3(-X,0)\sim \frac{X}{4\zeta(3)}.
\]
The Bhargava–Shankar–Tsimerman treatment supplies refined counting, local
conditions and second-order terms. None of these asymptotics is proved by
this finite audit.

## Exact finite reduction modulo 2

The coefficient module has dimension four, the symmetric-cube representation
\(\mathrm{Sym}^3(\mathbb F_2^2)^*\). The group
\(GL_2(\mathbb F_2)\) has order six and is isomorphic to \(S_3\).
Because \(\mathbb F_2^\times=\{1\}\), every invertible matrix has
determinant one. Modulo two the discriminant reduces to
\[
\operatorname{Disc}(a,b,c,d)\equiv bc+ad\pmod 2.
\]
The exact audit enumerates all 16 coefficient vectors and all six group
elements, verifies invariance, and computes the complete orbit partition.
The orbit sizes are \(1,1,2,3,3,6\).

This is a finite representation-theoretic shadow only. Reduction modulo two
does not retain the integral orbit-counting, maximality sieve, archimedean
fundamental domain, or zeta-density argument needed for Davenport–Heilbronn.

## Comparison with Fano and Császár

The existing Fano action is through \(GL_3(\mathbb F_2)\), of order 168,
on seven nonzero vectors. The cyclic Császár system has 14 faces and its
specified automorphisms include the 7-cycle and the face-family-swapping
involution. These are different representation spaces:

- binary-cubic coefficients: dimension 4, group \(GL_2(\mathbb F_2)\cong S_3\);
- Fano points: dimension 3 over \(\mathbb F_2\), group \(GL_3(\mathbb F_2)\);
- Császár faces: a 14-element permutation module for its face-system symmetries.

For a concrete, reproducible comparison, embed \(GL_2(\mathbb F_2)\) into
\(GL_3(\mathbb F_2)\) by \(g\mapsto\operatorname{diag}(g,1)\), using the
bit basis \((x,y,z)\). The audit checks its induced permutations on the
seven nonzero labels against the 14-face system. In this chosen embedding,
only the identity preserves the selected Császár face set. Thus this natural
embedding does not produce a nontrivial common action on that triangulation.

This is not a universal non-embedding theorem: another conjugate embedding,
another choice of face system, or a different correspondence would require
a separate analysis. In particular, we do not identify the arithmetic
discriminant with Euler characteristic, Fano incidence, or a Hodge spectrum.

## Operator blocks

The unified operator ledger now has four distinct blocks:

1. \(P_0\): the 8-state permutation action (including the exceptional zero);
2. \(P_1\): signed permutation action on the 21 edges;
3. \(P_2\): signed permutation action on the 14 oriented triangular faces;
4. \(C_3(g)\): the 4-by-4 coefficient action on binary cubic forms.

The chain identities for the first three blocks are those already certified in
T361. The fourth block preserves the mod-2 discriminant but is not asserted
to intertwine with the simplicial boundary maps. A genuine bridge would need
an explicitly defined map of modules \(\Phi\) satisfying a commutative
intertwining equation, and a reason that it respects integral discriminants
and cubic-ring equivalence.

## Epistemic status

- **PROVED / EXACT_CERTIFICATE:** finite \(GL_2(\mathbb F_2)\) action, coefficient substitution, mod-2 discriminant invariance, orbit partition, and the stated result for the chosen block embedding.
- **THEOREM (literature):** Davenport–Heilbronn cubic-field asymptotics and the Delone–Faddeev parametrization, as cited below.
- **OPEN:** any canonical arithmetic map from binary cubic forms/cubic rings to the 7-point Fano plane or the Császár torus; any interpretation of the DH density constants in terms of the 14 faces.

## References

- H. Davenport and H. Heilbronn, “On the density of discriminants of cubic fields. II,” *Proc. Roy. Soc. Lond. A* 322 (1971), 405–420.
- M. Bhargava, A. Shankar and J. Tsimerman, “On the Davenport–Heilbronn theorems and second order terms,” *Invent. Math.* 193 (2013), 439–499.
