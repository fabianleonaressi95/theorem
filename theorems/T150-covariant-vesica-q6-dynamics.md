# T150 — Covariant Vesica–Q6 dynamics: gauge-invariant action and field equation

**Classification:** exact finite-dimensional variational and gauge-covariance theorem, conditional only on the stated unitary-link and temporal-connection data.  
**Status:** mathematical framework specified; no physical identification, fitted dynamics, or continuum limit is claimed.

## 1. Purpose and relation to T144–T149

T144 proves the exact scalar identity
\[
\|[L,M_f]\|_F^2=E(f)
\]
on the six-dimensional hypercube graph \(Q_6\), with \(L=6I-A\) and the doubled directed-edge convention. T145 computes the exact coordinate compression to the six Vesica support labels \(S=(3,5,9,4,2,14)\), with spectrum \(\{5,5,6,6,7,7\}\). Neither result supplies a preferred physical connection or a physical time evolution.

T150 makes the next mathematical step explicit: formulate a field theory on the same finite graph in the presence of a background unitary connection on the edges and a temporal gauge potential at each vertex. The construction is an exact finite-dimensional model. It is not, by itself, a derivation of a PSU law or a relativistic theory.

## 2. Graph, fibres, and connection data

Let \(G=\{0,\ldots,63\}\), with \(g\sim h\) iff \(h=g\oplus2^i\) for one \(i\in\{0,\ldots,5\}\). Every vertex has degree six.

Fix a fibre \(\mathbb C^r\). A field is
\[
\psi:G\times I\longrightarrow\mathbb C^r,
\]
where \(I\subseteq\mathbb R\) is a time interval. For every oriented edge choose
\[
U_{gh}(t)\in U(r),\qquad U_{hg}=U_{gh}^{\dagger}.
\]
At every vertex choose a temporal connection
\[
\mathcal A_g(t)^\dagger=-\mathcal A_g(t).
\]
Define
\[
D_t\psi_g=\dot\psi_g+\mathcal A_g\psi_g,
\qquad
(\Delta_U\psi)_g=6\psi_g-\sum_{h\sim g}U_{gh}\psi_h.
\]
The associated directed-edge energy is
\[
E_U(\psi)=\sum_{g\in G}\sum_{h\sim g}
\|\psi_g-U_{gh}\psi_h\|^2.
\]
The sum is over both orientations of each undirected edge.

With the standard Hermitian inner product,
\[
\boxed{E_U(\psi)=2\sum_{g\in G}\langle\psi_g,(\Delta_U\psi)_g\rangle.}
\]
In particular, \(\Delta_U\) is self-adjoint and positive semidefinite. This identity follows by expanding each directed-edge square, using \(U_{hg}=U_{gh}^\dagger\), and collecting the two orientations.

## 3. Local gauge transformations

Let \(G_g(t)\in U(r)\) be an arbitrary time-dependent gauge transformation at each vertex. Set
\[
\psi'_g=G_g\psi_g,
\]
\[
U'_{gh}=G_gU_{gh}G_h^{-1},
\qquad
\mathcal A'_g=G_g\mathcal A_gG_g^{-1}-\dot G_gG_g^{-1}.
\]
Then
\[
D'_t\psi'_g=G_gD_t\psi_g,
\qquad
(\Delta_{U'}\psi')_g=G_g(\Delta_U\psi)_g,
\]
and
\[
\|\psi'_g-U'_{gh}\psi'_h\|
=\|\psi_g-U_{gh}\psi_h\|.
\]
Thus the temporal kinetic density and the spatial edge energy are gauge invariant. These are exact algebraic identities; they do not depend on a continuum approximation.

For a potential \(V:\mathbb C^r\to\mathbb R\), assume \(V(Gz)=V(z)\) for every \(G\in U(r)\). Then \(\sum_gV(\psi_g)\) is also gauge invariant.

## 4. Gauge-invariant action and Euler–Lagrange equation

For constants \(\mu>0\), \(\kappa\geq0\), define
\[
S[\psi;U,\mathcal A]=
\int_I\left[
\frac{\mu}{2}\sum_g\|D_t\psi_g\|^2
-\frac{\kappa}{2}E_U(\psi)
-\sum_gV(\psi_g)
\right]dt.
\]
The links \(U\) and temporal potentials \(\mathcal A\) are background fields in this statement; they are not varied. Assume variations of \(\psi\) have compact support in the interior of \(I\).

Using \(E_U(\psi)=2\langle\psi,\Delta_U\psi\rangle\), integration by parts with the anti-Hermitian temporal connection gives the field equation
\[
\boxed{
\mu D_t^2\psi_g+2\kappa(\Delta_U\psi)_g+
\nabla_{\mathbb R}V(\psi_g)=0,
}
\]
where \(\mathbb C^r\) is regarded as a real vector space for the gradient and \(D_t^2=D_t\circ D_t\). The equation is gauge covariant provided the gradient of \(V\) is equivariant, which follows from the assumed \(U(r)\)-invariance of \(V\).

The factor \(2\kappa\) is fixed by the doubled directed-edge convention. It must not be dropped by silently switching to an undirected-edge sum.

**Special case:** for \(r=1\), \(U_{gh}=1\), \(\mathcal A_g=0\), and \(V=0\), the equation reduces to
\[
\mu\ddot\psi+2\kappa L\psi=0.
\]
For a real scalar field this is the graph-wave equation associated with the T144 Dirichlet form, with the normalization inherited from T144.

## 5. Relation to plaquette holonomy and Anti-Twin data

For an oriented coordinate square \(f=(g_0,g_1,g_2,g_3,g_0)\), define
\[
H_f=U_{g_0g_1}U_{g_1g_2}U_{g_2g_3}U_{g_3g_0}.
\]
Under a local gauge transformation,
\[
H'_f=G_{g_0}H_fG_{g_0}^{-1}.
\]
Consequently its conjugacy class and conjugacy-invariant functions (for example the trace in a fixed representation) are gauge invariant.

This is the precise interface with a plaquette-curvature audit such as T148: the same link variables and orientation convention must be used before comparing \(H_f\) or its class angles. T148's archived SO(3)/SU(2) matrices are numerical input data, not automatically the \(U(r)\) variables of this general theorem. A representation choice and a verified identification of the archived links are required.

Likewise, an Anti-Twin map \(p(g)=g\oplus7\) or the complement map \(c(g)=g\oplus63\) acts on the graph as a vertex permutation, but equivariance of a connection requires the additional edge condition
\[
U_{p(g),p(h)}=K_gU_{gh}K_h^{-1}
\]
for specified fibre maps \(K_g\). The vertex involution alone does not imply this condition. The two involutions \(p\) and \(c\) are distinct and must not be interchanged.

## 6. Six-state Vesica reduction: exact compression, not an invariant dynamics

Let \(S=(3,5,9,4,2,14)\), and let \(P:\mathbb C^{6r}\to\mathbb C^{64r}\) extend a six-site field by zero outside \(S\). The compressed covariant Laplacian is
\[
\Delta_{U,S}=P^\dagger\Delta_UP.
\]
Its diagonal blocks are \(6I_r\); its off-diagonal block in position \((j,k)\) is \(-U_{S_jS_k}\) if \(S_j\sim S_k\), and zero otherwise. T145 establishes that the only induced edges in this ordered support are \(3\sim2\) and \(5\sim4\). Thus the compressed operator has exactly those two off-diagonal link blocks, while all six diagonal degree blocks remain \(6I_r\).

This compression is an exact operator identity. It does **not** show that the six-site subspace is invariant under the full 64-site dynamics: in general, \(\Delta_U P\neq P\Delta_{U,S}\), because edges from \(S\) to its complement couple the support to the other 58 vertices. A closed six-state dynamics requires an additional invariant-subspace condition, a justified elimination of the complement, or a separately specified effective theory.

## 7. What is proved and what remains open

- **PROVED (finite-dimensional algebra):** positivity and the identity \(E_U=2\langle\psi,\Delta_U\psi\rangle\).
- **PROVED (gauge covariance):** transformation laws for \(D_t\), \(\Delta_U\), and plaquette holonomy; invariance of the action for a gauge-invariant potential.
- **PROVED (variational statement):** the Euler–Lagrange equation for fixed background \(U,\mathcal A\), with the stated directed-edge normalization.
- **EXACT_COMBINATORIAL (support compression):** the six-site compression has off-diagonal links only on the two T145 support edges; the degree-six diagonal is retained.
- **OPEN:** deriving the connection from Vesica/PSU geometry; proving Anti-Twin equivariance for a specified fibre action; identifying the archived T148 matrices with this model; making \(U\) and \(\mathcal A\) dynamical; deriving conservation laws for a fully coupled gauge-field action; proving a six-state invariant reduction; establishing a continuum or relativistic limit; and obtaining testable physical predictions.

## 8. Next mathematically meaningful checkpoints

1. Specify the fibre representation for the archived SO(3) or SU(2) links and verify the orientation/gauge conventions against the original data.
2. Test the Anti-Twin edge-equivariance equation separately for \(p(g)=g\oplus7\) and \(c(g)=g\oplus63\).
3. Determine whether the six-site support is reducing for the chosen covariant operator. If not, quantify the off-support coupling rather than calling the compression a closed dynamics.
4. Only after these checks, consider varying the connection and adding a gauge-field action; then derive the associated discrete Noether identities.
5. Treat any continuum limit as a separate theorem with an explicit scaling, interpolation, and convergence statement.

## 9. Reproducibility

The statements in this document are finite-dimensional algebra and calculus. They can be checked directly from the definitions; no numerical fitting, external archive, Lean formalization, or physical assumption is needed for the theorem as stated. This document does not claim that a test run or external-data audit has been performed.


## 10. Archived-link equivariance checkpoint

A reproducible archive-level audit compares the two distinct vertex involutions
\[
p(g)=g\oplus7,\qquad c(g)=g\oplus63
\]
on all 192 archived Q6 edge-link matrices. The first checkpoint fixes the fibre identification to \(K_g=I\) at every vertex and checks SO(3) equality, SU(2) direct equality, and SU(2) equality modulo the centre, correcting for reversal of the stored edge orientation.

**NUMERIC — original archived data, identity fibre maps.** The T148/T150 GitHub Actions run #12 completed successfully and published artifact \`T148-T150-original-q6-audits\` (artifact ID \`17677812183\`). The T150 report gives:

| Involution | SO(3) max Frobenius residual | SU(2) direct max Frobenius residual | SU(2) projective max residual |
|---|---:|---:|---:|
| \(p(g)=g\oplus7\) | 0 | 0 | 0 |
| \(c(g)=g\oplus63\) | 2.387820669823522 | 1.3623604186294438 | 1.3623604186294438 |

For \(p\), the comparison covers all 192 edges (96 mapped edges reverse the stored orientation); all three residuals are exactly zero in the archived floating-point arrays. Thus the archived links are equivariant under \(p\) with the identity fibre identification, in both SO(3) and SU(2).

For \(c\), all 192 mapped edges reverse the stored orientation, but the residuals are nonzero and far above the \(10^{-10}\) threshold. Hence the complement is **not** equivariant with the identity fibre identification, either in SO(3) or in SU(2), including modulo the SU(2) centre. This is a genuine distinction between the two vertex involutions for the archived connection data.

The companion T148 face report independently confirms 240 coordinate faces, 24 flat faces at tolerance \(10^{-10}\), and exact numerical equality of paired face holonomies under \(p\) (SO(3) and SU(2) matrix residuals both zero). Its SO(3)/SU(2) double-cover angle relation has maximum residual \(8.881784197001252\times10^{-16}\).

**Scope limitation.** This is a numerical audit of the tracked floating-point archive, not a symbolic proof for arbitrary exact-valued links. The identity-fibre failure for \(c\) does **not** rule out equivariance with a nontrivial vertex-dependent family \(K_g\); solving for such a family is a separate open problem. The result also does not identify a physical Anti-Twin law or derive the archived connection from Vesica/PSU geometry.

## 11. Nontrivial fibre maps for the complement: holonomy obstruction

The remaining question is whether the complement
\[
c(g)=g\oplus63
\]
can be made equivariant by a nontrivial family \(K_g\in SO(3)\) or \(K_g\in SU(2)\), rather than by the identity maps tested in Section 10. Write \(V=c^*U\) for the pulled-back connection:
\[
V_{gh}=U_{c(g),c(h)},
\]
with the stored edge orientation reversed by taking the inverse link when necessary. The desired equation is
\[
V_{gh}=K_gU_{gh}K_h^{-1}.
\]

For any based closed loop \(\gamma=(g_0,g_1,\ldots,g_m=g_0)\), this equation implies
\[
H_V(\gamma)=K_{g_0}H_U(\gamma)K_{g_0}^{-1}.
\]
Consequently,
\[
\operatorname{tr}H_V(\gamma)=\operatorname{tr}H_U(\gamma).
\]
For projective SU(2) equivalence, where the central sign is ignored, the necessary condition is equality of the absolute traces.

The Q6 graph has cycle rank \(192-64+1=129\). A spanning tree therefore gives 129 fundamental cycles. The new audit compares the original and complement-pulled-back holonomy traces on this basis, in SO(3), SU(2), and SU(2) modulo its centre. **One mismatching trace is a rigorous obstruction to every possible vertex-dependent family \(K_g\)** in the corresponding group: no nonlinear optimization over the 64 unknown fibre maps is needed. Passing all 129 trace tests is only a necessary checkpoint, not a proof of simultaneous conjugacy; a full positive result would still require constructing a common conjugating fibre action and checking every edge.

The audit uses the gauge-covariant loop product
\[
H_U(\gamma)=U_{g_0g_1}U_{g_1g_2}\cdots U_{g_{m-1}g_0},
\]
so the gauge factors telescope. This loop convention is stated separately from the face-report convention in T148.

**NUMERIC — original archived data, tolerance \(10^{-10}\).** The T148/T150 workflow run [#23](https://github.com/fabianleonaressi95/theorem/actions/runs/51372334946), with report artifact ID `17677913965` completed successfully and published the report \`T150_complement_gauge_obstruction.json\`. All 129 fundamental cycles were checked. The report found:

| Group / comparison | Maximum trace residual | Mismatching cycles |
|---|---:|---:|
| SO(3), direct trace | 3.507515114733733 | 112 / 129 |
| SU(2), direct trace | 1.8557517578067706 | 112 / 129 |
| SU(2), absolute trace (mod centre) | 1.7926214537406626 | 112 / 129 |

Already the first reported witness, the closed walk
\[
\gamma=(0,8,10,2,0),
\]
is decisive at the numerical tolerance:
\[
\operatorname{tr}H_U^{SO(3)}(\gamma)=1.498296865326294,
\qquad
\operatorname{tr}H_{c^*U}^{SO(3)}(\gamma)=1.7931379472049613,
\]
with residual \(0.2948410818786673\). In SU(2), the corresponding traces are \(1.5806001598526729\) and \(1.671268364807089\), with residual \(0.09066820495441608\). Their absolute values also differ, so passing to SU(2) modulo its centre does not remove the obstruction.

**Conclusion for the archived numerical connection:** there is no vertex-dependent family \(K_g\in SO(3)\) satisfying the complement-equivariance equation to tolerance \(10^{-10}\). There is likewise no such family in SU(2), even allowing the central sign. This is stronger than the identity-fibre failure in Section 10: it excludes every possible fibre gauge in the tested groups, by a gauge-invariant loop obstruction.

**Epistemic boundary:** the archive consists of floating-point matrices. The trace gaps are large compared with the stated tolerance, but this remains a NUMERIC obstruction for the archived data, not a symbolic theorem about an unknown exact reconstruction of those matrices. The 129-cycle trace test is a necessary-condition audit: a mismatch proves failure; matching all traces would not alone prove simultaneous gauge equivalence.
