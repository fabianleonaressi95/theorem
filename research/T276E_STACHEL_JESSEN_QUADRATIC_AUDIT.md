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


## 7. Recovered H3 spectral thread: the quadratic is already an operator

The earlier repository work contains a second, more developed realization of the same polynomial. It must be kept distinct from the count identity (240=2\cdot120).

The exact source is:
- `research/H3_FLAG_LAPLACIAN_QUADRATIC_POLYNOMIAL_FOLLOWUP_2026-12-06.md`;
- `audits/h3_flag_exact_spectrum.py`;
- `tests/test_h3_flag_exact_spectrum.py`.

The construction identifies the abstract Coxeter group
\[
H_3\cong A_5\times C_2
\]
using three exact permutation generators (r_i=(a_i,1)), with pair-product orders (5,3,2). They generate all 120 elements. Right multiplication gives the exact 120-vertex, 3-regular, bipartite flag Cayley graph. Its integer Laplacian is
\[
L_{\rm flag}=3I-A_0-A_1-A_2.
\]

The existing audit computes the exact characteristic polynomial:
\[
\begin{aligned}
\chi_L(z)={}&z(z-6)(z-4)^6(z-2)^6\\
&\cdot(z^4-16z^3+91z^2-216z+181)^3\\
&\cdot(z^4-12z^3+48z^2-74z+35)^4\\
&\cdot(z^4-12z^3+48z^2-70z+23)^4\\
&\cdot(z^4-8z^3+19z^2-12z+1)^3\\
&\cdot(z^5-18z^4+123z^3-394z^2+581z-306)^5\\
&\cdot(z^5-12z^4+51z^3-92z^2+65z-12)^5.
\end{aligned}
\]
There are 30 distinct real eigenvalues; the multiplicities sum to 120. The exact factors, rather than the rounded eigenvalue table, are the certificate.

The polynomial
\[
q(z)=\frac12+\frac{z}{120}+\frac{z^2}{240}
\]
therefore defines the already-studied exact operator
\[
Q_{\rm flag}=q(L_{\rm flag}).
\]
Because (q'(z)=(1+z)/120>0) on ([0,6]), its 30 distinct eigenvalues remain distinct and retain the Laplacian multiplicities. Exact consequences already recorded include
\[
\frac12 I\preceq Q_{\rm flag}\preceq\frac7{10}I,
\qquad \operatorname{tr}Q_{\rm flag}=69,
\qquad \text{mean eigenvalue}=\frac{23}{40}.
\]
The exact matrix entries also give diagonal (23/40), edge entries (-1/30), and row sum (1/2). Thus (Q_{\rm flag}) is positive definite but not entrywise nonnegative and is not a Markov/positive-averaging kernel.

**Crucial variable distinction:** in this functional calculus, the input (z) is a Laplacian eigenvalue. In the original scalar response statement (f(x)), the meaning of (x) was not established. The operator (q(L_{\rm flag})) is a valid, exactly audited spectral construction; it does not prove that the physical/geometric response variable is a Laplacian eigenvalue, nor why the coefficients (1/120) and (1/240) are selected. That coefficient-origin question remains OPEN. The exact flag count, exact H3 spectrum, and exact Q6-square count are three established ingredients, but no canonical flag-to-square bijection or coefficient-selection intertwiner follows from their cardinalities.

## 8. Exact parameter dictionary and the explicit Stachel trajectory

For the edge-division vertex family, the two nonzero coordinate magnitudes are (t) and (1-t). The positive Coxeter–Stott shape parameter is therefore
\[
s_{\rm shape}(t)=\frac{\max(t,1-t)}{\min(t,1-t)}.
\]
If an oriented ratio is desired, one may instead use
\[
s_{\rm or}(t)=\frac{t}{1-t};
\]
the reflection/orientation label must then be carried separately. The two conventions are reciprocal. This is why a table that writes (s=t/(1-t)) **or** ((1-t)/t) is acceptable only if it explicitly records the orientation convention.

Landmarks:
- (t=1/2\): (s_{\rm shape}=1), cuboctahedral ratio;
- (t=1/\Phi\) and (1/\Phi^2\): (s_{\rm shape}=\Phi), regular-icosahedral ratio;
- (t=1/3\) and (2/3\): (s_{\rm shape}=2), Jessen vertex ratio.

In the chosen cyclic coordinate convention the exact vertex-set comparison in the audit is direct at (t=1/3), and reflected at (t=2/3). Both are similar to the Jessen set. Do not silently call these two oriented configurations identical.

The repository's Stachel source transcription also gives
\[
\ell(t)=\sqrt{3t^2-3t+1},\quad
\sin\tau=\frac{t\sqrt3}{2\ell(t)},\quad
\cos\tau=\frac{2-3t}{2\ell(t)},
\]
and the explicit local trajectory
\[
a_{13}(\tau)=\left(
\frac23\sin2\tau,\;
\frac13+\frac23\cos2\tau,\;
\frac{2\sqrt2}{3}\sin\tau
\right).
\]
Substitution at the two Jessen-ratio parameters gives exact landmarks:
\[
t=\frac13:\quad \tau=\frac\pi6,\quad
a_{13}=\left(\frac{\sqrt3}{3},\frac23,\frac{\sqrt2}{3}\right);
\]
\[
t=\frac23:\quad \tau=\frac\pi2,\quad
a_{13}=\left(0,-\frac13,\frac{2\sqrt2}{3}\right).
\]
Both points have exact squared norm 1. The audit now tests these values and the parameter dictionary.

**Boundary:** these are exact evaluations of one explicitly parameterized trajectory point at each landmark. They do not yet generate the full twelve-point Stachel orbit in one common frame, nor prove that the orbit's pairwise-distance matrix equals that of the completed Jessen polyhedron. The next reachability certificate must construct all twelve trajectory vertices from Stachel's symmetry/edge incidence, then compare their complete distance matrix and panel/joint constraints with Jessen's 20-face structure. The vertex-set ratio test and a single (a_{13}) trajectory point are complementary checks, not interchangeable proofs.

## 9. Next audit: T276-D0.7 / exact M_O-to-Jessen reachability

1. Derive the exact map between Stachel's edge parameter (t), the Coxeter–Stott shape parameter (s), and the orientation/reflection label.
2. Generate all twelve moving vertices from (a_{13}(\tau(t))) and the correct HEUREKA symmetry action, not from an independently guessed coordinate orbit.
3. Compare the full pairwise squared-distance multiset and incidence graph with the twelve Jessen vertices at (t=1/3,2/3).
4. Compare all eight equilateral panels and twelve special sectors/hinges; distinguish Stachel's moving-panel complex from Jessen's completed 20-face polyhedron.
5. Keep the 48-by-42 M_O screw-constraint Jacobian result at its existing epistemic status (NUMERICALLY VERIFIED for the stated joint model); do not upgrade it to an exact global mobility proof.
6. In parallel, retain the exact H3 (q(L_{\rm flag})) spectrum as a separate recognized thread. Any proposed coupling to the Stachel parameter must define an operator/intertwiner and derive the variable identification; do not set (x=t) by convenience.

