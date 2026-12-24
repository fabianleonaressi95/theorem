# Oriented Kerr two-cap matching at a timelike throat

**Status:** NUMERIC/ANALYTIC BENCHMARK for a cut-and-paste Kerr thin shell; **not** a vacuum wormhole solution and **not** the nonlocal FPS solution.

## 1. Why this is the correct next test

The scalar FPS horizon-displacement equation is even under spin reversal and cannot test the PSU/Anti-Twin orientation claim. The first object that can distinguish the two caps is the *oriented pullback of the induced metric and extrinsic curvature* at a proposed gluing hypersurface.

We therefore make one explicit, controlled benchmark: take two Kerr exterior regions, truncate each at a timelike hypersurface (r=r_0), and glue them. This is a standard thin-shell construction. It does not solve the field equations for a smooth throat; its purpose is to expose the matching and shell stress that a smooth/nonlocal PSU model would have to replace.

Use (G=c=M=1), (|a|<1), and choose (r_0>r_+=1+\sqrt{1-a^2}). The benchmark grid uses (r_0=3M), safely outside the Kerr horizon for all spins in the previous grid.

## 2. Kerr metric on the throat

In Boyer–Lindquist coordinates ((t,r,\theta,\phi)), define
[
\Sigma=r^2+a^2\cos^2\theta,\qquad
\Delta=r^2-2Mr+a^2.
]
The nonzero components needed are
[
g_{tt}=-(1-2Mr/\Sigma),\quad
g_{t\phi}=-2Mar\sin^2\theta/\Sigma,
]
[
g_{\theta\theta}=\Sigma,\quad
g_{\phi\phi}=\sin^2\theta
\left(r^2+a^2+2Ma^2r\sin^2\theta/\Sigma\right),
\quad g_{rr}=\Sigma/\Delta.
]
The hypersurface (r=r_0) is timelike if (\Delta(r_0)>0). Its induced metric is the (t,\theta,\phi) block.

## 3. Opposite-spin identification

Let the plus cap have (a_+=a), and the minus cap (a_-=-a). The naive identification (t_-=t_+,\theta_- =\theta_+,\phi_- =\phi_+) does **not** match the induced (t\phi) component: it changes sign.

Instead test the explicit gluing map
[
\iota:(t,\theta,\phi)_+\mapsto(t,\pi-\theta,-\phi)_-.
]
Its tangent Jacobian is (J=\operatorname{diag}(1,1,-1)). Because (g_{t\phi}) is odd in (a), the pullback (J^T h_-J) equals (h_+). All other induced components are even in (a). This gives an exact first-fundamental-form match, up to floating-point roundoff in the accompanying script.

**Interpretation:** the sign reversal of (a) is accompanied by reversal of the axial coordinate on the second cap. Whether this represents opposite physical angular momenta must be decided relative to a single globally oriented axial Killing field. The sign of a coordinate component alone is not an invariant statement.

## 4. Extrinsic curvature and the shell

For a constant-(r) surface in Boyer–Lindquist coordinates, (g_{ra}=0) for tangent indices (a\in\{t,\theta,\phi\}). With the unit normal directed from the throat into each retained exterior,
[
n^r=+\sqrt{\Delta/\Sigma},
\qquad
K_{ab}=\frac12\sqrt{\Delta/\Sigma}\,\partial_r g_{ab}.
]
Pull the minus-side tensor back with the same Jacobian (J). In the global normal convention the two outward normals point in opposite directions, so the jump is represented by the **sum** of the two outward-oriented extrinsic curvatures:
[
\mathcal K_{ab}=K^+_{ab}+\iota^*K^-_{ab}.
]
For Einstein gravity, the Israel surface stress tensor is
[
S_{ab}=-\frac1{8\pi}
\left(\mathcal K_{ab}-h_{ab}\,h^{cd}\mathcal K_{cd}\right).
]
The script evaluates this at a grid of polar angles and reports the maximum induced-metric mismatch, the trace and components of (S_{ab}), and the dimensionless shell norm. The shell is generally nonzero: this is a thin-shell source, not a vacuum matching.

A smooth throat would require a resolved transition region or modified field equations whose effective stress/connection terms reproduce the required junction data. Simply declaring the two Kerr metrics joined does not remove the shell.

## 5. Tetrad and Cartan connection matching

A coframe (e^A{}_{\mu}) on each side must satisfy
[
\iota^*g^- = g^+\quad\Longleftrightarrow\quad
\iota^*e^- = \Lambda(x)e^+,
\qquad \Lambda(x)\in SO(1,3)
]
on the throat, for a chosen orthonormal frame. For the standard Carter orthonormal coframe, the pullback under this map gives the Lorentz-frame relation \\(\Lambda=\operatorname{diag}(1,1,-1,-1)\\) in the \\(0,1,2,3\\) frame: it is a proper, time-orientation-preserving rotation by \\(\pi\\) in the \\(2\\)-\\(3\\) plane. The spin connection must transform as
[
\iota^*\omega^-=
\Lambda\omega^+\Lambda^{-1}
-d\Lambda\,\Lambda^{-1}.
]
These are frame-covariant matching conditions. A discontinuity in a chosen tetrad is not itself physical if it is a Lorentz gauge transformation; the connection transformation must be included.

For an independent Einstein–Cartan/teleparallel connection, also compute the pullback jump in torsion,
[
T^A=de^A+\omega^A{}_B\wedge e^B,
]
and curvature,
[
R^A{}_B=d\omega^A{}_B+\omega^A{}_C\wedge\omega^C{}_B.
]
The metric Israel tensor above is the GR thin-shell benchmark; it is not a substitute for the junction conditions of a specified torsionful or nonlocal theory.

## 6. Reproducible calculation

Run:
```bash
python scripts/audit_kerr_opposite_spin_throat.py --r0 3 --spins 0.3 0.5 0.7 0.9 --n-theta 101
```
The script uses a centered finite difference for (\partial_r g_{ab}), checks the exact induced-metric pullback, and evaluates the Israel tensor in the common throat chart. The derivative step is reduced in a repeat run to check numerical stability.

The machine-readable table is `research/data/KERR_OPPOSITE_SPIN_THIN_SHELL_2026-12-13.csv`; the reproduction program is `scripts/audit_kerr_opposite_spin_throat.py`; regression tests are in `tests/test_kerr_opposite_spin_throat.py`.

## 7. What this establishes — and what remains open

- **Established analytically:** the map (\phi_-=-\phi_+) makes the induced three-metric agree for the pair (a,-a).
- **Calculated numerically:** the extrinsic-curvature jump and the corresponding GR thin-shell stress tensor for the stated benchmark.
- **Not established:** a vacuum or matter-free throat; a smooth PSU–Anti-Twin solution; a solution of FPS nonlocal gravity; Cartan torsion supported by the throat; or a physical identification of the 49 Q6 mixed modes with rotation.
- **Next mathematical step:** choose a smooth throat profile (r(l)), construct a single global tetrad and axial Killing field, and solve the field equations (including the specified nonlocal kernel and/or independent connection) rather than imposing a thin shell by hand.

## References

1. W. Israel, “Singular hypersurfaces and thin shells in general relativity,” *Nuovo Cimento B* **44** (1966), 1–14; erratum **48** (1967), 463.
2. E. Poisson, *A Relativist's Toolkit*, Cambridge University Press (2004), chapters on junction conditions.
3. V. P. Frolov and J. Pinedo Soto, “Nonlocal Modification of the Kerr Metric,” *Symmetry* **15** (2023), 1771, DOI: 10.3390/sym15091771, arXiv:2308.00114. Their nonlocal Kerr–Schild construction is distinct from this exact-GR thin-shell benchmark.
