# Einstein-tensor and NEC audit for the smooth rotating throat

**Status: OPEN / REPRODUCIBLE SYMBOLIC CALCULATION ADDED. No numerical Einstein-tensor result is asserted in this note until the script has been run and its output reviewed.**

## Geometry under audit

[
ds^2=-dt^2+dl^2+r(l)^2d\theta^2+
r(l)^2\sin^2\theta[d\phi-\Omega(l)dt]^2,
]
[
r(l)^2=r_0^2+l^2,qquad
\Omega(l)=\frac{2J_0l}{(r_0^2+l^2)^2}.
]

The orthonormal coframe is
[
e^0=dt,quad e^1=dl,quad e^2=r,d\theta,quad
e^3=r\sin\theta(d\phi-\Omega dt).
]

## Calculation committed

`scripts/audit_smooth_rotating_throat_einstein.py` constructs the exact coordinate metric, computes its Christoffel symbols, Ricci tensor, scalar curvature and Einstein tensor with SymPy, then transforms the Einstein tensor to the throat orthonormal frame. It evaluates radial and azimuthal null contractions for requested values of (J_0).

Run:
```bash
python -m pip install sympy
python scripts/audit_smooth_rotating_throat_einstein.py --r0 1 --J0 0 0.1 0.25 0.5 --theta 1.5707963267948966 --output research/data/SMOOTH_ROTATING_THROAT_EINSTEIN_2026-12-13.json
```

The null vectors tested in the orthonormal frame are (k_r=(1,1,0,0)) and (k_\phi=(1,0,0,1)). Their contractions are (G_{\hat a\hat b}k^\hat a k^\hat b). In units (G=c=1), the corresponding effective-source contraction is divided by (8\pi).

## Interpretation rules

- A negative null contraction signals violation of the null energy condition in that tested direction.
- A nonnegative result in these two directions does not prove the NEC for every null direction.
- The effective tensor (G_{\mu\nu}/(8\pi)) is the source required by this metric in ordinary GR. It is not evidence that such matter exists.
- This is not yet a solution of Einstein–Cartan, teleparallel, or Frolov–Zelnikov nonlocal gravity.
- No torsion is inferred from the coframe exterior derivative alone. A spin connection and action must be specified.

## Next gate

Run the script in the repository's supported Python environment, inspect exact symbolic expressions and numerical output, add regression tests for the (J_0=0) limit and parameter scaling, and only then promote any statement about NEC violation or rotational support from OPEN to a verified status.
