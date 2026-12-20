# Vesica–pentagon–hexagon–Jessen bridge: exact chord geometry and limits

**Status:** exact circle/chord identities; proposed geometric bridge; no asserted embedding into the Jessen until a vertex/edge map is specified.

## 1. Why “a circle contains a pentagon or hexagon” is not enough

A circle of radius R can circumscribe regular polygons of any integer order n >= 3. Merely drawing a pentagon and a hexagon in a circle creates no canonical map between their vertices, and no implication for a three-dimensional polyhedron. The meaningful data are the central angles, chord lengths, diagonal lengths, and a specified registration between the two polygonal samplings.

## 2. Exact regular pentagon and hexagon chord data

For a common circumradius R:

- regular hexagon side: s_6 = 2 R sin(pi/6) = R;
- regular pentagon side: s_5 = 2 R sin(pi/5);
- regular pentagon diagonal: d_5 = 2 R sin(2 pi/5).

The pentagon diagonal-to-side ratio is exactly
\[
\frac{d_5}{s_5}=\frac{\sin(2\pi/5)}{\sin(\pi/5)}
=2\cos(\pi/5)=\Phi.
\]
The common-radius normalized chords are
\[
\frac{s_5}{R}=\sqrt{\frac{5-\sqrt5}{2}},
\qquad
\frac{d_5}{R}=\sqrt{\frac{5+\sqrt5}{2}},
\qquad
\frac{s_6}{R}=1.
\]
In particular, the golden ratio appears from the pentagon's own chord/diagonal geometry, not from an imposed Jitterbug parameter.

The hexagon has central step 60 degrees; the pentagon has central step 72 degrees. Their angular grids do not coincide except at the circle center. A common circumcircle therefore gives a shared metric scale, not a vertexwise identification.

## 3. Vesica-specific geometry

For two equal circles of radius R whose centers are separated by d (0 < d < 2R), their common chord has length
\[
L_{\rm int}=2\sqrt{R^2-d^2/4}.
\]
The half-angle subtended at either center is
\[
\alpha=\arccos\!\left(\frac{d}{2R}\right).
\]
For the canonical Vesica with d=R, the intersection chord is \(\sqrt3 R\), and the corresponding full central angle is 120 degrees. This gives a concrete circular datum to compare with the 60-degree hexagonal step and 72-degree pentagonal step; it does not itself produce a regular pentagon or a regular hexagon.

A meaningful Vesica construction must specify which circle is used as circumcircle, the center separation d/R, the angular zero, orientation, and the map from the six measured/labelled phase points to the chosen chord or arc data.

## 4. What would constitute the Jessen bridge

The Jessen orthogonal icosahedron has 12 vertices, 30 edges and 20 triangular faces. The current Coxeter–Stott audit records the Jessen vertex configuration at t=1/3 (and the reflected t=2/3 branch) up to the stated scale/orientation convention. The shape-ratio coordinate is rho=2 there, whereas the regular-icosahedral golden landmark has rho=Phi.

To establish a Vesica-to-Jessen bridge, provide an explicit map from the Vesica-derived circle data to:
1. a selected 12-point Jessen vertex set (or a specified projection/section of it);
2. a labelled subset of its 30 edges and 20 faces;
3. a metric rule preserving the relevant normalized chord/edge ratios;
4. the T142 six-cycle and T101 eight-panel labels, without forcing a 6-to-8 bijection.

A pentagonal diagonal ratio Phi is a candidate invariant to test against the golden Jitterbug landmark. It is not equal by definition to the Jessen edge ratio rho=2. The two landmarks must remain distinct.

## 5. Falsifiable next test

For a chosen Vesica registration, compute a descriptor such as
\[
I_{5,6}=\left(\frac{s_5}{R},\frac{d_5}{R},\frac{s_6}{R},
\frac{L_{\rm int}}R,\frac dR\right).
\]
For a candidate Jessen projection/section, compute the corresponding normalized chord and edge descriptor. Compare after allowing only the declared similarity scale and orientation; do not fit arbitrary independent scales to each component. A match would be evidence for that particular registered construction, not a universal equivalence of the two objects.

## 6. Evidence ledger

| Statement | Status |
|---|---|
| Regular pentagon diagonal/side = Phi | **EXACT** |
| Regular hexagon side = circumradius | **EXACT** |
| Canonical equal-radius Vesica (center separation R) intersection chord = sqrt(3) R | **EXACT** |
| A common circle alone identifies pentagon and hexagon vertices | **FALSE** |
| Vesica phase cycle canonically determines a Jessen vertex/edge map | **OPEN** |
| The golden pentagon invariant matches a specified Jessen section | **OPEN; requires explicit section/map** |
| Shape-ratio landmarks rho=Phi and rho=2 coincide | **FALSE; distinct landmarks** |

## 7. Reproduction

\`\`\`bash
python -m unittest tests.test_vesica_pentagon_hexagon_jessen -v
\`\`\`

This regression test checks standard trigonometric identities numerically; it is not a formal proof-assistant certificate and does not claim a physical mechanism.
