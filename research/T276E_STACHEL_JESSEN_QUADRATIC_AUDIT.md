# T276-E: Stachel M_O, Jessen vertex locus, and the 120/240 quadratic

**Status:** exact parameter/vertex-shape identities; complete mechanism identification OPEN; quadratic geometric origin CONDITIONAL.

## 1. Stachel's exact motion data

Primary source: H. Stachel, “The HEUREKA-Polyhedron”, 1991, pp. 448–450:
https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf

For an octahedron of edge length 1, Stachel inserts eight equilateral triangles. The twelve new vertices divide the octahedral edges in a common ratio (t:(1-t)). The inscribed triangle side is
[
l(t)=\sqrt{3t^2-3t+1}.
]
After dilation by (1/l(t)), the moving triangles have unit side. The motion (M_O) exists for (0\leq t\leq1).

The angle between adjacent moving triangular panels is constant:
[
\tan(\varphi/2)=\sqrt2,\qquad
\sin(\varphi/2)=\sqrt{2/3},\qquad
\cos\varphi=-1/3.
]
This constant panel-to-panel dihedral cosine is rational and does **not** contain the golden ratio. But Stachel also defines a different angle, the rotation \\(\\tau(t)\\) of each inscribed triangle relative to its original octahedral face:
\\[
\\sin\\tau=\\frac{t\\sqrt3}{2\\sqrt{3t^2-3t+1}},\\qquad
\\cos\\tau=\\frac{2-3t}{2\\sqrt{3t^2-3t+1}}.
\\]
At the golden-section parameters, this second cosine does contain the golden-field data:
\\[
t=1/\\Phi:\quad \\cos^2\\tau=\\frac{7-3\\sqrt5}{16},
\\qquad
t=1/\\Phi^2:\quad \\cos\\tau=\\frac{\\sqrt{10}}4.
\\]
So the precise distinction is: \\(\\cos\\varphi=-1/3\\) is the fixed hinge-panel dihedral; \\(\\cos\\tau(t)\\) is the golden-parameter-dependent face-rotation cosine. This is the cosine/section-golden link that must be retained in the synthesis.

The golden-section values
[
t=\frac{\sqrt5-1}{2}=\frac1\Phi,
\qquad
t=\frac{3-\sqrt5}{2}=\frac1{\Phi^2}
]
give the regular icosahedral closure (Stachel, p.449). Thus Φ enters the **motion parameter**, while the constant panel dihedral cosine remains −1/3.

## 2. Exact parameter comparison with the Coxeter–Stott/Jessen vertex family

The edge-division coordinates, up to a common scale, have nonzero coordinate magnitudes (t) and (1-t):
[
(\pm(1-t),\pm t,0)
]
and cyclic permutations. Their shape is determined by the ratio
[
r(t)=\frac{\max(t,1-t)}{\min(t,1-t)}.
]

Consequently:
- (t=1/2\Rightarrow r=1): cuboctahedral vertex ratio;
- (t=1/\Phi) or (1/\Phi^2\Rightarrow r=\Phi): regular icosahedral vertex ratio;
- (t=1/3) or (2/3\Rightarrow r=2): Jessen vertex ratio.

At (t=1/3), the edge-division points are exactly
[
(\pm2/3,\pm1/3,0)
]
and cyclic permutations. Multiplying all coordinates by 3 gives the Jessen vertex set
[
(\pm2,\pm1,0)
]
and cyclic permutations. At (t=2/3) the two nonzero coordinate magnitudes are exchanged, giving the same set. This is an exact similarity statement about the **twelve vertices**.

The parameter conventions must be recorded carefully. If the Coxeter–Stott family is written (V(s)=\operatorname{CycPerm}(\pm s,\pm1,0)), then (s=2) is Jessen and (s=\Phi) is the regular icosahedron. The reciprocal convention (s=1/2) or (1/\Phi) gives the same vertex shape after a common scale and exchange of the two nonzero coordinate slots.

## 3. What the vertex identity does and does not prove

Stachel's moving object has eight equilateral moving triangular panels. His completed HEUREKA structure also uses twelve rigid connecting sectors/joints; see pp.449–450. Jessen's completed orthogonal icosahedron has 20 triangular faces: eight equilateral and twelve isosceles. Its standard coordinate model has 24 short edges of length \(\sqrt6\), six long edges of length 4, and right/reflex-right dihedral angles.

The exact coincidence of the twelve vertex positions at (t=1/3) does **not** by itself prove that:
1. Stachel's twelve connecting sectors are exactly the twelve Jessen isosceles faces;
2. their hinge axes and rigid constraints agree;
3. the completed 20-face Jessen polyhedron is a configuration of the same linkage;
4. the closed Jessen polyhedron has a finite flex.

These require a separate incidence and constraint audit. In particular, Stachel's fixed angle \(\varphi\) is the angle between the eight moving triangular panels, while Jessen's right/reflex-right dihedrals refer to the completed polyhedron's face pairs. They are different geometric quantities unless an explicit face/sector identification is proved.

Jessen reference: https://mathworld.wolfram.com/JessensOrthogonalIcosahedron.html
Coordinate and face data: https://www.dmccooey.com/polyhedra/Jessen.html

## 4. Recovered quadratic function

The earlier repository dossier is PR #646, merged into main:
https://github.com/fabianleonaressi95/theorem/pull/646
File: `research/DODECA_ICOSAHEDRON_Q6_QUADRATIC_ORIGIN_2026-11-30.md`.

The exact function is
[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}
=\frac12+\frac{x(x+2)}{240}.
]
Its exact calculus is:
[
f'(x)=\frac{x+1}{120},\qquad f''(x)=\frac1{120},
]
and for the forward difference (\Delta f(x)=f(x+1)-f(x)),
[
\Delta f(x)=\frac{2x+3}{240},\qquad
\Delta f(0)=\frac1{80},\qquad
\Delta^2 f(x)=\frac1{120}.
]
Do not confuse the derivative (f'(0)=1/120) with the forward difference (\Delta f(0)=1/80).

The finite counts are exact:
- dodecahedral flags: (120);
- Q6 square 2-faces: (\binom62 2^4=240=2\cdot120);
- (f(0)=1/2), (f(4)=3/5), (f(6)=7/10), (f(7)=61/80).

The earlier dossier explicitly concludes:
- the rewrite (f=1/2+x/120+x^2/240) is an exact count-level rewrite;
- the conditional Taylor derivation assumes equal initial response and constant second derivative, both (1/120);
- flag cardinality alone does not determine the observable, coordinate, or update operator;
- the unweighted flag-graph Laplacian and the tested Q6 square-incidence quotient do not derive this quadratic;
- geometric realization of the quadratic remains OPEN.

Thus the 120/240 normalization is an established arithmetic/combinatorial correspondence, not yet a proven dynamical law.

## 5. Joint T276-E audit target

The next exact question is whether a naturally defined path coordinate (x=x(t)), a flag observable, or a weighted incidence operator connects the quadratic response to the Stachel/Jessen motion. Do not fit (x(t)) merely to reproduce the polynomial. Test candidate observables from the actual 120 dodecahedral flags, 240 Q6 squares, the twelve moving vertices, and the eight-panel/12-sector linkage; require invariance under the relevant symmetry group and derive the recurrence from the operator.

The attached script/tests certify rational finite arithmetic and the direct/reflected vertex-set similarity. They do **not** claim a geometric derivation of (f) or complete Jessen linkage reachability.

## 6. Reproduction

```bash
PYTHONPATH=. python3 -m unittest tests.test_t276e_stachel_quadratic_audit
python3 audits/t276e_stachel_quadratic_audit.py
```

Epistemic labels:
- Stachel parameter values and formulae: source-reported exact algebraic identities.
- Jessen vertex-set similarity at (t=1/3,2/3): EXACT_CERTIFICATE (up to global similarity; direct at 1/3, reflected at 2/3).
- Full 20-face/linkage constraint identity: OPEN.
- (120/240) counts and polynomial finite differences: EXACT_CERTIFICATE.
- Geometric origin of the quadratic response: CONDITIONAL / OPEN.
