# Q6 Track B — exact codimension-one gate for the relative métro prefixes

**Status: EXACT_AUDIT_IMPLEMENTATION; numerical outcome pending GitHub Actions.** This gate is a necessary test for the 305 prefix complexes, not a PL-manifold recognition theorem.

For each relative 6-simplex \(\sigma\subset T_U\), let \(b(\sigma)\in\{0,\ldots,303\}\) be its parent-cell birth rank. At prefix \(r\), \(\sigma\subset N_r\) iff \(b(\sigma)<r\).

A 5-simplex (ridge) \(\rho\) is incident to the top simplices \(\sigma_1,\ldots,\sigma_k\). Its incidence in \(N_r\) is exactly
\[
i_r(\rho)=\#\{j:b(\sigma_j)<r\}.
\]
A necessary codimension-one condition for a pure PL 6-manifold with boundary is \(i_r(\rho)\in\{1,2\}\) whenever \(\rho\) occurs. If three or more top simplices are incident to \(\rho\), the first violating prefix is exactly
\[
r=1+\text{third-smallest}\{b(\sigma_j)\}.
\]
The audit constructs all 5-face rows, sorts by the six vertex IDs and then birth rank, and reports the earliest exact obstruction (if any), together with the total multiplicity.

## Scope and limits

- An incidence greater than two is a decisive obstruction to the corresponding prefix being a PL 6-manifold with boundary.
- Passing this gate only rules out this particular obstruction.
- It does not certify vertex links as PL 5-balls or 5-spheres, nor the lower-codimension link conditions.
- It does not prove \(N_r\searrow\Gamma[W_r]\), a strong deformation retraction, boundary-trace regularity, or the \(H^0,H^1\) inclusion gates.
- No Lefschetz or Adiprasito Theorem 9.2 conclusion is inferred.

The executable is `scripts/audits/q6_track_b_relative_metro_ridge_gate.py`; synthetic tests cover the no-obstruction case and the exact first-bad-prefix formula.
