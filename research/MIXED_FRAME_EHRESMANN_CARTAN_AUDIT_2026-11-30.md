# Mixed Ehresmann frame and full Cartan coframe audit

**Date:** 30 November 2026  
**Scope:** executable finite-difference audit of the local identities in issues #399 and #400. This is a geometric kernel and regression suite, not a derivation of the constitutive field from Vesica/Jitterbug data and not a physical action.

## 1. Ehresmann connection in a non-holonomic base frame

Let the base frame be
\[
e_a=e_a{}^\mu(x)\partial_\mu,\qquad
[e_a,e_b]=C^c{}_{ab}e_c,
\]
and let
\[
H_a=e_a+A_a{}^m(x,y)\partial_m.
\]
The vertical component of the horizontal commutator is
\[
F_{ab}{}^m=e_a(A_b{}^m)-e_b(A_a{}^m)
+A_a{}^n\partial_nA_b{}^m-A_b{}^n\partial_nA_a{}^m
-C^c{}_{ab}A_c{}^m.
\]
Thus
\[
[H_a,H_b]=C^c{}_{ab}H_c+F_{ab}{}^m\partial_m.
\]
The code computes the structure coefficients from the frame commutator and includes the non-holonomic correction. In a coordinate base frame, \(C^c{}_{ab}=0\).

Under a fibre coordinate change \(y'^r=f^r(x,y)\), with the base frame fixed,
\[
A'_a{}^r=e_a{}^\mu\partial_\mu f^r+A_a{}^m\partial_mf^r,
\qquad
F'_{ab}{}^r=F_{ab}{}^m\partial_mf^r.
\]
The second equation is the tensorial transformation law for the vertical-valued curvature. Both are regression-tested on a nontrivial local coordinate change with a non-coordinate base frame.

## 2. Full coframe and Cartan torsion

With square invertible base/fibre coframes and compatible mixed block,
\[
E^a=e^a{}_{\mu}dx^\mu,\qquad
E^i=\phi^i{}_m(dy^m-A_a{}^me^a),
\]
the complete coframe matrix in coordinates \((x,y)\) is
\[
\mathsf E=
\begin{pmatrix}
e&0\\
-\phi A^Te&\phi
\end{pmatrix}.
\]
The coordinate components are evaluated without dropping derivatives of any block:
\[
(dE^A)_{MN}=\partial_M E^A_N-\partial_N E^A_M.
\]
For a supplied spin connection one-form \(\omega^A{}_{BM}\), the code adds
\[
T^A{}_{MN}=(dE^A)_{MN}
+\omega^A{}_{BM}E^B_N-\omega^A{}_{BN}E^B_M.
\]
The default \(\omega=0\) is explicitly the Weitzenböck-gauge audit, not a claim that the connection is physically preferred.

## 3. Reproducible checks

Run:
```bash
python -m unittest discover -s tests -p 'test_mixed_frame_cartan.py' -v
```

The tests cover:
- nonzero non-holonomic structure coefficient and curvature;
- fibre-coordinate covariance of \(A\) and \(F\);
- the zero-torsion constant-\(A\), \(e=I\), \(\phi=I\) control;
- a nontrivial coframe with variable \(e\), \(\phi\), and \(A\);
- the explicit spin-connection contribution to Cartan torsion.

Finite differences are numerical checks with a declared step, not symbolic certificates. The code currently uses a local two-base/two-fibre example in tests; its formulas accept arbitrary equal base/fibre block dimensions compatible with the supplied square coframes.

## 4. What remains open

- **#399:** the geometric map from Vesica phase and Jitterbug panel incidence to the actual field \(A_a{}^m(x,y)\), and a principle selecting that field, remain open. This audit verifies transformation/curvature identities for supplied fields; it does not derive the field.
- **#400:** no typed internal bivector \(B_\perp\), dimensionally consistent \(T B_\perp\) action, or independent Euler–Lagrange variation is supplied. The full torsion tensor can now be audited once the fields are specified.
- No continuum convergence, Lorentzian lift, physical torsion source, or RGS/PSU action is established.

**Epistemic classification:** the commutator and transformation identities are exact differential-geometric identities; the regression values are finite-difference numerical evidence; the phase-selected mixed frame and variational coupling remain open.
