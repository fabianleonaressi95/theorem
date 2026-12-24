# T365 — Singer-equivariant face-to-line operator

## Definition

Order the 14 triangular faces of the heptagonal bipyramid as
\[
(N,0),\ldots,(N,6),(S,0),\ldots,(S,6),
\]
where index \(i\) denotes the face over equatorial edge
\(\{p_i,p_{i+1}\}\). Order the seven Fano lines by the Singer cycle
\(L_i=\{p_i,p_{i+1},p_{i+3}\}\).

The T364 correspondence is the homomorphism of free abelian groups
\[
P:\mathbb Z^{14}\longrightarrow\mathbb Z^7,
\qquad P(e_{N,i})=P(e_{S,i})=\ell_i.
\]
Its matrix is
\[
P=\begin{pmatrix}I_7&I_7\end{pmatrix}.
\]

## Exact operator identities

Let \(R_7\) be the column-action cyclic permutation \(e_i\mapsto e_{i+1}\)
on Fano lines, and let \(R_{14}=R_7\oplus R_7\) rotate the north and
south face orbits simultaneously. Let \(S\) exchange north and south
faces. Direct integer matrix multiplication gives
\[
P R_{14}=R_7P,\qquad PS=P.
\]
Thus P is equivariant for the Singer \(C_7\) action and is invariant under
the pole-swap \(C_2\).

The map is surjective over \(\mathbb Z\), not only over \(\mathbb Q\):
the north-face and south-face inclusions \(J_N,J_S:\mathbb Z^7\to
\mathbb Z^{14}\) are integral sections,
\[
PJ_N=PJ_S=I_7.
\]
Its kernel is exactly
\[
\ker P=\left\langle e_{N,i}-e_{S,i}:i\in\mathbb Z/7\right\rangle
\cong\mathbb Z^7.
\]
Consequently the face module splits as a \(\mathbb Z[C_7]\)-module into
a chosen north regular copy and the anti-diagonal regular kernel:
\[
\mathbb Z^{14}\cong\mathbb Z^7_{N}\oplus\ker P.
\]
The south section gives a second, equally valid splitting.

The two Gram identities are
\[
PP^{\mathsf T}=2I_7,\qquad
(P^{\mathsf T}P)^2=2P^{\mathsf T}P.
\]
Hence \(\frac12P^{\mathsf T}P\) is the orthogonal projector over
\(\mathbb Q\) onto the symmetric subspace
\(e_{N,i}+e_{S,i}\); the kernel is the anti-symmetric subspace.
The factor 2 records the two bipyramid faces over each Fano line.

## Representation-theoretic reading

As rational representations of the Singer group,
\[
C_2(\text{bipyramid faces})\cong
\mathbb Q[C_7]\oplus\mathbb Q[C_7],\qquad
\mathbb Q[\text{Fano lines}]\cong\mathbb Q[C_7].
\]
The operator P is the fold map from two regular orbits to one. Its
anti-diagonal kernel is another regular representation. No irreducible
Singer character is selectively lost: one full copy of the regular
representation is removed.

## Scope and obstruction to overinterpretation

This is an exact equivariant linear map between free modules whose bases
are face labels and Fano-line labels. It is not a simplicial map or a
cellular chain map. The target module has not been equipped here with a
boundary operator, and a Fano line is not a 2-cell of the bipyramid.
Therefore no identity involving cellular boundaries, Hodge Laplacians,
the Q6 cubical complex, or the bipyramid scalar sheaf follows from P.

The audit checks all displayed identities over integers, with exact
rational elimination only for the small rank certificate.

**Classification:** EXACT_CERTIFICATE for the integral operator, its
Singer equivariance, kernel, sections, and Gram identities.
**OPEN:** a compatible chain/sheaf morphism involving Q6 and the bipyramid;
any Hodge-Laplacian intertwining or Bochner–Weitzenböck curvature claim.

## Reproduction

```bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -p 'test_singer_face_line_operator.py' -v
python research/fano_heptagonal_bipyramid/singer_face_line_operator.py
```
