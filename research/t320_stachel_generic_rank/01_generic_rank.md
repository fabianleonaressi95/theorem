# T320 — Exact constant rank of the Stachel HEUREKA Jacobian

## Result

For the full 20-body, 24-revolute-incidence instantaneous constraint Jacobian of the ideal Stachel octahedral branch \(M_O\),
\[
\boxed{\operatorname{rank}J(t)=113,\qquad \dim\ker J(t)=7
\quad\text{for every }0<t<1.}
\]

This is an exact result over the physical open parameter interval, not a numerical sampling claim.

## Matrix construction

The mechanism has eight triangular panel bodies, twelve DAP bodies, and 24 panel–DAP revolute incidences. Each incidence contributes three point-velocity constraints and two angular constraints, yielding 120 rows and 120 body-twist coordinates.

Let \(q(t)=3t^2-3t+1\), positive for all real \(t\). The source reconstruction has common spatial scale \(1/\sqrt{2q(t)}\). Multiplying translational twist columns by \(\sqrt2\), angular twist columns by \(\sqrt{q(t)}\), and point-constraint rows by 3 produces a polynomial matrix with unchanged rank for every real parameter.

For a face \(s=(s_x,s_y,s_z)\), its outward normal is proportional to
\[
n_s=(s_y s_z,s_x s_z,s_x s_y).
\]
Two independent angular rows use
\[
q_1=(0,s_xs_y,-s_xs_z),\qquad
q_2=(-2,s_xs_y,s_xs_z),
\]
both perpendicular to \(n_s\).

For each octahedron edge indexed by \(i<j\) and signs \(s_i,s_j\), its DAP point has edge parameter \(e=t\), except \(e=1-t\) for the \((0,2)\) family. Its unnormalized coordinates are \((1-e)s_i\) in coordinate \(i\) and \(e s_j\) in coordinate \(j\); the panel centroid in the same normalization is \(s/3\).

## Exact constant-rank proof

Exact computation over \(\mathbb Q(t)\) gives generic rank \(r=113\). A selected nonzero \(113\times113\) minor has determinant
\[
D(t)=-815481061887873887093726037771187276109316096
(t-1)(3t-2)^3(3t-1)^3(3t^2-3t+1).
\]

Inside \(0<t<1\), its only real zeros are \(t=1/3\) and \(t=2/3\). The quadratic factor has discriminant \(-3\), and \(t=1\) is outside the open interval.

At both interior zeros, direct exact specialization of the full matrix gives rank 113. At every other point of the interval, \(D(t)\ne0\), so the selected minor gives rank at least 113.

Finally, generic rank 113 over \(\mathbb Q(t)\) means every \(114\times114\) minor is the zero polynomial. Consequently every specialization has rank at most 113. Combining both inequalities proves
\[
\boxed{\operatorname{rank}J(t)=113\quad\forall\,t\in(0,1).}
\]

Thus there are **no exceptional rank-drop parameters on the physical open \(M_O\) branch**. The kernel dimension is constantly 7.

## Reproduction

    python scripts/audits/t320_stachel_generic_jacobian_rank.py

CI uses SymPy 1.14.0 for exact polynomial-domain arithmetic.

## Epistemic boundary

- **EXACT_CONSTANT_RANK:** rank 113 on the entire open parameter interval \(0<t<1\).
- **EXACT_NULLITY:** nullity 7 throughout that interval.
- **OPEN:** nonlinear continuation through the full configuration variety, a finite rigid-body path connecting \(M_O\) to \(M_T\), and physical/CAD tolerances or dynamics.
