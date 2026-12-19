# Ellis–Bronnikov throat with icosahedral angular sampling and Anti-Twin exchange

**Branch:** `research/ellis-antitwin-icosahedral-throat-2026-12-19`  
**Status:** exact known continuum background + finite angular mesh audit; not a PSU microphysical derivation.

## 1. Why this is the next controlled model

The Jitterbug vertex circumradius has a maximum at its VE checkpoint, so it cannot be identified directly with the minimum areal radius of a Frolov throat. Rather than forcing that map, this audit takes a known two-ended solution of general relativity as an independent radial background and uses the 600-cell's icosahedral vertex link as an angular sampling mesh.

The Ellis–Bronnikov ultrastatic wormhole is

\[
ds^2=-c^2dt^2+dl^2+(l^2+b^2)d\Omega_2^2,
\qquad l\in\mathbb R,
\]

with

\[
r(l)=\sqrt{l^2+b^2},\quad \alpha(l)=1.
\]

It has two asymptotically flat ends (l\to\pm\infty), a throat at (l=0), and

\[
r(0)=b,\quad r'(0)=0,\quad r''(0)=1/b>0.
\]

This gives the proper-radial two-sheet geometry without inventing a reparameterization of the Jitterbug coordinate.

## 2. Exact source and energy-condition cost

In the convention

\[
S=\frac1{16\pi G}\int d^4x\sqrt{-g}
\left(R+2\nabla_\mu\phi\nabla^\mu\phi\right),
\]

the solution is supported by a massless phantom scalar

\[
\phi(l)=\arctan(l/b),\qquad
R_{\mu\nu}=-2\partial_\mu\phi\partial_\nu\phi.
\]

Useful curvature invariants are

\[
R=-\frac{2b^2}{(l^2+b^2)^2},\qquad
R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}
=\frac{12b^4}{(l^2+b^2)^4}.
\]

In an orthonormal frame,

\[
\rho=p_l=-\frac{b^2}{8\pi G(l^2+b^2)^2},\qquad
p_\perp=+\frac{b^2}{8\pi G(l^2+b^2)^2}.
\]

Thus the radial null-energy combination is

\[
\rho+p_l=-\frac{b^2}{4\pi G(l^2+b^2)^2}<0.
\]

This is an exact classical solution, but it requires exotic phantom matter and violates the radial NEC. It is a mathematical control model, not evidence that PSU supplies such a source.

## 3. Role of the 600-cell link

The 600-cell vertex link is a regular icosahedral (S^2) mesh with 12 vertices, 30 edges and degree 5. On the unit sphere, adjacent vertices have dot product (1/\sqrt5), hence chord

\[
a_0=\sqrt{2-\frac2{\sqrt5}}.
\]

At radial coordinate (l), the physical angular chord is

\[
a(l)=r(l)a_0=\sqrt{l^2+b^2}\sqrt{2-\frac2{\sqrt5}}.
\]

At the throat this becomes (a(0)=b a_0). The mesh is an angular sampling of each continuum (S^2) section. It is not yet a refined FEEC/DEC scheme and no spectral convergence is claimed.

## 4. Anti-Twin sheets

For the symmetric Ellis background, the sheet exchange can be defined by

\[
\mathsf J:(l,\Omega,i)\mapsto(-l,-\Omega,p(i)),
\]

where (p) is the antipodal permutation of the twelve icosahedral vertices. It obeys (mathsf J^2=1), preserves the metric, and the scalar profile is odd:

\[
r(-l)=r(l),\qquad \phi(-l)=-\phi(l).
\]

Thus the two sheets are now geometrically meaningful: they are the two proper-radial ends of a specified Lorentzian manifold. This is stronger than merely postulating two copies of Q6. It is still a background isometry, not a derivation of the PSU Anti-Twin dynamics or a map from the Q6 64 states to the icosahedral link.

## 5. PSU scale

The throat parameter (b) remains free in the exact Ellis solution. Choosing (b=\ell_P/2) is allowed as a PSU scale hypothesis, but it is an external model choice; it is not selected by the field equations or by the icosahedral geometry. The audit keeps (b) symbolic and uses (b=1) only for dimensionless numerical checks.

## 6. Epistemic status

- **EXACT_KNOWN_ANALYTIC_SOLUTION:** Ellis metric, throat conditions, phantom scalar, curvature, and radial NEC violation in the stated convention.
- **EXACT_REGULAR_POLYHEDRAL_GEOMETRY:** icosahedral angular mesh and antipodal involution.
- **NUMERICALLY_CHECKED:** finite residual checks of the scalar and Einstein equations over radial samples.
- **OPEN:** PSU microphysical source for the phantom stress tensor; derivation of (b=\ell_P/2); Q6-to-icosahedron map; FEEC/DEC convergence; asymmetric Frolov lapse; perturbative stability and observational viability.

## 7. Reproduction

```bash
python scripts/audits/ellis_antitwin_icosahedral_throat.py --output docs/research/ELLIS_ANTITWIN_ICOSAHEDRAL_THROAT.json
python -m pytest -q tests/test_ellis_antitwin_icosahedral_throat.py
```

References: Ellis–Bronnikov wormholes are the standard ultrastatic phantom-scalar solutions; see the review of the proper-radial form and two asymptotic ends in https://link.springer.com/article/10.1140/epjc/s10052-020-8409-5 and the field-equation/action convention in https://link.springer.com/chapter/10.1007/978-3-031-42096-2_1.
