# Jitterbug loop count, T068 covariance, and Wyler's factor 9

**Status:** exact finite graph enumeration and local covariance calculation; physical identification remains OPEN.

This note is an addendum to the paired Vesica P1 baseline. It audits the requested “nine loops” without assigning a count to a physical structure unless the underlying graph supports it.

## 1. The Jitterbug panel-contact graph

The eight triangular panels have the panel-contact graph \(Q_3\), with 8 vertices and 12 edges. It is connected, so its cycle-space rank is
\[
\beta_1=|E|-|V|+1=12-8+1=5.
\]
Exhaustive enumeration of undirected simple cycles gives:

| Cycle length | Number |
|---:|---:|
| 4 | 6 |
| 6 | 16 |
| 8 | 6 |
| **Total** | **28** |

There is no simple 9-cycle. This also follows immediately because \(Q_3\) has only eight vertices and is bipartite. The previously audited Vesica panel subgraph is a selected \(C_6\), obtained by deleting one antipodal pair of cube vertices; it is not a nine-cycle.

These statements concern the panel-contact graph only. They do not exclude a different “nine-loop” object in a larger configuration/constraint/phase space of the full 3D mechanism. Such an object would need an explicit definition: vertices or states, oriented edges, equivalence of loops, and whether “loop” means a graph cycle, a mechanism closure equation, or a homotopy class.

## 2. Wyler formula and the number 9

The repository's convention is
\[
\alpha_W=\frac{9}{8\pi^4}
\left(\frac{\pi^5}{2^4\,5!}\right)^{1/4},
\qquad
\alpha_W^{-1}\simeq137.036082448.
\]
The denominator \(2^4 5!=1920\) agrees algebraically with the order of \(W(D_5)\), and \(\pi^5/1920\) is the corresponding unit-ball volume factor used in the existing geometric audit.

The numerator 9 is explicit in Wyler's prefactor. The present Jitterbug \(Q_3\) panel graph has no simple 9-cycle and does not derive that numerator. The group-order/volume identity involving 1920 and the Wyler expression is a separate structural observation; it is not a proof that a Jitterbug loop count supplies the factor 9.

Therefore:
- **EXACT:** Wyler's written prefactor contains 9.
- **EXACT:** the Jitterbug panel graph has 28 simple cycles, distributed \(6+16+6\), and no 9-cycle.
- **OPEN:** whether the full mechanism has a distinct nine-dimensional loop/closure family and whether it induces the Wyler numerator under a specified measure or quotient.
- **NOT CLAIMED:** a derivation of the fine-structure constant from Jitterbug geometry.

## 3. T068/T070 covariance and the P1 obstruction

For a uniform triangle \(F\), T068 gives
\[
\Sigma_F=\frac1{12}\sum_{i=0}^2(v_i-c_F)(v_i-c_F)^T.
\]
For an equilateral triangle of side \(r\), embedded in its tangent plane,
\[
\boxed{\Sigma_F=\frac{r^2}{24}P_{\parallel}},
\]
where \(P_{\parallel}\) is the orthogonal projector onto the triangle plane. T070 recovers this as the Dirichlet special case \(a=(1,1,1)\); for general positive Dirichlet weights it gives \(\Sigma_{F,a}=V^TCV\).

The T068 quadrature correction is
\[
\frac12D^2g(c_F):\Sigma_F.
\]
When the quantity \(g\) to which T068 is applied is itself the affine \(P_1\) scalar observable, \(D^2g=0\) on each triangle and the covariance correction is exactly zero. A nonlinear constitutive density built from \(P_1\) fields can have a nonzero Hessian; its explicit formula and derivatives must be computed rather than assumed to vanish. Thus the direct covariance correction to the affine scalar observable cannot supply a nonzero extra spectral level. A nonzero term requires a \(P_2\)/non-affine observable, a specified nonlinear density, or a separately defined transported-gradient/inter-sheet form.

A nonzero covariance term requires at least one of:
1. a \(P_2\) or otherwise non-affine field for which the Hessian is defined and nonzero;
2. a covariance of transported gradient/frame data, with the transported quantity and its measure explicitly specified;
3. a separate inter-sheet moment/trace form.

Any such extension must be defined as a bilinear form, checked for mass self-adjointness and sheet-swap covariance, and only then spectrally evaluated. The target eigenvalue 6 must not be used to set its coefficient.

## 4. Consequence for the Vesica spectral response

The P1 baseline in the parent research note gives the dimensionless spectrum \(\{0,4\}\) (with multiplicities 2 and 4). For the affine P1 scalar observable, the direct T068 covariance-Hessian correction vanishes, so that particular correction cannot supply the missing 6. A nonlinear density derived from P1 fields is a distinct candidate and has not yet been assembled as an operator. The next valid route is to construct a \(P_2\) or transported-gradient extension from T068/T070 and the actual Jitterbug panel transports. Its spectrum, positivity, reflection commutation, and refinement behaviour remain to be tested.

The coefficients \(1/120\) and \(1/240\) in
\[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}
\]
remain interpolation coefficients on the proposed nodes, not derived constants. No loop count in this audit changes that status.

## 5. Reproduction

Run:
\`\`\`bash
python scripts/audit_jitterbug_wyler_nine_loop_covariance.py
\`\`\`

The script performs the finite graph enumeration, verifies the equilateral covariance matrix, and evaluates the stated Wyler expression. It does not import external numerical packages.
