# Q6 radial-shell and angular-isotropy preflight (T163/T169)

**Status:** `NUMERICALLY_VERIFIED_FINITE_CARRIER_DIAGNOSTIC`. This is a geometric preflight for a future areal-radius construction, not a Schwarzschild result.

## Construction

The audit reuses the already-defined T163 cut-and-project coordinates exposed by the T169 geometry builder. With the convention
[
X_4(q)=(t_q,x_q,y_q,z_q),
]
it forms the Euclidean spatial radius
[
r_q^{(E)}=\sqrt{x_q^2+y_q^2+z_q^2}
]
and the unit direction (n_q=(x_q,y_q,z_q)/r_q^{(E)}). The Euclidean norm is used only on the spatial slice; it is not the Lorentzian norm.

## Finite results

The 64 vertices fall into four radial shells with populations
[
(12,20,20,12).
]
The shell radii, radial moments, and complete machine-readable report are stored in
`results/json/q6_radial_shell_isotropy_2026-11-30.json`.

The direction set is antipodally paired under (q\mapsto q\oplus 63). Its equal-weight second and fourth angular moments satisfy
[
\frac1{64}\sum_q n_q^i n_q^j=\frac{\delta^{ij}}3,
]
[
\frac1{64}\sum_q n_q^i n_q^j n_q^k n_q^l
=\frac{\delta^{ij}\delta^{kl}+\delta^{ik}\delta^{jl}+\delta^{il}\delta^{jk}}{15}
]
to numerical precision. Thus the 64 directions pass the spherical 4-design moment test. This is stronger than isotropic covariance alone, but it does not prove rotational invariance at all angular orders or of the full connection/face data.

## What this enables — and what it does not

The result supports a **candidate radial-shell analysis**: one can now investigate shell-to-shell observables without inventing a radius. It does not yet supply an areal radius. In particular, no 2-surface triangulation, induced 2-metric, discrete area (A(r)), or (r_{\rm areal}=\sqrt{A(r)/(4\pi)}) has been constructed.

The next geometric gate is to define, independently of any Schwarzschild target:
1. a spatial 2-complex or closed polyhedral surface associated with each shell or shell boundary;
2. its induced edge lengths/area weights from the spatial coframe;
3. a gauge- and refinement-stable area (A);
4. the candidate areal radius (r_{\rm areal}=\sqrt{A/(4\pi)});
5. angular multipole diagnostics for the Cartan connection and torsion, not only for vertex directions.

Only after those steps could one test whether an approximately spherical exterior sector exists. A radial coordinate based solely on vertex distance is not an areal coordinate.

## Reproduction

```bash
python -m unittest discover -s tests -p "test_q6_radial_shell_isotropy.py" -v
python audits/q6_radial_shell_isotropy.py
```

**Epistemic boundary:** finite shell counts and angular moments are `NUMERICALLY_VERIFIED`; continuum spherical symmetry, an areal radius, lapse, mass, Schwarzschild matching, Kruskal regularity, and resolution of T163/T166 remain `OPEN`.


## Recorded numerical values

The four shell radii in the uncalibrated T163 spatial coordinate units are:

| Radius | Vertices |
|---:|---:|
| 0.437016024449 | 12 |
| 0.643886483299 | 20 |
| 1.041830214874 | 20 |
| 1.144122805635 | 12 |

The radial moments are \(\langle r^2\rangle=0.75\) and \(\langle r^4\rangle=0.75\). The antipodal-pairing residual is exactly zero in the reported floating-point calculation. The second- and fourth-angular-moment Frobenius residuals are \(1.2423\times10^{-16}\) and \(1.8101\times10^{-16}\), respectively.

The audit output is committed in `results/json/q6_radial_shell_isotropy_2026-11-30.json`; the full focused workflow passed in [run 46472053098](https://github.com/fabianleonaressi95/theorem/actions/runs/46472053098).
