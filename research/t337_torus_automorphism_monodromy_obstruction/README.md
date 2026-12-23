# T337 — Fixed torus automorphisms do not induce Hesse monodromy

## Question

Can the four T334 Hesse monodromy matrices be obtained as the action of
simplicial automorphisms of the fixed \(4\times3\) toroidal triangulation
used in T326, and hence act naturally on its marked Artinian reduction?

T337 answers this precise question **NO**, by exact finite enumeration.

## 1. The finite simplicial automorphism group

The T326 triangulation has
\[
(f_0,f_1,f_2)=(12,36,24).
\]
Its vertices are \((j,i)\), with \(j\in\mathbb Z/4\) and
\(i\in\mathbb Z/3\), and every periodic square is split along the
specified diagonal. The audit enumerates all vertex permutations
preserving the 1-skeleton and then checks exact preservation of all
24 triangles. It obtains
\[
|\operatorname{Aut}_{\rm simp}(M_{4,3})|=24.
\]

This is an exact finite computation, not a numerical search.

## 2. Induced action on integral first homology

The audit builds the simplicial boundary matrices over \(\mathbb Z\)
(viewed exactly over \(\mathbb Q\)) and uses two explicit fundamental
cycles: the horizontal cycle in row \(i=0\) and the vertical cycle in
column \(j=0\). It verifies
\[
\operatorname{rank}\partial_2=23,\qquad
\operatorname{rank}\langle\partial_2,h,v\rangle=25,
\qquad \operatorname{rank}H_1=2.
\]
For every one of the 24 simplicial automorphisms, it computes the induced
matrix in this homology basis. The image is exactly
\[
\operatorname{im}\bigl(\operatorname{Aut}_{\rm simp}(M_{4,3})
\to GL(H_1(T^2,\mathbb Z))\bigr)=\{I,-I\},
\]
with 12 automorphisms inducing each element.

## 3. The chosen T326 l.s.o.p. has trivial stabilizer

The T326 Artinian quotient depends on the specified three-dimensional
space of linear parameters \(\Theta\subset\mathbb Q^{12}\). A vertex
permutation induces an automorphism of the quotient by \((\Theta)\)
only if it preserves this subspace.

The script reconstructs the exact \(3\times12\) coefficient matrix
\(\Theta\) from the T326 source audit and checks row-space invariance
for every simplicial automorphism. The stabilizer is
\[
\operatorname{Stab}_{\operatorname{Aut}_{\rm simp}}(\Theta)=\{1\}.
\]
Thus no nonidentity simplicial automorphism of this fixed triangulation
induces an automorphism of the selected T326 Artinian reduction by
permuting its vertex variables.

## 4. Incompatibility with Hesse monodromy

The four T334 matrices are
\[
M_1=\begin{pmatrix}1&0\\-3&1\end{pmatrix},\quad
M_2=\begin{pmatrix}1&3\\0&1\end{pmatrix},
\]
\[
M_3=\begin{pmatrix}-2&3\\-3&4\end{pmatrix},\quad
M_4=\begin{pmatrix}4&3\\-3&-2\end{pmatrix}.
\]
Each has determinant one, trace two, and
\[
(M_i-I)^2=0,\qquad M_i\ne I.
\]
Therefore each is a nontrivial unipotent of infinite order. None belongs
to the finite H1 image \(\{I,-I\}\). More strongly, the only simplicial
automorphism preserving the chosen l.s.o.p. is the identity, so none of
the four nontrivial Hesse operators can arise from the natural vertex
permutation action on this fixed Artinian quotient.

## 5. What this does and does not prove

**EXACT_OBSTRUCTION:** the fixed \(4\times3\) triangulation, with its
specific T326 l.s.o.p., cannot supply the Hesse monodromy by simplicial
automorphisms. This closes the proposed direct route from fixed
combinatorial automorphisms to the four T334 matrices.

It does **not** rule out:
- the mapping-class-group action of \(SL(2,\mathbb Z)\) on the torus;
- piecewise-linear representatives after subdivision;
- transport between different triangulations or different l.s.o.p.s;
- correspondences or chain-level continuation maps;
- a separately constructed flat Gauss-Manin connection on a rank-two
  carrier.

Those mechanisms are not automorphisms of this one finite marked
simplicial model. The next viable route is to construct a family of
marked triangulations/Artinian reductions with explicit transition maps,
or to define a chain-level local system independently and prove an
intertwiner to the T326 carrier.

## Epistemic labels

- **EXACT_CERTIFICATE:** f-vector, simplicial automorphism enumeration,
  boundary ranks, induced \(H_1\) matrices, and l.s.o.p. stabilizer.
- **EXACT_OBSTRUCTION:** no Hesse generator is induced by a simplicial
  automorphism of the fixed triangulation; no nontrivial such automorphism
  acts on the fixed T326 Artinian quotient.
- **OPEN:** a natural action after subdivision/variation, an extension to
  the full carrier, and a flat comparison with the Hesse Gauss-Manin
  local system.

## Reproduction

\`\`\`bash
python scripts/audits/t337_torus_automorphism_monodromy_obstruction.py
python -m unittest discover -s tests -p 'test_t337_*.py' -v
\`\`\`
