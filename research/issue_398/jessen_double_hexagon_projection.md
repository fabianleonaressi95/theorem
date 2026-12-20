# T276-Jessen projection: exact concentric double-hexagon certificate

**Status:** exact orthographic projection of the 12 Jessen vertex coordinates; candidate comparison with the two T142 phase families; no claim that the projection is a Vesica or that a pentagon is a Jessen face.

## 1. Coordinate model and projection

Use the audited Jessen vertex set
\[
V_J=\operatorname{CycPerm}(\pm2,\pm1,0),
\]
with the cyclic convention already used in `audits/t276e_stachel_quadratic_audit.py`. Project orthogonally onto the plane perpendicular to \(n=(1,1,1)\). An orthogonal basis of that plane is
\[
u=\frac{(1,-1,0)}{\sqrt2},\qquad
v=\frac{(1,1,-2)}{\sqrt6}.
\]
For \(p=(x,y,z)\), its projected coordinates are
\[
X=\frac{x-y}{\sqrt2},\qquad
Y=\frac{x+y-2z}{\sqrt6}.
\]
Equivalently, after multiplying both plane coordinates by \(\sqrt6\), use
\[
(X',Y')=(\sqrt3(x-y),\;x+y-2z).
\]
This common scale does not affect angles or similarity.

## 2. Exact split into two regular hexagons

Direct substitution of the twelve vertices gives exactly six points with
\[
X'^2+Y'^2=28
\]
and six points with
\[
X'^2+Y'^2=12.
\]
Within the outer six-point set, every consecutive chord in angular order has squared length 28; within the inner six-point set, every consecutive chord has squared length 12. Since each chord equals the corresponding circumradius, both sets are regular hexagons.

Thus the projection is exactly a pair of concentric regular hexagons with radii
\[
R_{\rm out}=\sqrt{28}=2\sqrt7,\qquad
R_{\rm in}=\sqrt{12}=2\sqrt3
\]
in the common scaled plane coordinates. Their radius ratio is
\[
\boxed{\frac{R_{\rm out}}{R_{\rm in}}=\sqrt{\frac73}}.
\]
In the original orthonormal plane coordinates, divide both radii by \(\sqrt6\); the ratio is unchanged.

The relative angular registration of the two hexagons is also exact. Modulo the 60-degree rotational symmetry, the smaller positive offset \(\delta\) satisfies
\[
\boxed{\cos\delta=\sqrt{\frac{27}{28}}=\frac{3\sqrt3}{2\sqrt7}},
\qquad
\delta\approx10.89339465^\circ.
\]
This follows by taking the dot product of an outer vertex and its nearest inner vertex after the common scaling. It is a Jessen projection invariant for the specified axis and coordinate convention.

## 3. What this gives to the Vesica/T142 programme

This is a non-arbitrary source of a **double six-cycle**: the twelve Jessen vertices project to two concentric regular hexagons. It is therefore a concrete geometric object against which the two phase families \(\theta^+\) and \(\theta^-\) can be tested.

A possible registration protocol is:
1. choose one outer projected vertex as angular zero;
2. order the six outer vertices counterclockwise and attach the T142 labels \((1,3,2,6,4,5)\);
3. order the six inner vertices counterclockwise and record their offset \(\delta\) relative to the outer ring;
4. compare the measured phase-family offset and radius ratio with \(\delta\) and \(\sqrt{7/3}\), using held-out configurations.

This is a candidate correspondence, not an established identification of the physical Vesica's two circles with the two projected rings. In particular, the projected rings are **concentric**; the two circles defining a Vesica have distinct centers. An additional transformation or geometric construction would be needed to turn one into the other.

## 4. Where the pentagon and golden ratio enter

A regular pentagon inscribed in either projected circumcircle has
\[
\frac{d_5}{s_5}=\Phi.
\]
That identity is exact, but the twelve projected Jessen vertices themselves split into two six-cycles, not a canonical five-cycle. Therefore the pentagon is an overlay/test polygon unless a separate Jessen edge/face/projection incidence selects five directions.

The Jessen projection has now supplied exact hexagonal radii and a relative phase. It has **not** supplied a pentagonal subset or shown that \(\Phi\) equals a Jessen length ratio. The pentagonal golden invariant, the double-hexagon ratio \(\sqrt{7/3}\), and the Stachel shape landmarks \(\rho=\Phi\) and \(\rho=2\) must remain distinct.

## 5. Evidence ledger

| Claim | Status |
|---|---|
| The 12 audited Jessen vertices project to two six-point rings for normal (1,1,1) | **EXACT_CERTIFICATE** |
| Each ring is a regular hexagon | **EXACT_CERTIFICATE** |
| Radius ratio is sqrt(7/3) | **EXACT** |
| Relative phase satisfies cos(delta)=sqrt(27/28) modulo 60 degrees | **EXACT** |
| The two rings are the physical Vesica circles | **OPEN; not identical as projected** |
| The inner/outer rings encode theta-minus/theta-plus | **OPEN; testable calibration hypothesis** |
| A canonical pentagon is selected by Jessen incidence | **OPEN** |
| The pentagon Phi ratio is a Jessen edge ratio | **NOT ESTABLISHED** |

## 6. Reproduction

\`\`\`bash
python -m unittest tests.test_jessen_double_hexagon_projection -v
\`\`\`

The regression test uses the exact coordinate family and floating-point checks with tight tolerances for square roots. The closed-form identities above are algebraic; the test is a computational regression, not a Lean proof certificate.
