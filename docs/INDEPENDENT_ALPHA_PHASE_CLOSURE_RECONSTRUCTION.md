# Independent alpha reconstruction: two-sphere phase closure and Q6/C6 audit

**Status:** research reconstruction; tree-level equation independently reproduced; physical derivation and higher-order series remain open.

## 1. Provenance and scope

This note recovers the user's earlier line of work (4 November 2026), before the recent Pellis GSR/Unity audits. The relevant route was associated with Artur Novais's 2026 preprint, *Phase closure in three dimensions and electromagnetic coupling*, DOI [10.21203/rs.3.rs-10060472/v1](https://doi.org/10.21203/rs.3.rs-10060472/v1). The available abstract reports a two-intersecting-sphere phase-closure model, a tree-level inverse coupling near 137.190, and higher-order corrections. The present repository audit does not claim to have independently reproduced the entire preprint.

The objective is narrower and falsifiable: reconstruct the geometry, solve the stated closure equation without inserting measured alpha, expose the angular-measure dependence, and keep the higher-order correction claims separate until their derivation is available.

## 2. Tree-level geometry

Let two equal spheres have radius (R), centre separation (d), and normalized separation
[
s=d/R.
]
The reported normalized sphere-to-intersection-lens volume ratio is
[
mathcal V(s)=rac{V_{sphere}}{V_{lens}}
=rac{16}{(4+s)(2-s)^2}.
]
The phase-closure condition used in the reconstruction is
[
rac{16}{(4+s)(2-s)^2}=pisqrt{1-alpha^2},
qquad s=1-kalpha.
]
For a specified (k), this is a scalar nonlinear equation. The code solves it by bisection; no CODATA alpha is passed to the solver.

With the uniform-angle prescription (k=sqrt2), the numerical root is
[
alpha^{-1}=137.1901260816ldots
]
(up to the precision of the numerical solve). This reproduces the earlier tree-level value 137.190126082.

## 3. The angular measure is a physical assumption, not a harmless normalization

The coefficient (k=sqrt2) was obtained in the earlier reconstruction from
[
A'=rac1piint_0^pi rac{Asin	heta}{sqrt2},d	heta
=rac{sqrt2}{pi}A,
]
with uniform measure (d	heta/pi) and (A=pialpha). This yields the first-order displacement (delta s_1=sqrt2alpha), hence (k=sqrt2).

But uniform (	heta) is not the isotropic measure on directions in three dimensions. For isotropic spherical normals,
[
dmu(	heta)=rac12sin	heta,d	heta,
qquad langlesin	hetaangle=racpi4,
]
which changes the coefficient to
[
k_{iso}=rac{pi^2}{4sqrt2}=1.7447160499ldots
]
and the same closure equation then gives
[
alpha^{-1}approx169.335824.
]
This is a sensitivity test, not an automatic refutation: the model might define a different phase-sampling measure, but it must justify that measure from a physical or variational principle. Until then, the tree-level numerical result is conditional on the uniform-angle postulate.

## 4. Higher-order terms: preserve, do not overclaim

The previous reconstruction recorded the following correction ansatz:
[
delta s_1=sqrt2alpha,
]
[
delta s_2=-(pi-1)(alpha/pi)^2,
]
[
delta s_3=-rac12left(1-rac1{epi}ight)(alpha/pi)^3,
qquad
delta s_4=+rac12left(1-rac1{epi}ight)(alpha/pi)^4.
]
Previously reported order-by-order inverse values were:
- tree: 137.190126082;
- second order: 137.036072851;
- third order: 137.035999006;
- fourth order: 137.035999177;
- fifth order: approximately 137.035999177.

These are historical reported values, **not yet reproduced by this repository**. The exact rule for inserting each (delta s_n) into (s), the fifth-order term, and the derivation of the coefficients must be recovered from the full source. The code preserves the four expressions as provenance only and intentionally does not generate corrected alpha values from an assumed sign convention.

## 5. Relation to the independent Weyl / C6 / Q6 work

The 4 November line also included a separate algebraic construction:
[
C_6=rac12B^TAB,qquad C_6^2=5I_6,
]
with eigenvalues (pmsqrt5), each of multiplicity three, and projectors
[
P_pm=rac12left(I_6pmrac{C_6}{sqrt5}ight).
]
The Weyl helicity projectors
[
Pi_pm(hat p)=rac12(I_2pmoldsymbolsigmacdothat p)
]
were checked numerically.

However, the proposed transfer of C6 anisotropy to Q6 by edge weights (w_e=|C_{6,dd}|+1) failed: since (C_6) has zero diagonal, all 192 Q6 edge weights equal one. Thus the proposed Q6 weighting is isotropic and does not encode C6 anisotropy. A later positive coupling ansatz (H=mu I_6+eta C_6), (mu=sqrt5|eta|+arepsilon), (K=D^T(I_{64}otimes H)D), is a valid positive-semidefinite algebraic construction (for (arepsilon>0)) but no physical axis-to-Q6 intertwiner or derivation of alpha was established.

**Conclusion:** the two-sphere closure and the C6/Q6/Weyl algebra are two distinct mathematical strands. Their bridge is a research problem, not an established derivation of the electromagnetic coupling.

## 6. Reproducibility

Run:
```bash
python -m audits.independent_alpha_phase_closure
python -m unittest discover -s tests -p 'test_independent_alpha_phase_closure.py' -v
```

The tests cover the overlap formula, the tree-level root, the angular-measure sensitivity, and finite correction terms. They do not validate the physical model or the higher-order series.

## 7. Immediate open tasks

1. Obtain and transcribe the full Novais manuscript equations defining the higher-order corrections.
2. Derive the angular measure from a symmetry/variational principle, or state it as a free model choice.
3. Reproduce each order's alpha root from one explicit recursion for (s(alpha)).
4. Perform sensitivity analysis over admissible measures and geometric assumptions.
5. Construct a genuine equivariant map or intertwiner connecting C6/Weyl data to Q6 cochains; do not use diagonal edge weights that erase anisotropy.
6. Only after these steps, test whether the geometric phase-closure operator has a spectral formulation comparable with the Pellis GSR ansatz.

## References

- Artur Novais, *Phase closure in three dimensions and electromagnetic coupling* (2026), DOI [10.21203/rs.3.rs-10060472/v1](https://doi.org/10.21203/rs.3.rs-10060472/v1). The abstract reports the tree-level 137.190 value and higher-order geometric corrections; the current audit does not treat the abstract as proof of the detailed expansion.
- NIST/CODATA 2022 recommended inverse fine-structure constant: 137.035999177(21). Used only as a comparison benchmark, not as an input to the tree-level root.
