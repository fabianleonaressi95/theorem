# PSU–Anti-Twin: nonminimal scalar–torsion minisuperspace equations

Date: 2026-12-10

**Status:** `EXACT_CERTIFICATE` for the Euler–Lagrange equations obtained by varying the stated diagonal, one-dimensional reduction. **OPEN** for the full covariant tetrad and inertial-spin-connection equations, their antisymmetric constraints, stability, and a PSU microscopic interpretation.

## 1. Why this is the next model class

The fixed T² geometry has a strictly negative radial null projection in Einstein-equivalent TEGR. The exact two-flux reconstruction reproduces its source, but both Maxwell sectors have the phantom sign. Healthy minimally coupled scalar and Yang–Mills fields obey the NEC and cannot replace those sectors. A nonminimal scalar–torsion coupling changes the gravitational field equations themselves, so the former effective Einstein-source tensor must not be reused as the complete matter tensor.

We therefore test, rather than assume physically, the restricted action
[
S_{m red}=int dl,dtdxdy,eleft[
left(rac{M^2}{2}+F(phi)ight)T
-rac12(phi')^2-V(phi)ight],
quad e=NH_1H_2.
]
Use the diagonal proper-distance coframe
[
e^0=Ndt,quad e^1=dl,quad e^2=H_1dx,quad e^3=H_2dy,
]
and define
[
A=N'/N,quad a=H_1'/H_1,quad b=H_2'/H_2,qquad
oxed{T:=2[ab+A(a+b)]}.
]
The sign and normalization of (T) are fixed by this displayed convention; changing the torsion-scalar convention changes the signs in the action and equations.

## 2. Exact reduced Euler–Lagrange equations

Direct variation of the reduced action with respect to (N,H_1,H_2,phi), with no use of Einstein equations, gives
[
oxed{egin{aligned}
0={}&(M^2+2F)(a'+a^2+b'+b^2+ab)
+2F_{,phi}phi'(a+b)+V+	frac12phi'^2,\
0={}&(M^2+2F)(A'+A^2+b'+b^2+Ab)
+2F_{,phi}phi'(A+b)+V+	frac12phi'^2,\
0={}&(M^2+2F)(A'+A^2+a'+a^2+Aa)
+2F_{,phi}phi'(A+a)+V+	frac12phi'^2,\
0={}&phi''+(A+a+b)phi'-V_{,phi}+F_{,phi}T.
end{aligned}}
]
The first three equations correspond, respectively, to lapse, (H_1), and (H_2) variation; the last is the scalar equation. The script derives the Euler–Lagrange operator from the one-dimensional Lagrangian and checks each displayed equation symbolically.

## 3. What the equations do and do not establish

- They are necessary equations within the diagonal, static, (T^2)-symmetric truncation.
- They do **not** establish that the full covariant theory admits this ansatz. A full tetrad variation, inertial spin-connection variation, and antisymmetric/off-diagonal equations are still required.
- The reduced system has radial reparameterization gauge fixed by (g_{ll}=1). Consequently one equation may be related to the others by the radial Noether identity; it must not be counted as an independent propagating equation without a constraint analysis.
- The coupling (F(phi)T) cannot be declared stable merely because the scalar kinetic term is canonical. The tensor/scalar kinetic matrix, characteristic speeds, and constraint rank must be computed on a solution.
- A candidate solution must be checked against the throat conditions (N(0)>0), (H_i(0)>0), (N'(0)=H_i'(0)=0), and against both asymptotic ends. It must also reproduce the required geometry through these modified equations, not by inserting the old TEGR effective source.

## 4. Immediate throat constraints

For smooth even (N,H_1,H_2,phi), one has (A(0)=a(0)=b(0)=phi'(0)=0) and (T(0)=0). The reduced equations therefore imply
[
egin{aligned}
(M^2+2F_0),[a'_0+b'_0]+V_0&=0,\
(M^2+2F_0),[A'_0+b'_0]+V_0&=0,\
(M^2+2F_0),[A'_0+a'_0]+V_0&=0,\
phi''_0-V_{,phi}(phi_0)&=0.
end{aligned}
]
If (M^2+2F_0
e0), subtracting the first three equations yields the necessary isotropy of the second derivatives:
[
oxed{a'_0=b'_0=A'_0.}
]
This is a sharp constraint of this *reduced action and ansatz*, not a theorem about general scalar–torsion gravity. If (M^2+2F_0=0), the equations instead force (V_0=0) at the throat and the effective tensor coefficient degenerates; that branch requires a separate strong-coupling/constraint analysis and is not accepted as a healthy solution.

## 5. Reproducibility and status

Run:
```bash
python scripts/audit_psu_scalar_torsion_minisuperspace.py
python -m unittest tests.test_psu_scalar_torsion_minisuperspace
```

| Claim | Status |
|---|---|
| Reduced Euler–Lagrange equations | `EXACT_CERTIFICATE` |
| Throat constraints under smooth even profiles | `PROVED` within the reduced ansatz |
| Full covariant tetrad/spin-connection equations | `OPEN` |
| Existence of a regular two-ended solution | `OPEN` |
| Ghost/gradient stability and strong-coupling analysis | `OPEN` |
| PSU–Anti-Twin microscopic identification and Q6 coupling | `OPEN` |

This result does not yet solve the exotic-source problem. It replaces a phantom matter reconstruction by a precisely defined modified-gravity test whose full covariant consistency and stability remain to be established.
