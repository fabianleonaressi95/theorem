# Smooth rotating two-ended throat: a controlled geometric ansatz

**Status: DEFINITION / NUMERIC REGULARITY AUDIT.** This is a smooth Lorentzian geometry chosen as a test bed. It is not asserted to solve Einstein, Einstein–Cartan, teleparallel, or Frolov–Zelnikov equations.

## 1. Purpose

The Kerr cut-and-paste calculation established that an induced-metric match is possible but that the GR Israel tensor is nonzero for the chosen thin-shell gluing. The next step is not to erase that shell by assertion. It is to replace the discontinuous junction by a smooth proper-distance coordinate and explicitly define a two-ended geometry whose fields remain differentiable through the throat.

Use coordinates ((t,l,\theta,\phi)), with (l\in\mathbb R), (r_0>0), and
[
r(l)=\sqrt{r_0^2+l^2}.
]
The throat is at (l=0), where (r=r_0), (r'=0), and (r''=1/r_0>0).

## 2. Rotating ultrastatic ansatz

Choose
[
\boxed{
ds^2=-dt^2+dl^2+r(l)^2d\theta^2
+r(l)^2\sin^2\theta\,[d\phi-\Omega(l)dt]^2
}
]
with
[
\boxed{
\Omega(l)=\frac{2J_0l}{(r_0^2+l^2)^2}.
}
]
Here (J_0) has dimensions of length squared (in (G=c=1) units), so \(\Omega\) has dimensions of inverse length. The shift is smooth and odd:
[
\Omega(-l)=-\Omega(l),\qquad
\Omega(0)=0,\qquad
\Omega'(0)=\frac{2J_0}{r_0^4}.
]
At either asymptotic end, \(\Omega(l)\sim 2J_0/l^3\), so the induced cross term has the Kerr-like leading falloff \(g_{t\phi}\sim-2J_0\sin^2\theta/|l|\), with opposite signed angular momentum parameter on the two ends when referred to the same axial coordinate.

This is a *localized rotating Ellis-type ansatz*, not an exact Kerr exterior: it is ultrastatic in the ADM lapse (\(N=1\)) and does not include a Schwarzschild/Kerr mass monopole. Its purpose is to isolate the odd rotational shift and the throat regularity before introducing a lapse/mass profile.

## 3. Metric components and regularity

The nonzero coordinate components are
[
g_{tt}=-1+r^2\sin^2\theta\,\Omega^2,\quad
g_{t\phi}=-r^2\sin^2\theta\,\Omega,
]
[
g_{ll}=1,\quad g_{\theta\theta}=r^2,\quad
g_{\phi\phi}=r^2\sin^2\theta.
]
The determinant is
[
\boxed{\det g=-r^4\sin^2\theta.}
]
It is independent of \(\Omega\), negative away from the polar coordinate axes, and finite and nonzero at the throat. The coordinate degeneracy at \(\sin\theta=0\) is the usual spherical-coordinate degeneracy, not a throat singularity. The inverse radial component is \(g^{ll}=1\); the hypersurfaces \(l=\mathrm{constant}\) are timelike and the throat is not a Killing horizon of this ansatz.

The orthonormal coframe is
[
e^0=dt,\quad e^1=dl,\quad e^2=r\,d\theta,\quad
e^3=r\sin\theta(d\phi-\Omega dt),
]
and \(g=-(e^0)^2+(e^1)^2+(e^2)^2+(e^3)^2\).

## 4. Cartan calculation: what is fixed and what is not

The coframe is now explicit, but a physical torsion cannot be inferred from \(de^A\) alone. In a Riemann–Cartan description one must specify the independent spin connection:
[
T^A=de^A+\omega^A{}_B\wedge e^B,\qquad
R^A{}_B=d\omega^A{}_B+\omega^A{}_C\wedge\omega^C{}_B.
]
For the Levi-Civita connection, \(T^A=0\) and the connection is determined by the coframe. For a teleparallel formulation, the connection is flat but generally torsionful; its inertial spin connection must be chosen covariantly. Setting \(\omega^A{}_B=0\) in a spherical coframe without the corresponding inertial spin connection would introduce frame-inertial torsion and is not accepted as a physical PSU torsion result.

A subsequent calculation must therefore compare:
1. Levi-Civita geometry: \(T^A=0\), nonzero Riemann curvature in general.
2. Covariant teleparallel geometry: \(R^A{}_B=0\), torsion determined with a proper inertial spin connection.
3. Einstein–Cartan geometry: independent \(\omega^A{}_B\), with torsion fixed by a specified matter spin current or action.

No one of these is silently substituted for another.

## 5. Symmetry and two-ended interpretation

The metric coefficients obey:
- \(g_{tt},g_{ll},g_{\theta\theta},g_{\phi\phi}\) are even in \(l\);
- \(g_{t\phi}\) is odd in \(l\);
- \(r(l)\) is even and \(\Omega(l)\) is odd.

This gives a precise parity benchmark for a two-ended rotating configuration. The sign of angular momentum must still be defined using one globally fixed orientation of the axial Killing field \(\partial_\phi\) and the outward orientation at each asymptotic end. A sign flip in a coordinate component alone is not a complete invariant charge calculation.

## 6. Reproducible audit

Run:
```bash
python scripts/audit_smooth_rotating_throat.py --r0 1 --J0 0.1 --points 1001
```
The script checks the throat derivatives, parity, determinant identity, Lorentzian signature through the sampled domain, and asymptotic \(g_{t\phi}\) falloff. It does not solve field equations or compute a stress tensor.

## 7. Next required dynamics

To turn this geometry into a physical model, specify a lapse \(N(l,\theta)\), a matter/connection action, and boundary conditions at both ends. Then compute the Einstein tensor (or the chosen modified field equations), the effective stress tensor, and the Cartan connection with a covariant inertial prescription. Only after that can one ask whether a nonlocal Frolov–Zelnikov operator supports the throat without exotic matter, and whether the Q6 decomposition \(1+7+7+49\) can be realized as invariant subspaces of the resulting operator.

**Status ledger**
- Smooth two-ended metric and coframe: **DEFINED**.
- Throat regularity and parity checks: **NUMERICALLY AUDITABLE**.
- Vacuum solution: **OPEN**.
- Einstein–Cartan/teleparallel field-equation solution: **OPEN**.
- Frolov–Zelnikov nonlocal support: **OPEN**.
- PSU/Anti-Twin charge-transfer interpretation: **OPEN**.
- Q6 49-mode realization: **OPEN**.

## References

1. M. Morris and K. Thorne, “Wormholes in spacetime and their use for interstellar travel: A tool for teaching general relativity,” *American Journal of Physics* **56** (1988), 395–412.
2. H. G. Ellis, “Ether flow through a drainhole: A particle model in general relativity,” *Journal of Mathematical Physics* **14** (1973), 104–118.
3. V. P. Frolov and J. Pinedo Soto, “Nonlocal Modification of the Kerr Metric,” *Symmetry* **15** (2023), 1771, DOI: 10.3390/sym15091771, arXiv:2308.00114.
