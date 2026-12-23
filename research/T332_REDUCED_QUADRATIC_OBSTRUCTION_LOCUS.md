# T332 — Reduced quadratic obstruction locus at the M_T endpoint

**Epistemic status: EXACT_PROJECTIVE_SECOND_ORDER_LOCUS**, conditional on the T329–T331 ideal endpoint hinge model.

## Objective

T331 found a rank-three polarized quadratic obstruction on the full nine-dimensional endpoint kernel. Six kernel dimensions are global rigid motions. T332 removes those six directions by choosing three exact representatives that complete the global \(SE(3)\) mode space to \(\ker J\).

It restricts the left-kernel-projected acceleration forcing to this three-dimensional internal tangent quotient and computes the common zero locus exactly over \(\mathbb Q\).

## Exact CI result

For the continuation matching (mask 0):

- \(\operatorname{rank}J=111\), with a 9-dimensional kernel and 6 global rigid modes;
- the internal quotient has dimension 3;
- the coefficient matrix of the nine projected quadratic equations has exact rank 3;
- the reduced homogeneous ideal has Gröbner basis
  \[
  x^2-yz,\qquad xy-z^2,\qquad y^2-xz.
  \]

There is no projective solution with \(x=0\). In the chart \(x=1\), the equations reduce to
\[
y^3=1,\qquad z=y^2.
\]
Consequently the projective zero locus consists of **three distinct points over \(\mathbb C\)**, exactly **one of which is real**. The real direction is represented in these internal coordinates by \([x:y:z]=[1:1:1]\).

## Interpretation and limits

Exactly one real internal tangent direction (up to scale) passes the second-order acceleration compatibility test in this specified endpoint model. The other real projective directions are obstructed at second order. This is stronger than merely reporting a rank-three obstruction map: it classifies its real projective zero locus.

Passing the second-order test is only necessary, not sufficient. Higher-order compatibility, local nonlinear branches, and a finite \(M_T\)-to-\(M_O\) path remain open. The result is specific to the continuation matching (mask 0); it does not imply that the other 63 combinatorial pairings are physical mechanisms.
