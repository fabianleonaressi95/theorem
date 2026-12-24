# T233 — Explicit integral Q6 splitting and PSU comparison obstruction

**Status:** EXACT CERTIFICATE for the finite Q6 lattice splitting; PSU comparison remains OPEN.  
**Depends on:** T224, T225, T230, T231, T232.  
**Audit:** `audits/q6_t233_integral_orthogonal_splitting.py`.  
**Tests:** `tests/test_q6_t233_integral_orthogonal_splitting.py`.

## Theorem — Integral splitting by the wall functional

Let \(L=H_2(K,A;\mathbb Z)\cong\mathbb Z^{91}\), let
\(\alpha=[\alpha_W]\in\operatorname{Hom}(L,\mathbb Z)\) be the primitive
T206-W class, and let \(y=x/2\) be the primitive part of the T230
orientation class from T232. Since \(\alpha\) is primitive, there is a
basis vector \(b_0\in L\) with \(\alpha(b_0)=1\). Then
\[
L=\mathbb Zb_0\oplus L_W,\qquad L_W=\ker\alpha\cong\mathbb Z^{90}.
\]

**Explicit construction.** In the T225 pivot-normalized basis
\(e_0,\ldots,e_{90}\), write
\[
\alpha(e_i)=a_i,\qquad \alpha(e_j)=\varepsilon\in\{-1,1\}.
\]
In the present T232 coordinates the first unit entry is \\(a_0=+1\\), at free column 59; hence \\(j=0\\) and \\(b_0=e_0\\). In general, Choose \(b_0=\varepsilon e_j\). For every \(i\ne j\), set
\[
k_i=e_i-a_i b_0.
\]
Then \(\alpha(k_i)=0\), and the 91 vectors
\[
b_0,\ (k_i)_{i\ne j}
\]
form a unimodular integral basis of \(L\). The audit constructs its full
91-by-91 integer matrix and computes determinant \(\pm1\) by Bareiss
elimination. Thus this is an actual lattice splitting, not merely a
rational direct sum.

## Position of the primitive orientation class

The T232 pairing gives
\[
\alpha(y)=-30.
\]
In the above split basis,
\[
y=-30b_0+\sum_{i\ne j}y_i k_i.
\]
The audit reconstructs all 91 original coordinates from this expression
and verifies equality over \\(\\mathbb Z\\). The gcd of the 90 kernel
coordinates is also exactly one. Thus the orthogonal component of \\(y\\)
is primitive inside \\(L_W\\), not merely primitive in the full lattice.
The projection of \\(y\\) to \\(L/L_W\\cong\\mathbb Z\\) is exactly
\\(-30\\). In particular,
\[
[L:\mathbb Zy+L_W]=30.
\]

This refines T232: it provides an explicit unimodular basis for the
orthogonal lattice and the complete coordinates of \(y\) in the split
basis, rather than only its rank and index.

## PSU–Anti-Twin comparison: exact missing datum

The finite Q6 pair currently supplies \(L\), \(\alpha\), \(y\), and the
unimodular splitting above. It does **not** supply a separately defined
integral PSU–Anti-Twin throat chain complex, its integral homology lattice,
or a comparison chain map into or out of \((K,A)\). A continuum metric
ansatz or a geometric name for the throat is not a substitute for these
integral data.

Therefore no canonical map
\[
\Psi:L\longrightarrow L_{\mathrm{PSU}}
\]
or identification of \(L_W\) with a PSU throat lattice can be computed
from T224–T232 alone. Any such claim would require, at minimum:

1. an explicit integral chain complex \(C_*^{\mathrm{PSU}}\) and its
   named relative subcomplex;
2. a chain map with integer matrices, including its action on the
   equatorial interface generators;
3. a specified target lattice basis and its integral pairing (if a
   pairing is part of the PSU structure);
4. exact verification of the chain-map identity and induced map on
   homology, followed by Smith normal form of its kernel and cokernel.

This is a mathematical obstruction to *asserting* the PSU identification
from the current records, not a proof that no such comparison exists.

## Classification

- **EXACT CERTIFICATE:** \(L=\mathbb Zb_0\oplus\ker\alpha\), with an
  explicit unimodular basis of ranks \(1+90\).
- **EXACT CERTIFICATE:** the split coordinates of \(y\), its orthogonal
  component, and index \(30\).
- **OPEN:** construction and integral verification of the PSU–Anti-Twin
  comparison map and target lattice.
- **Not claimed:** a physical multiplicity, a continuum throat
  identification, or a PSU generator.

