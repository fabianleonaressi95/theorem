# T345 — An exact integral D12-equivariant l.s.o.p.

## Result

An invariant linear system of parameters has been found for the 4-by-3
toroidal triangulation used in T341. It is integral, not merely defined
over an algebraic extension.

The simplicial automorphism group has order 24 and acts as the dihedral
group of a 12-cycle. Choose a 12-cycle generator (r), and enumerate its
vertex orbit (v_k=r^k(v_0)), (k\in\mathbb Z/12). Put

[
A=\begin{pmatrix}0&-1\\1&-1\end{pmatrix},\qquad
B=\begin{pmatrix}1&-1\\0&-1\end{pmatrix}.
]

Then (A^3=I), (B^2=I), and (BAB=A^{-1}). Define the vertex column
[
c(v_k)=\begin{pmatrix}A^k(1,0)^T\\(-1)^k\end{pmatrix}\in\mathbb Z^3.
]
The three rows of the resulting (3\times12) matrix (C) span the
candidate l.s.o.p.

For every dihedral element (r^c) or (r^c s), the induced matrix is
[
M_{+,c}=\operatorname{diag}(A^c,(-1)^c),\qquad
M_{-,c}=\operatorname{diag}(A^cB,(-1)^c).
]
Both are in (GL_3(\mathbb Z)), and the exact identity
[
C_{[:,g(v)]}=M_g C
]
holds for all 24 simplicial automorphisms. Thus the row space is preserved
integrally by the full simplicial automorphism group.

## l.s.o.p. certificate

The Kind–Kleinschmidt criterion says that a 3-row coefficient matrix is
an l.s.o.p. for a 2-dimensional simplicial complex exactly when every
facet's 3-by-3 coefficient minor is nonzero. The script computes all 24
minors exactly and obtains
[
\det C_{[:,F]}\in\{-2,+2\}\quad\text{for every facet }F.
]
Therefore this is an l.s.o.p. over (mathbb Q), with integral
coefficients and an integral (D_{12})-action on its parameter space.

## Classification

- **EXACT_CERTIFICATE:** group order, dihedral parametrization, all 24
  equivariance identities, unimodularity of each induced (3\times3)
  action matrix, and all facet minors.
- **FOUND:** a symmetry-compatible integral l.s.o.p.; the old T344
  conclusion applies only to the earlier coordinate l.s.o.p., not this one.
- **OPEN / next:** recompute the degree-two and degree-three Artinian
  quotients, the multiplication pairing, Smith invariants, and the
  T343 overlattice using this new l.s.o.p. The old T341/T343 numerical
  pairing does not automatically transfer to a different parameter
  ideal.

No Lean changes and no merge.
