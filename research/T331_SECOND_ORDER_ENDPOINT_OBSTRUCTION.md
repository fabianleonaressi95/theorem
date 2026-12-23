# T331 — Second-order endpoint compatibility

**Epistemic status: EXACT_SECOND_ORDER_COMPATIBILITY**, conditional on the ideal endpoint hinge model of T329–T330.

## Question

T330 gives the exact rank of the continuation endpoint Jacobian. Its nine-dimensional right kernel (six global rigid motions and three internal infinitesimal directions) is not by itself evidence for three finite mechanisms. A tangent vector \(v\in\ker J\) can be the derivative of a twice-differentiable configuration curve only if the second derivative \(a\) solves
\[
J a=-Q(v).
\]

## Acceleration equations

For each panel–DAP revolute incidence, let \(r\) be the joint point relative to a body's origin, \((v,\omega)\) its instantaneous twist, and \((a,\alpha)\) its derivative. The point acceleration is
\[
a+\alpha\times r+\omega\times(\omega\times r).
\]
Differentiating the two point-coincidence equations gives the three centripetal forcing rows. Differentiating the two angular hinge rows in a panel-attached perpendicular basis gives the two angular forcing rows. Thus the same exact Jacobian \(J\) acts on the unknown body accelerations.

The equation is solvable only if every left-null vector \(w\in\ker J^\mathsf T\) satisfies
\[
w^\mathsf T Q(v)=0.
\]
T331 constructs this projected quadratic obstruction map over \(\mathbb Q\), and polarizes it on a basis of the nine-dimensional endpoint kernel (45 quadratic/mixed coefficients).

## Interpretation and limits

A nonzero projected obstruction for a velocity rules out a twice-differentiable mechanism curve with that first derivative. The rank of the polarized obstruction map measures independent second-order compatibility conditions. A vanishing obstruction is only necessary, not sufficient: higher-order compatibility, local nonlinear branches, and a finite \(M_T\)-to-\(M_O\) path remain open.

The audit is intentionally restricted to the continuation matching (mask 0). It does not infer that the other 63 combinatorial pairings are physical mechanisms.
