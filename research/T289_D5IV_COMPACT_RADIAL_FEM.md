# T289 — Compact (D_5^{IV}) radial Dirichlet spectrum by weighted FEM

**Status:** NUMERIC finite-element audit; no exact eigenvalues and no D5–Q6 intertwiner claimed.  
**Continues:** PR #1648 (Cartan radial operator and compact truncation), PR #1660 (T279-bis period-5/H3 degree-five blocks).

## 1. The fixed Cartan problem

We use the already derived symmetric space
[
X=SO_0(2,5)/(SO(2)	imes SO(5)),
]
with restricted root system (B_2), positive roots
[
e_1-e_2,quad e_1+e_2,quad e_1,quad e_2,
]
multiplicities ((1,1,3,3)), and
[
ho=rac52e_1+rac32e_2.
]

For (T>0), the K-invariant quotient of the geodesic ball is
[
Omega_T={(t_1,t_2):t_1>t_2>0, t_1^2+t_2^2<T^2}.
]
The radial density is
[
J(t_1,t_2)=
sinh(t_1-t_2)sinh(t_1+t_2)
(sinh t_1)^3(sinh t_2)^3.
]
The self-adjoint Dirichlet problem is fixed by the weighted form
[
mathcal E_T[F,G]=int_{Omega_T}J,
abla Fcdot
abla G,dt_1dt_2,
qquad
langle F,Gangle_T=int_{Omega_T}JFG,dt_1dt_2.
]
Only the outer geodesic arc is Dirichlet. The chamber walls are Weyl quotient walls and are treated by the weighted weak form; they are not set to zero.

## 2. Numerical method

Set (t_1=rcos	heta, t_2=rsin	heta), with
(0le r<T), (0le	hetalepi/4). Then
[
dt_1dt_2=r,dr,d	heta,qquad
|
abla F|^2=|F_r|^2+r^{-2}|F_	heta|^2.
]
We assemble the weighted stiffness and mass matrices using tensor-product Q1 elements and (3	imes3) Gauss–Legendre quadrature. Nodes on (r=T) are removed to impose the outer Dirichlet trace. No Dirichlet values are imposed on the two angular walls.

This is a conforming Rayleigh–Ritz discretization of the stated weighted weak problem. The computed eigenvalues are approximate upper bounds for the corresponding variational eigenvalues; the reported mesh sequence is a convergence diagnostic, not an exact certificate.

## 3. First five modes at (T=1)

| Mesh (N_r	imes N_	heta) | (lambda_1) | (lambda_2) | (lambda_3) | (lambda_4) | (lambda_5) |
|---|---:|---:|---:|---:|---:|
| (36	imes24) | 66.054995 | 131.498308 | 157.978403 | 217.147478 | 266.718582 |
| (48	imes32) | 65.992027 | 131.174435 | 157.891924 | 216.165245 | 266.204417 |
| (72	imes48) | 65.946922 | 130.942493 | 157.829597 | 215.462226 | 265.834843 |

The first five eigenvalues decrease under these nested refinements, consistent with the conforming variational construction. The computation does not claim that the (72	imes48) values are fully converged.

At the finest listed mesh the ratios to the ground mode are
[
(1, 1.985574, 2.393282, 3.267207, 4.031042).
]

## 4. Comparison with Pellis's within-shell sequence

For the corrected Euclidean shell Dirichlet problem, the within-one-shell ratios are exactly
[
rac{lambda_q}{lambda_1}=q^2=(1,4,9,16,25,ldots).
]
The first five ordered (D_5^{IV}) radial ratios above are not this sequence. In particular, the second ratio is approximately (1.986), not (4). We do not reindex, fit, or select a subsequence to manufacture agreement.

This is a negative result for the **naive first-five ordered-mode comparison only**. It does not rule out a separately defined transverse-mode reduction, another geometrically justified spectral sector, or a limiting comparison. Those would be new mathematical problems and must be specified before testing.

## 5. Radius dependence

Using the (48	imes32) mesh:

| Truncation radius (T) | (lambda_1(T)) | (T^2lambda_1(T)) |
|---:|---:|---:|
| 0.5 | 238.898599 | 59.724650 |
| 1.0 | 65.992027 | 65.992027 |
| 1.5 | 33.974844 | 76.443398 |

The dimensionless quantity (T^2lambda_1(T)) is not constant. This is expected: hyperbolic geodesic balls at different radii are not Euclidean homothetic copies. A single scale-free shell law cannot be inferred by simply multiplying by (T^2).

## 6. Relation to T279-bis and Q6

T279-bis has already established exact finite-dimensional facts: the period-5 class-sum compression yields two non-scalar degree-five (A_5	imes C_2) blocks, and each fails to commute with the corresponding T280 face-energy block. T289 supplies an independently computed continuum-side radial spectrum.

**No map between these objects has yet been constructed.** In particular:
- the finite (5	imes5) Fourier blocks are not identified with the first five D5 radial modes;
- the D5 radial eigenvalues are not claimed to be eigenvalues of either finite block;
- no heat-trace equality, spectral convergence, or (D_5^{IV})-to-Q6 intertwiner is claimed.

The next legitimate bridge is to freeze a Q6 self-adjoint operator and compare a stated invariant (for example a normalized heat trace) with a specified D5 truncation and a refinement scheme. The noncommuting T279-bis blocks mean that the choice of Q6 operator and symmetry sector must be explicit; one cannot replace both by a single scalar without losing information.

## 7. Reproduction

```bash
python -m pip install numpy scipy
python -m audits.t289_d5iv_compact_fem_crosswalk
python -m unittest tests.test_t289_d5iv_compact_fem_crosswalk -v
```

## 8. Epistemic ledger

| Statement | Status |
|---|---|
| (B_2) roots, multiplicities, (ho), and (J) | inherited exact Cartan reduction under the stated normalization |
| Weighted weak Dirichlet formulation | exact variational formulation |
| First five eigenvalues at finite mesh | NUMERIC |
| Decrease under the three listed nested meshes | NUMERIC variational convergence diagnostic |
| First-five ratio comparison with Pellis (q^2) | NUMERIC; no match observed |
| D5–Q6 spectral intertwiner or convergence theorem | OPEN |
| PSU/Anti-Twin or (alpha_{m em}) interpretation | OPEN |
