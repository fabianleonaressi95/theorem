# GEOM-NARESSI-06Q — RP1–cylinder identification and the geometric Spin/Spin^c lift

**Parent:** PR #2028, GEOM-NARESSI-06.  
**Cross-references:** GEOM-NARESSI-06O/06P; GEOM-NARESSI-34 in PR #2030; PR #2013.

## 1. Purpose

06O supplies an explicit equivariant PL homeomorphism from the cut quadric torus cylinder to the punctured spectator-cube belt. GEOM-NARESSI-34 supplies the BB-31 compensator/Majorana reflection and the seam Spin lift over a projective director circle. This dossier identifies the two base-circle generators explicitly and carries both the Spin and Spin^c lifts across that identification.

This is a synthesis of already constructed objects, not a claim that the microscopic BBGN Hamiltonian generates the connection.

## 2. The base-circle map

Write the cube-belt cylinder as
\[
A_B=\partial[0,1]^2\times[0,1]_{x_3}.
\]
Let \(p:\mathbb R/4\mathbb Z\to\partial[0,1]^2\) be the perimeter PL map
\[
p(q)=
\begin{cases}
(q,0),&0\le q\le1,\\
(1,q-1),&1\le q\le2,\\
(3-q,1),&2\le q\le3,\\
(0,4-q),&3\le q\le4.
\end{cases}
\]
It satisfies \(p(-q)=\operatorname{swap}(p(q))\), where \(\operatorname{swap}(x_1,x_2)=(x_2,x_1)\).

The 06O cylinder map is
\[
F:A_Q=[0,1]_s\times S^1_t\longrightarrow A_B,
\qquad F(s,t)=(p(4t),s).
\]
Its core circle is \(s=1/2\). The projective director circle of GEOM-NARESSI-34 is \(\mathbb{RP}^1=\mathbb R/\mathbb Z\), with oriented lift
\[
u(r)=(\cos\pi r,\sin\pi r,0),\qquad u(r+1)=-u(r).
\]
The explicit identification of the two loop generators is therefore
\[
\boxed{\Psi(r)=F(1/2,r)=(p(4r),1/2).}
\]
It is a homeomorphism \(\mathbb{RP}^1\to\{1/2\}\times\partial[0,1]^2\), and the reflection \(r\mapsto-r\) corresponds exactly to the cube-belt involution \((x_1,x_2,x_3)\mapsto(x_2,x_1,x_3)\). Thus the cylinder-core generator and the BB-31 projective-baseline generator are now the same base loop under an explicit map, not merely two abstract copies of \(S^1\).

## 3. Fibre reflection and seam transition

Use the GEOM-NARESSI-34 adapted orthonormal frame
\[
\mathcal F(r)=(c_+(r),c_-(r),n),
\]
where \(c_\pm=(c_1\pm c_2)/\sqrt2\), \(c_1=(u,0)\), \(c_2=(0,-Mu)\), and \(n=(e_3,0)\). Its seam transition is
\[
D_{\rm seam}=\operatorname{diag}(-1,-1,+1).
\]
The geometric reflection on this three-frame is
\[
D_{\rm refl}=\operatorname{diag}(+1,-1,-1).
\]
They commute. The fibre isometry \(\Phi(c_+,c_-,n)=(\gamma_3,\gamma_4,\gamma_5)\) identifies this reflection with the vector action induced by
\[
X_M=i\gamma_4\gamma_5=-\sigma_x
\]
in the PR #2013 logical basis. The seam Spin lift is \(g=\gamma_3\gamma_4\), restricting to
\[
U=iZ_M=\operatorname{diag}(-i,i),\qquad U^2=-I.
\]
The reflection Spin lift is \(x=\gamma_4\gamma_5\); its phase-adjusted logical involution is \(X_M\), with \(X_M^2=I\). Hence
\[
X_MUX_M^{-1}=U^{-1}.
\]
This is the strict Spin representation of the infinite-dihedral symmetry.

## 4. Spin^c phase is retained, not erased

If both lifts are changed to the order-two Spin^c representatives
\[
\widehat g=[g,i],\qquad \widehat x=[x,i],
\]
then the seam logical matrix becomes
\[
V=iU=-Z_M=\operatorname{diag}(1,-1),\qquad V^2=I.
\]
The exact linear relation is no longer the strict dihedral relation:
\[
\boxed{X_MVX_M^{-1}=-V=zV^{-1},\qquad z=-I.}
\]
Here \(z=[-1,1]=[1,-1]\) is the central Spin^c element acting as \(-I\) on spinors and trivially under the Spin^c determinant character. The projective action forgets \(z\), but the linear spinorial action does not.

The base-circle identification \(\Psi\) and the fibre reflection from GEOM-NARESSI-34 therefore carry both structures:
- Spin: strict \(D_\infty\), with order-four seam lift \(U\);
- Spin^c: central extension \(\widetilde D_\infty^{\,c}\), with order-two seam lift \(V\) and central phase \(z\).

This reconciles 06N/06P with GEOM-NARESSI-34. The Spin and Spin^c lifts are different linear representations of the same projective base symmetry.

## 5. Exactness boundary

- **PROVED / EXACT_CERTIFICATE:** \(\Psi\) is the explicit identification of the cylinder core with the BB-31 projective director circle; its reflection agrees with the cube-belt swap; the seam and reflection matrices commute; the Spin and Spin^c logical relations follow by exact matrix multiplication.
- **CONDITIONAL:** interpreting the resulting abstract local system as the physical Q6/Majorana fibre requires the physical bundle and its connection to be the one identified by the GEOM-NARESSI-34 isometry.
- **OPEN:** derive this connection from a microscopic BBGN/Q6 Hamiltonian or device dynamics; prove a spectral gap, parity protection, or physical braid. No such claim follows from the base-space homeomorphism alone.

## 6. Reproducibility

Run:
- `python scripts/audit_geom_naressi_06q_projective_cylinder_spin_bridge.py`
- `python -m unittest tests.test_geom_naressi_06q_projective_cylinder_spin_bridge -v`

The audit checks the perimeter reflection identity on an exact rational mesh and the Spin/Spin^c relations over Gaussian integers. The piecewise-linear formula above proves the continuous base map; the finite mesh is a regression certificate, not a substitute for that proof.
