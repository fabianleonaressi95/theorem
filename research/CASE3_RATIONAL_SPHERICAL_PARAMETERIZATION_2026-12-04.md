# Exact rational coordinates for the Case-3 spherical normals

**Target:** Issue #768  
**Implementation:** PR #799  
**Epistemic status:** the normal family has an exact rational parameterization over \(\mathbb Q(\sqrt2)\); its equivalence with the existing trigonometric branch and the panel-nullspace chart has been numerically regression-checked. The 24 metric equations have not yet been eliminated or solved.

## 1. Rational parameter for one spherical quadrilateral

Fix
\[
A=(0,0,1),\qquad
B=\left(\frac{2\sqrt2}{3},0,\frac13\right),
\qquad A\cdot B=\frac13.
\]
Let \(\theta\in(0,\pi)\), set \(s=\tan(\theta/2)>0\), and put
\[
C(s)=\left(
\frac{2\sqrt2(1-s^2)}{3(1+s^2)},
\frac{4\sqrt2s}{3(1+s^2)},
\frac13
\right).
\]
Then \(|C|=1\) and \(A\cdot C=1/3\).

The fourth point \(D\) in the selected continuous branch is characterized by
\[
|D|=1,\qquad B\cdot D=C\cdot D=\frac13.
\]
Since \(B,C\) are unit vectors, write
\[
D=\lambda(B+C)+\mu(B\times C).
\]
The two dot-product equations give
\[
\lambda=\frac{1}{3(1+B\cdot C)}.
\]
Choosing the same branch as the existing trigonometric construction and imposing \(|D|=1\) gives
\[
\mu=-\frac{9}{2(4\cos\theta+5)}\cot\frac\theta2.
\]
Substitution of \(s=\tan(\theta/2)\) simplifies the coordinates to
\[
D(s)=\left(
\frac{4\sqrt2}{s^2+9},
\frac{4\sqrt2s}{s^2+9},
\frac{s^2-7}{s^2+9}
\right).
\]
All coordinates are rational functions of \(s\) with coefficients in
\(\mathbb Q(\sqrt2)\). Direct substitution verifies
\[
|A|^2=|B|^2=|C(s)|^2=|D(s)|^2=1,
\qquad
A\cdot B=A\cdot C=C\cdot D=D\cdot B=\frac13.
\]

The two independent Case-3 quadrilaterals therefore use only two rational
parameters \(s_C,s_D>0\):
\[
(A,B,C(s_C),D(s_C),C(s_D),D(s_D)).
\]
This is the same six-normal order used by the existing panel assembler.

## 2. Consequence for the panel equations

Every physical cube edge joins one of the seven quotient-graph bar types,
with multiplicity preserved. Hence all twelve physical DAP axis cosines are
exactly \(1/3\) for every \(s_C,s_D>0\).

For any physical edge \(e=(p,q)\), write
\(d_e=n_p\times n_q\). Since \(|n_p|=|n_q|=1\) and
\(n_p\cdot n_q=1/3\),
\[
|d_e|^2=1-\frac19=\frac89.
\]
The line-intersection point can consequently be written without a variable
denominator:
\[
x_e=
h_p\left(\frac98n_p-\frac38n_q\right)
+h_q\left(\frac98n_q-\frac38n_p\right)
+\lambda_e(n_p\times n_q).
\]
Thus every entry of the 44 x 20 line-coordinate map \(B(s_C,s_D)\)
is rational over \(\mathbb Q(\sqrt2)\). Each metric matrix
\[
H_k=(R_{e_a}-R_{e_b})^T(R_{e_a}-R_{e_b})
\]
is rational over the same field. The system
\[
y^TH_k(s_C,s_D)y=1,\quad k=1,\ldots,24
\]
can therefore be cleared to a polynomial system in
\((s_C,s_D,y_1,\ldots,y_{20})\), without trigonometric or inverse-trigonometric
functions. For example, a common positive denominator can be formed from
\[
L=(1+s_C^2)(9+s_C^2)(1+s_D^2)(9+s_D^2);
\]
multiplication by \(L^2\) clears the denominators of the quadratic metric
forms. Since \(L>0\) for real parameters, this clearing introduces no
real-domain solutions by denominator zeros.
multiplication by \(72L^2\) clears both the parameter denominators and
the remaining rational scalar coefficients of the quadratic metric forms.
The factor 72 is the exact common scalar denominator in the generated
coefficient list. Since \(L>0\) for real parameters, this clearing
introduces no real-domain solutions by denominator zeros.

## 3. Implemented regression coverage

- The rational spherical script implements \(A,B,C(s),D(s)\) and assembles
  the original physical panel system from these normals.
- The panel-lift assembler now exposes the function assemble_from_normals,
  so the algebraic parameterization feeds the same 24 x 44 incidence matrix
  and 24 metric pairs as the trigonometric path.
- The line-coordinate audit accepts that assembled data and audits the
  20-dimensional line chart.
- Tests compare both branches, check all spherical bar dot products, and
  verify the line chart at generic parameter pairs and at the two diagonal
  parameter values previously associated with degenerate metric roots.

An independent local reproduction over 17 theta samples and all 289 pairs
gave maximum unit-sphere residual \(4.45\times10^{-16}\), maximum bar-dot
residual \(2.78\times10^{-16}\), and maximum difference from the original
trigonometric branch \(2.23\times10^{-16}\). At the two reported diagonal
parameters, the rational normals also gave rank-20 line charts with
nullspace-projector errors below \(1.3\times10^{-15}\).

These are floating-point regression checks of identities that are exact by
the displayed algebra; they are not a certificate for metric feasibility.

## 4. Next algebraic task

The remaining work is now well-defined: form the 24 rational quadratic forms
from \(B(s_C,s_D)\), clear denominators, and analyze the resulting polynomial
ideal (or use certified real-algebraic/interval methods). In particular,
test whether the nondegenerate locus is empty after excluding coincidences
between distinct physical joint centres. No Gröbner timeout or finite
numerical search should be reported as a nonexistence proof.
