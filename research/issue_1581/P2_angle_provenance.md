# Issue #1581 / P2 — Provenance of the 16.4675604° and 22.5° angles

**Status:** EXACT_CERTIFICATE for the two stated formulas/values and for the fact that they are not the same angle under the standard snub-cube convention. The precise geometric referent of the source's 22.5° claim remains OPEN.

## 1. First angle: standard snub-cube twist

The standard uniform snub cube has twist angle
\[
\theta_{\rm snub}=\arctan\!\left(\frac{t-1}{t+1}\right),
\qquad t^3-t^2-t-1=0,\quad t>1,
\]
where \(t\) is the Tribonacci constant. Numerically,
\[
\theta_{\rm snub}=0.2874131487577776\ldots\ {\rm rad}
=16.46756040038636\ldots^\circ .
\]
This matches the NASA polyhedron datum and the Sandoval-Salazar construction value 16.47°.

## 2. Second angle: In2Infinity 22.5° claim

The In2Infinity transition description reports a \(22.5^\circ=\pi/8\) rotation of square faces in the rhombicuboctahedron-to-snub-cube transition. The available source text does **not** specify the rotation axis, moving panel set, fixed reference frame, or whether the angle is local or relative to the octagonal midsection. It must therefore be treated as a source-reported kinematic parameter, not as the standard snubification angle.

A third nearby value must also be kept separate: Robert Gray's Jitterbug VE–icosahedron angle is about \(22.23875609^\circ\), not \(22.5^\circ\).

## 3. Exact relation test

If the two were the same parameter, then
\[
\arctan\!\left(\frac{t-1}{t+1}\right)=\frac{\pi}{8}.
\]
Since \(\tan(\pi/8)=\sqrt2-1\), this would imply
\[
\frac{t-1}{t+1}=\sqrt2-1
\quad\Longrightarrow\quad
t=1+\sqrt2 .
\]
But substituting \(t=1+\sqrt2\) into the Tribonacci cubic gives
\[
t^3-t^2-t-1=(1+\sqrt2)^3-(1+\sqrt2)^2-(1+\sqrt2)-1
=2+2\sqrt2\ne0 .
\]
Therefore
\[
\boxed{\theta_{\rm snub}\ne \pi/8 .}
\]
Numerically,
\[
22.5^\circ-16.46756040038636^\circ
=6.03243959961364^\circ .
\]

## 4. Conclusion

- **Proved:** the two stated values have different exact formulas and different numerical values; under the standard snub-cube convention they cannot be the same twist parameter.
- **Open:** whether the source's \(22.5^\circ\) denotes a different frame angle, a half-step of the octagonal symmetry, a non-uniform intermediate configuration, or an error in the informal description.
- **Not claimed:** a common parametric family, a rigid kinematic path, or any physical interpretation.

## 5. Reproduction

```bash
PYTHONPATH=. python3 -m pytest tests/test_devin1581_angle_provenance.py -q
PYTHONPATH=. python3 scripts/audits/devin1581_angle_provenance.py
```

The audit writes `reports/DEVIN1581_P2_ANGLE_PROVENANCE.json`.
