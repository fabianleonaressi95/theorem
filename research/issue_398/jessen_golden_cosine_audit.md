# Jessen icosahedron and the golden-ratio cosine in the extended Jitterbug

**Scope:** exact algebraic audit of Stachel's transformation-angle formula at the two golden-ratio landmarks and at the two Jessen vertex parameters. This note distinguishes the transformation angle from the Jessen panel dihedral angle.

## 1. Stachel transformation angle

Use the Coxeter–Stott edge parameter \(t\in[0,1]\) and
\[
\ell(t)^2=3t^2-3t+1,
\qquad
\sin\tau(t)=\frac{t\sqrt3}{2\ell(t)},
\qquad
\cos\tau(t)=\frac{2-3t}{2\ell(t)}.
\]
Consequently,
\[
\cos^2\tau(t)=\frac{(2-3t)^2}{4(3t^2-3t+1)},
\qquad
\sin^2\tau(t)=1-\cos^2\tau(t).
\]
The sign of \(\cos\tau\) is the sign of \(2-3t\); squaring alone loses the branch information.

## 2. Golden-ratio landmarks

Let \(\Phi=(1+\sqrt5)/2\). The two complementary golden parameters are
\[
t_+=\Phi^{-1}=\frac{\sqrt5-1}{2},
\qquad
t_-=\Phi^{-2}=\frac{3-\sqrt5}{2},
\qquad t_++t_-=1.
\]
At both values,
\[
\ell(t_+)^2=\ell(t_-)^2=7-3\sqrt5.
\]
Substitution gives the exact identities
\[
\boxed{\cos^2\tau(t_+)=\frac{7-3\sqrt5}{16}},
\qquad
\boxed{\cos^2\tau(t_-)=\frac58}.
\]
Since both parameters are less than \(2/3\), both cosines are positive:
\[
\cos\tau(t_+)=\frac{\sqrt{7-3\sqrt5}}4,
\qquad
\cos\tau(t_-)=\frac{\sqrt{10}}4.
\]
The corresponding squared sines are \((9+3\sqrt5)/16\) and \(3/8\), respectively. These are two different points on the transformation branch, not one universal “golden cosine”.

The Coxeter–Stott shape ratio is
\[
\frac{\max(t,1-t)}{\min(t,1-t)}.
\]
It equals \(\Phi\) at both complementary parameters. This is the geometric golden-ratio landmark associated with the regular-icosahedral shape in this parametrization.

## 3. One shape-ratio coordinate links the golden and Jessen landmarks

There is a useful exact way to place the two landmarks on the same one-parameter family without identifying their angles. Define the unoriented Coxeter–Stott shape ratio
\[
\rho=\frac{\max(t,1-t)}{\min(t,1-t)}\geq1.
\]
For a fixed \(\rho\), the two complementary parameter branches are
\[
t_{\rm low}=\frac1{1+\rho},\qquad
t_{\rm high}=\frac{\rho}{1+\rho}=1-t_{\rm low}.
\]
Substitution into Stachel's formula gives
\[
\ell(t)^2=\frac{\rho^2-\rho+1}{(1+\rho)^2},
\]
and the two branch cosines become
\[
\boxed{\cos\tau_{\rm low}(\rho)=
\frac{2\rho-1}{2\sqrt{\rho^2-\rho+1}}},
\qquad
\boxed{\cos\tau_{\rm high}(\rho)=
\frac{2-\rho}{2\sqrt{\rho^2-\rho+1}}}.
\]
These formulas retain the branch sign; the high branch has zero cosine at \(\rho=2\).

Now the relation is transparent:
- At \(\rho=\Phi\), the two parameters are \(t_{\rm low}=\Phi^{-2}\) and \(t_{\rm high}=\Phi^{-1}\): the regular-icosahedral golden landmark.
- At \(\rho=2\), the two parameters are \(t_{\rm low}=1/3\) and \(t_{\rm high}=2/3\): the Jessen vertex landmark and its reflected parameter branch.

Thus the golden and Jessen configurations sit on the same shape-ratio axis \(\rho\in[\Phi,2]\), with two complementary transformation-angle branches. This is a genuine algebraic bridge between the landmarks, but it does **not** make the Jessen dihedral angle golden, nor does it establish that the whole interval is a physically traversable rigid-panel mechanism. The existing Gray–Stachel continuation and the exact vertex-coordinate identification remain separate evidence.

## 3. Jessen landmarks are different

The Jessen vertex realization occurs at \(t=1/3\), and the complementary parameter \(t=2/3\) gives the reflected orientation. At these values,
\[
\tau(1/3)=\frac\pi6,
\qquad
\tau(2/3)=\frac\pi2,
\]
with
\[
\cos\tau(1/3)=\frac{\sqrt3}{2},
\qquad
\cos\tau(2/3)=0.
\]
The Coxeter–Stott shape ratio is \(2\), not \(\Phi\). Thus the golden-icosahedral landmarks and the Jessen landmarks must not be conflated.

For the Jessen orthogonal icosahedron, the panel dihedral angle is a separate quantity: the interior dihedral convention gives right/reflex angles (90°/270°), hence \\(\\cos\\varphi=0\\). This is **not** \\(\\cos\\tau(t)\\). Any diagram must label \\(\\tau\\) (transformation parameter) and \\(\\varphi\\) (panel dihedral) separately.

## 4. Exact identities versus mechanism claims

- **EXACT_ALGEBRAIC:** the substitutions and radical identities above, independently checked in tests/test_jessen_golden_cosine.py using rational arithmetic in \(\mathbb Q(\sqrt5)\).
- **EXACT_COORDINATE (existing Coxeter–Stott audit):** the \(t=1/3\) vertex set matches the Jessen coordinate realization up to the recorded scale; \(t=2/3\) is its reflected orientation.
- **LITERATURE-SUPPORTED:** Stachel's extended Jitterbug construction and the Jessen orthogonal icosahedron.
- **OPEN:** whether measured Vesica circle phases calibrate \(t\), \(\tau\), Gray pseudo-arclength, or a physical actuator coordinate.
- **NOT CLAIMED:** that the golden-ratio cosine is the Jessen dihedral cosine, or that a static Vesica phase set determines the mechanical branch parameter.

## 5. Reproduction

\`\`\`bash
python -m unittest tests.test_jessen_golden_cosine -v
\`\`\`

Primary geometric reference: H. Stachel, “The HEUREKA-Polyhedron” (1991), https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf.
