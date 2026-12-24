# T386.1 — Heptagonal bipyramid as the BGTD calibration surface

**Purpose.** Determine whether the heptagonal bipyramid \(B_7\) is a useful exact calibration case for the Braune–Gillespie–Tong–Desbrun (BGTD) discrete-torsion construction before transferring it to Q6.

## 1. Why this is the right first test

Let \(B_7\) be the suspension of a 7-cycle: two apices \(p_+,p_-\), a ring \(r_0,\ldots,r_6\), ring edges \(r_ir_{i+1}\), and spokes \(p_\pm r_i\), with indices modulo 7. Its 14 triangular faces are
\[
[p_+,r_i,r_{i+1}],\qquad [p_-,r_{i+1},r_i].
\]
It is a closed triangulated 2-sphere:
\[
(V,E,F)=(9,21,14),\qquad \chi=9-21+14=2.
\]
For its primal cochain complex,
\[
\operatorname{rank}d_0=8,\qquad
\operatorname{rank}d_1=13,\qquad
\dim H^0=1,\quad \dim H^1=0,\quad \dim H^2=1.
\]
The dual cellulation has \((V^*,E^*,F^*)=(14,21,9)\), and likewise
\[
\operatorname{rank}d_0^*=13,\qquad
\operatorname{rank}d_1^*=8,\qquad
\dim H^1(B_7^*)=21-13-8=0.
\]
Thus every closed dual 1-cochain has no harmonic component: with a fixed positive Hodge star it decomposes into exact and coexact parts. This makes \(B_7\) an unusually clean calibration surface for the BGTD torsion variable.

## 2. BGTD variables on this mesh

Choose an oriented orthonormal frame on each of the 14 primal triangles. A discrete metric connection is an angle on each oriented dual edge, equivalently a dual 1-cochain \(\alpha\in C^1(B_7^*;\mathbb R)\), with sign reversal under edge reversal. Let \(\eta\) be the hinge connection obtained by unfolding adjacent triangles.

For each primal vertex \(i\), let \(\Phi_i\) be its angle sum and \(K_i=2\pi-\Phi_i\) its angle defect. BGTD's reference connection \(\alpha^{LC}\) is obtained by distributing this curvature over dual edges according to the local dual-area weights, rather than concentrating all curvature at the vertex. In their notation, the closed formula is
\[
\alpha^{LC}_{ij}=\eta_{ij}+
\frac{1}{\diamond_{ij}}\left[
\frac{A^*_{ij}}{A_i}K_i-
\frac{A^*_{ji}}{A_j}K_j
-\varphi^*_{ij}\frac{K_i}{\Phi_i}
+\varphi^*_{ji}\frac{K_j}{\Phi_j}
\right],
\]
where \(\diamond_{ij}=A^*_{ij}+A^*_{ji}\), \(A_i\) is the dual-cell area at vertex \(i\), \(A^*_{ij}\) is the partial dual area in the edge diamond, and \(\varphi^*_{ij}\) is the corresponding corner angle. Check the paper's orientation convention when implementing this expression.

The BGTD torsion datum of a connection \(\alpha\) is
\[
\tau_{BGTD}=\alpha-\alpha^{LC}\in C^1(B_7^*;\mathbb R).
\]
Its discrete Hodge decomposition is
\[
\tau_{BGTD}=d_0^*u+\delta_2^*v+h,
\qquad h=0,
\]
because \(H^1(B_7^*)=0\). The exact and coexact summands have dimensions 13 and 8, respectively. The discrete connection curvature is the dual-loop sum around each primal vertex; its total obeys the Gauss–Bonnet constraint
\[
\sum_{i\in V} K_i=2\pi\chi(B_7)=4\pi.
\]
The torsion datum and curvature must be computed independently: changing \(\tau_{BGTD}\) need not change curvature if the change lies in the kernel of the dual curl.

## 3. Symmetry reduction

The regular heptagonal bipyramid has cyclic rotational symmetry \(C_7\) and full dihedral symmetry \(D_7\). Under \(C_7\), vertices split into three orbits (two apices separately and the 7-ring), edges into three orbits (ring edges, upper spokes, lower spokes), and faces into two orbits (upper and lower triangles). A \(C_7\)-equivariant connection therefore reduces the 21 edge variables to at most three orbit variables, subject to orientation and gauge conventions. This is a powerful exact debugging reduction.

Do not impose reflection symmetry blindly: a reflection reverses the orientation of the surface and changes the sign conventions for angle-valued connection data. Start with \(C_7\); add the full \(D_7\) action only after specifying its induced action on oriented dual edges and frames.

## 4. What the bipyramid can and cannot establish

**It can establish:**
1. the BGTD hinge and distributed-curvature reference connections can be assembled consistently on a closed triangulated surface;
2. the discrete torsion 1-cochain and its Hodge decomposition are gauge-consistent;
3. the \(C_7\)-symmetric reduction agrees with the full 21-edge calculation;
4. Gauss–Bonnet and the discrete curvature/torsion control identities hold;
5. the result can be compared with the intrinsic Cartan structure equation on a surface.

**It cannot by itself establish:**
- the six-dimensional Cartan torsion of Q6;
- a canonical \(SO(2,n)\)-Cartan geometry on the bipyramid;
- Tanaka–Webster torsion on the Shilov boundary;
- a physical Jessen–Jitterbug derivation.

The key dimensional distinction remains:
\[
\tau_{BGTD}\in C^1(B_7^*;\mathbb R),\qquad
T_h=D^{\omega_h}e_h\in C^2(B_7;E).
\]
A Hodge/metric identification is available in the smooth oriented surface setting; for Q6, the analogous bundle-valued comparison map must be separately defined.

## 5. Concrete certification sequence

1. Build the oriented incidence matrices \(d_0\in\mathbb Z^{21\times9}\), \(d_1\in\mathbb Z^{14\times21}\) and verify \(d_1d_0=0\), ranks \(8,13\), and Betti numbers \((1,0,1)\).
2. Fix an explicit symmetric embedding, e.g.
   \[
   r_k=(\cos(2\pi k/7),\sin(2\pi k/7),0),\quad
   p_\pm=(0,0,\pm h),\quad h>0,
   \]
   and a consistent orientation and face frames.
3. Compute all hinge angles, triangle areas, dual areas, corner angles, \(\Phi_i,K_i\), and then \(\alpha^{LC}\) using the BGTD formula.
4. Verify antisymmetry on reversed dual edges, \(C_7\)-equivariance, and the total curvature \(4\pi\).
5. Choose test potentials \(u\) and coexact potentials \(v\); construct \(\tau=d_0^*u+\delta_2^*v\), set \(\alpha=\alpha^{LC}+\tau\), and verify the predicted changes in torsion and curvature.
6. Only after these pass, formulate a comparison with the user's Example 5.3 sheaf/Bochner–Weitzenböck construction. The sheaf Laplacian and the BGTD connection Laplacian are different operators until an explicit coefficient bundle and differential are specified.

## 6. Literature anchor

Braune, T., Gillespie, M., Tong, Y., Desbrun, M. (2025), *Discrete Torsion of Connection Forms on Simplicial Meshes*, ACM Transactions on Graphics 44(4), Article 67, DOI: 10.1145/3731197. The paper explicitly introduces the dual 1-form deviation from a discrete Levi-Civita reference and a new reference connection that distributes vertex curvature over dual faces. See Sections 2.3, 3.1–3.2 and Equation (10).

**Status:** the topology and cochain ranks above are exact combinatorics; the BGTD construction on this particular \(B_7\) embedding is a specified computation, not yet claimed as executed or certified.
