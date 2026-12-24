# PSU–Anti-Twin: general NEC no-go for healthy minimally coupled matter

Date: 2026-12-10

**Status: `PROVED` under the stated matter and gravity hypotheses. The microscopic PSU–Anti-Twin action remains `OPEN`.

## 1. Matter class

Consider any finite collection of real scalar fields \(\phi^A\) and Yang–Mills fields \(A_\mu^I\), with action
\[
S_m=\int d^4x\,e\left[
-\frac12G_{AB}(\phi)D_\mu\phi^A D^\mu\phi^B
-V(\phi)
-\frac14h_{IJ}(\phi)F^I_{\mu\nu}F^{J\mu\nu}
\right].
\]
Assume \(G_{AB}\) and \(h_{IJ}\) are positive-semidefinite and the matter is minimally coupled to the tetrad metric. The gauge derivative may include arbitrary gauge couplings and the potential is unrestricted. The gravitational equations are TEGR in its Einstein-equivalent convention.

## 2. Pointwise null-energy lemma

For any null vector \(k^\mu\), the scalar contribution is
\[
T^{(\phi)}_{\mu\nu}k^\mu k^\nu
=G_{AB}(k^\mu D_\mu\phi^A)(k^\nu D_\nu\phi^B)\ge0.
\]
The potential drops out because \(g_{\mu\nu}k^\mu k^\nu=0\).

For each gauge index define \(v^I_\mu=k^\nu F^I_{\nu\mu}\). Antisymmetry gives \(k^\mu v^I_\mu=0\); a vector orthogonal to a null vector has nonnegative squared norm (it is spacelike or null). Thus
\[
T^{(F)}_{\mu\nu}k^\mu k^\nu
=h_{IJ}v^I_\mu v^{J\mu}\ge0.
\]
Consequently the sum of any number of such healthy minimally coupled scalar and Yang–Mills sectors obeys the NEC. This remains true with scalar-dependent positive kinetic metrics and arbitrary gauge interactions of the standard two-derivative form.

## 3. Contradiction with the fixed T2 geometry

For the ultrastatic geometry
\[
r(l)=\sqrt{r_0^2+l^2},\quad
H_1=c_1r,\quad H_2=c_2(R+r),\quad N=1,
\]
the exact Einstein/TEGR source reconstruction gives
\[
\boxed{\kappa(\rho+p_l)
=-\frac{r_0^2(R+2r)}{r^4(R+r)}<0}
\]
for every finite \(l\), when \(r_0,R,\kappa>0\). At the throat:
\[
\kappa(\rho+p_l)(0)
=-\frac{R+2r_0}{r_0^2(R+r_0)}<0.
\]
Taking \(k=e_{\hat0}+e_{\hat l}\), this is precisely the radial null contraction. It contradicts the NEC lemma.

Therefore:

> **No-go theorem.** The fixed ultrastatic T2 geometry cannot be sourced in TEGR/GR by any collection of minimally coupled scalar fields with positive-semidefinite field-space kinetic metric and standard-sign Yang–Mills fields with positive-semidefinite gauge kinetic metric.

This is stronger than excluding the radial scalar doublet: adding any number of healthy minimally coupled gauge fields, including fields that generate unequal torus pressures, cannot repair the negative radial null projection.

## 4. What the theorem does not exclude

The conclusion does not exclude:
- nonminimal torsion or curvature couplings, which modify the effective gravitational equations;
- higher-derivative or degenerate kinetic sectors;
- modified gravity rather than Einstein-equivalent TEGR;
- negative-kinetic/ghost sectors;
- quantum or other effective sources.

These possibilities are not automatically healthy or physically acceptable. Each requires a complete action, variation with respect to tetrad, connection and matter, and a stability/constraint analysis. The theorem does not select one as the PSU action.

## 5. Reproducibility and status

Run:
\`\`\`bash
python scripts/audit_psu_healthy_matter_nec_no_go.py
python -m unittest tests.test_psu_healthy_matter_nec_no_go
\`\`\`

| Claim | Status |
|---|---|
| Scalar null-contraction identity | `PROVED` |
| Yang–Mills null-contraction identity | `PROVED` |
| Exact negative radial NEC of the T2 source | `EXACT_CERTIFICATE` |
| General minimally coupled healthy-matter no-go | `PROVED` under the stated hypotheses |
| Microscopic PSU–Anti-Twin action | `OPEN` |
| Nonminimal torsion model and Frolov matching | `OPEN`
