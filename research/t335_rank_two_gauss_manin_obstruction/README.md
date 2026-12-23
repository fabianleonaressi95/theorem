# T335 — Rank-two Gauss–Manin obstruction to a rank-one quotient

## Exact result

Use the first two source-based Hesse local monodromies from T334:

\[
M_1=\begin{pmatrix}1&0\\-3&1\end{pmatrix},\qquad
M_2=\begin{pmatrix}1&3\\0&1\end{pmatrix}.
\]

A one-dimensional equivariant quotient of the standard rank-two homology
representation would give a nonzero covector fixed by both monodromies.
But

\[
\operatorname{Fix}_{(\mathbb Q^2)^*}(M_1)
=\mathbb Q(1,0),\qquad
\operatorname{Fix}_{(\mathbb Q^2)^*}(M_2)
=\mathbb Q(0,1),
\]

so their intersection is zero. Thus there is no nonzero rank-one
equivariant quotient of the Hesse H_1 local system for this pair.

## Consequence for the Adiprasito comparison

T326 constructs a one-dimensional paired Artinian quotient from a selected
line in the degree-one Artinian piece and its dual under the degree-three
pairing. This is an exact fiberwise linear-algebra construction. T335 shows
that this line cannot, by itself, be the target of a flat rank-one quotient
of the full Hesse homology local system.

This does not invalidate the fiberwise pairing. It identifies what must
change to obtain a genuine Gauss–Manin comparison:

1. retain a rank-two carrier on the Adiprasito side;
2. specify its integral lattice and alternating pairing;
3. define the monodromy action on that carrier;
4. construct an explicit intertwiner with the Hesse H_1 representation;
5. check the four based-loop relations, including path order and orientation.

The Hodge line H^{1,0}(E_lambda) is a holomorphic line subbundle of the
Hodge filtration, not a rank-one flat sub-local-system in general. The
Gauss–Manin connection acts on the full rank-two local system; the Hodge
filtration varies inside its associated holomorphic bundle.

## Epistemic status

- **EXACT:** no common invariant covector for the displayed two monodromies;
  hence no rank-one equivariant quotient.
- **EXACT:** the obstruction follows over Q from explicit integral matrices.
- **OPEN:** construction of an Adiprasito rank-two carrier and an integral
  Gauss–Manin intertwiner.
- **OPEN:** path-level identification of the T334 matrix product with the
  geometric fundamental-group relation.

Reproduce with:
- python scripts/audits/t335_rank_two_gauss_manin_obstruction.py
- python -m unittest discover -s tests -p 'test_t335_*.py'
