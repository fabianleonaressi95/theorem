# Geometric self-adjoint operators: finite model and continuum obligations

**Prepared for Stergios Pellis — 3 December 2026**  
**Status:** finite operator facts are separated from proposed continuum constructions. No unproved continuum self-adjointness or convergence is claimed.

## 1. Finite two-sheet Hilbert space

Let \(X=(\mathbb Z_2)^6\), and let
\[
\mathcal H_X=\ell^2(X;\mathbb C),\qquad
\langle f,g\rangle=\sum_{x\in X}\overline{f(x)}g(x).
\]
Define the antipodal permutation
\[
(Jf)(x)=f(x+\mathbf1),\qquad \mathbf1=(1,1,1,1,1,1).
\]
Then \(J^*=J\), \(J^2=I\), and
\[
P_\pm=\tfrac12(I\pm J)
\]
are orthogonal projections with \(P_+P_-=0\), \(P_++P_-=I\). Each eigenspace has dimension 32. This is a rigorously defined finite two-sector decomposition.

**Terminology caution:** the two eigenspaces are symmetric and antisymmetric sectors of one 64-dimensional Hilbert space. They are not automatically two independent copies of a continuum Hilbert space, nor a geometric wormhole or physical PSU/Anti-Twin pair.

## 2. Finite Q6 differential operators

Orient each edge once and define
\[
(d_0f)(e=(x,y))=f(y)-f(x).
\]
With counting inner products, \(L_0=d_0^*d_0\) is the positive graph Laplacian. It is a real symmetric matrix and therefore self-adjoint on the entire finite-dimensional space. Its exact spectrum is
\[
\operatorname{spec}(L_0)=
\{(2k)^{\binom6k}:k=0,\ldots,6\}.
\]
The graph has 64 vertices, 192 edges and 240 square faces. These are combinatorial/cellular facts, not continuum curvature measurements.

If an operator \(A\) commutes with \(J\), then its restrictions to \(P_+\mathcal H_X\) and \(P_-\mathcal H_X\) are well-defined. Commutation must be checked for the specific operator; it is not automatic for arbitrary weighted, connection-coupled or defect-modified operators.

## 3. Connection-valued discrete geometry

For a discrete group-valued connection \(U_{xy}\) on oriented edges, impose \(U_{yx}=U_{xy}^{-1}\). A covariant difference can be written
\[
(d_Uf)(x,y)=U_{xy}f(y)-f(x).
\]
Given positive edge weights and the counting inner products, the associated quadratic form
\[
q_U(f)=\sum_{e=(x,y)}w_e\lVert U_{xy}f(y)-f(x)\rVert^2
\]
is nonnegative and defines a finite Hermitian operator \(L_U=d_U^*W d_U\). In finite dimension it is self-adjoint. This statement concerns the declared unitary edge transport and positive weights; it does not assert that a Cartan connection, torsion, or curvature has been recovered from data.

Face holonomy is the ordered product of edge transports around an oriented square. Its interpretation as curvature requires a specified group, representation, orientation convention and comparison with a continuum connection. Torsion requires a coframe and a discrete covariant exterior derivative; it is not determined by graph adjacency alone.

## 4. Continuum geometric operator: required specification

A candidate continuum space must be fixed, for example a compact manifold or a specified bundle over it. One must then provide:
- bundle metric and base measure;
- connection and coframe (if Cartan geometry is intended);
- differential expression and sign convention;
- dense operator domain and boundary/interface conditions;
- formal-adjoint calculation;
- proof of essential self-adjointness or classification of self-adjoint extensions.

A formal expression such as a connection Laplacian, Hodge–Dirac operator, or Dirac-type operator does not determine its self-adjoint realization without these choices.

## 5. Discrete-to-continuum convergence

For a sequence of Hilbert spaces \(\mathcal H_h\), operators \(A_h\), and a proposed limit \(A\), specify comparison maps and a common limiting space or an accepted varying-space framework. For nonnegative operators, one route is convergence of closed quadratic forms in the Mosco sense. The two Mosco conditions (weak liminf and strong recovery sequence) must be verified for the actual forms.

Alternative sufficient targets include strong resolvent convergence, with the embeddings and resolvents stated explicitly. A numerical convergence plot is not a proof of either property.

## 6. What remains open for the Pellis programme

1. A continuum Pellis Hilbert space and measure.
2. The exact Golden Resonance Operator and its domain.
3. A geometrically derived curvature contribution and any torsion term.
4. Boundary/interface conditions for nested spheres or coupled sheets.
5. Self-adjointness of the resulting continuum operator.
6. A refinement family and Mosco/strong-resolvent convergence.
7. Compatibility of the involution with the full operator and limiting geometry.

The diagonal model \(\Omega e_{n,m}=\omega_{n,m}e_{n,m}\), with domain \(\sum|\omega_{n,m}c_{n,m}|^2<\infty\), is a valid self-adjoint model when the frequencies are real. It is an explicitly constructed uncoupled model, not evidence that the Pellis preprint already defines that operator.

## 7. Related records

See [03_geometric_self_adjoint_operators.md](03_geometric_self_adjoint_operators.md) for the earlier operator audit, [05_q6_green_kubo_liouville_golden_synthesis.md](05_q6_green_kubo_liouville_golden_synthesis.md) for Q6 operators and Green–Kubo benchmarks, and the repository records T099, T108, T114 and T130 for Q6 combinatorics, cohomology, gauge-covariant cubical operators and discrete gradients.