# PSU–Anti-Twin source requirements at an Ellis throat

**Status:** inverse-source conditions derived; PSU source realization remains OPEN.  
**Parent:** PR #1540 (Ellis–Bronnikov two-sheet background).

## 1. Question

Can the phantom scalar supporting the Ellis–Bronnikov throat be replaced by a source derived from PSU–Anti-Twin dynamics?

The answer cannot be inferred from the existence of two sheet labels (g_\pm=g_c\pm g_r), from the Q6 finite connection certificate, or from the antipodal exchange alone. A covariant action and its metric variation are required.

## 2. Required source from Einstein's equations

Fix the ultrastatic Ellis geometry

\[
ds^2=-c^2dt^2+dl^2+r(l)^2d\Omega_2^2,\qquad
r(l)=\sqrt{l^2+b^2}.
\]

In the orthonormal static frame, the Einstein tensor fixes the source:

\[
8\pi G\,T_{\hat\mu\hat\nu}
=\operatorname{diag}\left(
-\frac{b^2}{r^4},
-\frac{b^2}{r^4},
+\frac{b^2}{r^4},
+\frac{b^2}{r^4}
\right).
\]

Thus

\[
\rho=p_l=-\frac{b^2}{8\pi G r^4},\qquad
p_\perp=+\frac{b^2}{8\pi G r^4}.
\]

For a radial null vector (k^{\hat\mu}=(1,1,0,0)),

\[
T_{\mu\nu}k^\mu k^\nu
=\rho+p_l
=-\frac{b^2}{4\pi G(l^2+b^2)^2}<0.
\]

This is the non-negotiable source signature of this fixed GR background. At the throat it equals (-1/(4\pi G b^2)).

## 3. Canonical-source no-go and phantom control

For a minimally coupled canonical scalar with the usual positive kinetic term,

\[
T_{\mu\nu}k^\mu k^\nu=(k^\mu\partial_\mu\varphi)^2\ge0.
\]

A collection of such canonical scalar fields, Maxwell fields, and other standard NEC-respecting sectors cannot by themselves reproduce the negative radial null contraction required above. A potential term proportional to (g_{\mu\nu}) drops out when contracted with a null vector.

The Ellis control source instead uses

\[
\varphi(l)=\arctan(l/b),\qquad
\varphi'(l)=\frac{b}{l^2+b^2},
\]

with reversed kinetic sign, giving

\[
T_{\mu\nu}k^\mu k^\nu
=-[\varphi'(l)]^2/(4\pi G)
=-\frac{b^2}{4\pi G(l^2+b^2)^2}.
\]

This exactly reproduces the radial null component. It does not show that PSU has a phantom degree of freedom.

## 4. Anti-Twin parity

On the symmetric Ellis background, the sheet exchange is (l\mapsto-l). The metric and required stress tensor are even. A source split can be defined by pulling the second-sheet tensor back to the first:

\[
T_{\rm even}=\tfrac12(T_++J^*T_-),\qquad
T_{\rm odd}=\tfrac12(T_+-J^*T_-).
\]

An exactly exchange-symmetric solution must have (T_{\rm odd}=0), unless another sector cancels it. The negative radial null contraction belongs to the even sector: it is not generated merely by choosing an odd Anti-Twin field.

## 5. What a PSU derivation must now supply

1. A covariant action (S_{\rm PSU}[g,\Psi_+,\Psi_-,A,\ldots]), including the sheet-exchange action.
2. The metric variation and resulting (T_{\mu\nu}^{\rm PSU}), with all interaction terms explicit.
3. Field equations admitting a regular two-ended solution with (alpha>0), (r(0)=b), (r'(0)=0), (r''(0)>0).
4. The derived radial null contraction equal to the negative expression above at the throat, without inserting it by hand.
5. Conservation identities, parity under Anti-Twin, and a perturbative stability analysis.
6. If the mechanism is modified gravity rather than matter in GR, an explicit effective gravitational coupling and proof that it is regular and has acceptable sign.

If PSU only supplies canonical minimally coupled fields in ordinary GR, this exact Ellis throat is ruled out by the NEC sign. A different theory (for example nonminimal coupling, higher-curvature terms, torsion, or a controlled effective stress tensor) would need its own field equations and consistency checks; it cannot be silently re-labelled as ordinary matter.

## 6. Reproducibility and epistemic labels

- **EXACT_ANALYTIC_INVERSE_SOURCE:** stress tensor required by the fixed Ellis metric.
- **EXACT_NEC_SIGN:** radial null energy is negative everywhere for (b>0).
- **EXACT_CONDITIONAL_NO_GO:** minimally coupled canonical NEC-respecting matter cannot alone source this fixed geometry.
- **EXACT_KNOWN_CONTROL:** the phantom scalar reproduces the required radial null component.
- **OPEN:** PSU action, PSU stress tensor, a PSU-sourced throat, stability, and observational viability.

Run:

```bash
python scripts/audits/psu_antitwin_throat_source_requirements.py --output docs/research/PSU_ANTITWIN_THROAT_SOURCE_REQUIREMENTS.json
python -m pytest -q tests/test_psu_antitwin_throat_source_requirements.py
```

## References

- Ellis–Bronnikov field equations and phantom action: https://link.springer.com/chapter/10.1007/978-3-031-42096-2_1
- Ellis–Bronnikov wormhole review and energy-condition discussion: https://link.springer.com/article/10.1140/epjc/s10052-020-8409-5
- Bronnikov, Skvortsova & Starobinsky, *Notes on wormhole existence in scalar-tensor and F(R) gravity*, https://arxiv.org/abs/1005.3262
- Canate, Sultana & Kazanas, *Ellis wormhole without a phantom scalar field*, https://pmc.ncbi.nlm.nih.gov/articles/PMC7787075/
