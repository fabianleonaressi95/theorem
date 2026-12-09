# Case-3 second-order obstruction at the singular static lift

**Date:** 3 December 2026  
**Baseline:** PR #754 merged at `0e466133b4edac8f7e97e029af8876e396b0ae8e`  
**Implementation:** `scripts/audit_vesica_jitterbug_case3_second_order.py`  
**Status:** **NUMERICALLY VERIFIED SECOND-ORDER OBSTRUCTION** for the reconstructed ideal rigid-sector model at the special `theta_C=theta_D=2*pi/3` static lift. This is not a global non-lift theorem.

## 1. Mechanical geometry used

Stachel describes the HEUREKA connection as a rigid sector outside each common panel vertex. Its two revolute axes are the lines perpendicular to the two adjacent triangular panel planes; the sector's center angle is `pi-phi`, where the HEUREKA dihedral angle satisfies `cos(phi)=-1/3`. Thus the oriented panel-normal pair has
[
n_fcdot n_g=cos(pi-arphi)=rac13.
]
The two DAP axes intersect at the shared joint centre. The implementation uses the canonical local pair
[
u_1=(0,0,1),qquad
u_2=(sqrt{8/9},0,1/3),
]
and maps it rigidly to the corresponding pair of panel normals. Each panel-local hinge axis is its outward unit normal. No free sector angle, translation offset, or empirical fit is introduced.

Source: H. Stachel, “The HEUREKA-Polyhedron,” *Intuitive Geometry* 63 (1994), pp. 447–459, especially pp. 450–452. Stachel's source statement is that the perpendicular lines are the axes of rotation of the rigid connecting sector against the adjacent triangles, with center angle `pi-phi`.

## 2. Nonlinear closure map

For each of 24 panel–DAP revolute connections, the code imposes three point-coincidence residuals and two axis-collinearity residuals. The complete system has 20 rigid bodies, 24 revolute joints, and 120 scalar closure residuals:
[
F:SE(3)^{20}	omathbb R^{120}.
]
The reconstructed initial poses satisfy
- closure residual norm: `6.156216380434964e-16`;
- maximum absolute residual: `2.220446049250313e-16`.

## 3. Jacobian reconciliation

A central-difference Jacobian of the nonlinear closure map was compared against the independently assembled PR #754 instantaneous matrix. The comparison uses the same body-origin twist coordinates and reverses the two axis-row signs, which does not change the constraint row space.

| Quantity | Result |
|---|---:|
| Nonlinear Jacobian shape | 120 x 120 |
| Numerical rank | 113 |
| Nullity | 7 |
| Legacy Jacobian rank | 113 |
| Relative direct signed-Jacobian gap | 1.5840e-11 |
| Row-space projector gap | 1.1097e-10 |
| Internal tangent residual | 5.4665e-12 |
| Left nullity | 7 |

The rank threshold is `max(1e-9, 1e-9*s_max)`, chosen to avoid promoting finite-difference noise at approximately 1e-12 to an extra rank. The six rigid-body modes are separated; the projected nullspace has one nonzero singular value (approximately 1), with the other six at numerical zero. Thus the reconstructed nonlinear model recovers the single internal tangent reported in PR #754.

## 4. Second-order compatibility

In the local chart
[
p_b(t)=p_b(0)+t,v_b,qquad
R_b(t)=exp(t[omega_b]_	imes)R_b(0),
]
the directional Hessian is evaluated by the central second difference
[
H[v,v]approxrac{F(q_0+h v)-2F(q_0)+F(q_0-hv)}{h^2}.
]
Let (Y) be an orthonormal basis of the left nullspace (ker J^T). If a twice differentiable path exists with this tangent, its second-order acceleration (a) must solve
[
Ja+H[v,v]=0,
]
which requires
[
Y^T H[v,v]=0.
]

The measured left-null projection is nonzero and stable under three step sizes:

| Step h | ||H[v,v]|| | ||YᵀH[v,v]|| | max abs component |
|---:|---:|---:|---:|
| 2e-3 | 0.1925551660 | 0.07110570644 | 0.05401378595 |
| 1e-3 | 0.1925551708 | 0.07110570903 | 0.05401378795 |
| 5e-4 | 0.1925551705 | 0.07110570892 | 0.05401378782 |

The relative variation of the projected norm across these steps is below 1e-7. The obstruction is therefore not a finite-difference truncation artefact at the tested scales.

**Conclusion:** the unique internal instantaneous tangent of the reconstructed 20-body/24-revolute model is **not second-order integrable** at this special Case-3 static lift. No acceleration can satisfy all 120 closure equations to second order. This strengthens the earlier first-order quotient-tangent mismatch: the candidate is not the base point of a smooth one-parameter mechanism in this ideal model.

## 5. Scope and limitations

- This is a local result at one special static configuration, not a theorem for every Case-3 graph point.
- The model uses ideal zero-thickness rigid panels and binary sectors; it does not include physical clearance, material deformation, or joint compliance.
- The second-order obstruction rules out a smooth path with the computed tangent through this point for the specified model; it does not rule out disconnected configurations or other Case-3 realizations.
- No finite continuation is claimed, because the second-order necessary condition already fails.
- The conclusion is conditional on the ideal DAP interpretation reconstructed from Stachel's geometry. CAD-level sector thickness and collision clearance remain separate engineering questions.
