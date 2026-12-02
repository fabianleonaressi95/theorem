# Ideal-selected Q6–PSU scalar intertwiner

**Status:** exact finite-dimensional theorem for the scalar graph-Laplacian double cover. This is not yet a rank-two gauge-fibre or full cubical Hodge–Dirac theorem.

## 1. Group algebra and ideal

Let
\[
G=(\mathbb Z_2)^6\times\mathbb Z_{2,s},
\qquad
\mathcal A=\mathbb C[G].
\]
Write \(g_i\) for the six coordinate flips and \(s\) for sheet exchange. Set
\[
g_*=g_1g_2g_3g_4g_5g_6.
\]
The element \(g_*\) is the antipodal translation on Q6 vertices. Define the two-sided (indeed principal) ideal
\[
\boxed{I=(1-sg_*)\subset\mathcal A.}
\]
The quotient relation is \(sg_*=1\), equivalently \(s=g_*\). Since \(G\) is abelian and the group algebra is semisimple over \(\mathbb C\), this quotient is isomorphic to the 64-dimensional group algebra \(\mathbb C[(\mathbb Z_2)^6]\). Thus
\[
\dim_\mathbb C(\mathcal A/I)=64.
\]
Equivalently, the corresponding reducing sector in the regular 128-dimensional representation is the +1 eigenspace of \(sg_*\), selected by the idempotent
\[
e_+=\frac{1+sg_*}{2}.
\]

## 2. Intertwining map

Let \(\mathcal H_Q=\ell^2((\mathbb Z_2)^6)\) and let
\[
\mathcal H_P=\ell^2((\mathbb Z_2)^6)\otimes\mathbb C^2_s.
\]
Define
\[
Ue_v=\frac1{\sqrt2}
\left(e_v\otimes|+\rangle+
e_{v+*}\otimes|-\rangle\right).
\]
The images are orthonormal, so \(U\) is an isometry onto a 64-dimensional reducing subspace. On this subspace:
\[
\boxed{\tau U=UJ},\qquad
\boxed{L_PU=UL_Q},
\]
where \(\tau=I\otimes\sigma_x\), \(J e_v=e_{v+*}\), and
\[
L_Q=6I-\sum_{i=1}^6X_i,
\qquad L_P=L_Q\otimes I_2.
\]
The first identity follows directly by exchanging the two sheet components; the second follows because the graph Laplacian commutes with every cube translation, in particular with \(J\).

The ideal relation is satisfied on the image:
\[
(sg_*)U=U.
\]
Thus \(I\) annihilates the selected quotient sector in the corresponding group-algebra representation.

## 3. What this repairs—and what it does not

The earlier joint-spectrum obstruction compared the entire 128-dimensional doubled Q6 space, with antipode acting independently on both copies, against the entire PSU double cover, with independent deck exchange. Those are different joint representations.

The ideal quotient does not contradict that obstruction. It selects a 64-dimensional reducing sector in which the deck generator is constrained to equal the antipodal translation. On this sector the scalar graph-Laplacian intertwiner is exact.

**Established:** a 64-dimensional ideal-selected scalar sector, exact isometric intertwiner, exact deck/antipode covariance, and exact graph-Laplacian covariance.

**Not established:** equivalence of the full 128-dimensional spaces; a rank-two SU(2) fibre intertwiner; covariance of nontrivial edge transporters; or an intertwiner for the full cubical Hodge–Dirac operator.

## 4. Reproducibility

Run:
\[
\texttt{python audits/rgs\_ideal\_q6\_ideal\_intertwiner.py}
\]
and
\[
\texttt{python -m pytest tests/test\_rgs\_ideal\_q6\_ideal\_intertwiner.py -q}.
\]
The audit checks the quotient dimension and the two intertwining identities on all 64 vertex basis vectors using exact integer coefficients (the common normalization \(1/\sqrt2\) cancels).
