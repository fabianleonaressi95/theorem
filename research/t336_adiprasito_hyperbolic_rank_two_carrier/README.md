# T336 — Adiprasito marked hyperbolic carrier of rank two

## Result

T326 supplies a perfect rational pairing
\[
\langle\ ,\ \rangle:B^1\times B^2\longrightarrow\mathbb Q,
\qquad \dim B^1=\dim B^2=9.
\]
For its marked generator \(u\in B^1\), T326 gives an integral coordinate
representative
\[
\beta=(0,72,100,0,48,60,-7,8,0,0,0,0,39,0,0)^T
\]
in the certified degree-two quotient basis, satisfying
\[
\langle u,\beta\rangle=1.
\]
The source audit is
\`scripts/audits/t326_rank_one_paired_subquotient.py\`, blob
\`bc2dcd013c02a62dc8cc72374309edbd637c7746\` at T326 head
\`07d0558e6ba15b99aa4268fa4c59e23aaf084d54\`.

Form the direct-sum carrier
\[
H=\mathbb Q e\oplus\mathbb Q f\subset B^1\oplus B^2,
\qquad e=(u,0),\quad f=(0,\beta).
\]
On \(B^1\oplus B^2\), use the cotangent alternating form
\[
\Omega((x,\alpha),(y,\gamma))
=\langle x,\gamma\rangle-\langle y,\alpha\rangle.
\]
Then
\[
\Omega(e,e)=\Omega(f,f)=0,\qquad \Omega(e,f)=1.
\]
Thus \(H\) is an exact hyperbolic plane, and
\[
\Lambda=\mathbb Ze\oplus\mathbb Zf
\]
is a unimodular integral symplectic lattice. In the ordered basis \((e,f)\),
\[
[\Omega]=J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

## Hesse transport on the marked carrier

Use the T334 source-slope marking:
\[
M_1=\begin{pmatrix}1&0\\-3&1\end{pmatrix},\quad
M_2=\begin{pmatrix}1&3\\0&1\end{pmatrix},
\]
\[
M_3=\begin{pmatrix}-2&3\\-3&4\end{pmatrix},\quad
M_4=\begin{pmatrix}4&3\\-3&-2\end{pmatrix}.
\]
Each has determinant one, hence
\[
M_i^TJM_i=J.
\]
For the T334 ordering \((1,3,2,4)\), the exact product is
\[
M_1M_3M_2M_4=I.
\]

Define the action on the marked plane by transporting the standard
rank-two Hesse representation through the basis map
\[
\phi:\mathbb Z^2\longrightarrow\Lambda,\qquad
(a,b)\longmapsto ae+bf.
\]
Its matrix in these bases is the identity, and it is an integral
symplectic isomorphism. This gives an explicit marked rank-two carrier
and an explicit intertwiner with the displayed Hesse matrices.

## Crucial scope boundary

This construction is **not yet** a natural monodromy representation
derived from the full Adiprasito face-ring algebra or from automorphisms
of the triangulated torus. The action on \(H\) is transported through the
chosen marked basis. It does not prove that the Adiprasito combinatorics
induces these four operators, nor that the action extends to all of
\(B^1\oplus B^2\).

Likewise, T334's matrix product is exact, but its based-loop order,
orientation, and path-level Gauss–Manin identification remain open.
The present result therefore separates three statements:

- **EXACT_CERTIFICATE:** the T326 marked pair has pairing one.
- **EXACT_CERTIFICATE:** it generates a unimodular rank-two hyperbolic
  symplectic lattice, and all four displayed Hesse matrices preserve its
  alternating form.
- **CHOICE-DEPENDENT / TRANSPORTED:** the Hesse representation is placed
  on this plane through the selected basis.
- **OPEN:** natural/combinatorial monodromy on the Adiprasito carrier,
  extension to the full 18-dimensional direct sum, and path-level
  identification of the T334 relation.

T336 does not claim a canonical Torelli map, a ring morphism, or a
Gauss–Manin-flat identification of the full Adiprasito algebra.

## Reproduction

\`\`\`bash
python scripts/audits/t336_adiprasito_hyperbolic_rank_two_carrier.py
python -m unittest discover -s tests -p 'test_t336_*.py' -v
\`\`\`
