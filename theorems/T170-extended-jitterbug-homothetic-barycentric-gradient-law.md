# T170 — Homothetic octahedral support and gradient–barycentre response

**Status:** exact Euclidean geometry and exact finite-dimensional moment identities are proved below. The Kiper edge-symmetry condition is verified for the regular-octahedral support. The finite mobility and global homothetic continuation of the 50-body/72-revolute-joint assembly remain OPEN until the complete branch is continued and audited with normalized constraints and solid-collision checks.

**Dependencies:** Kiper–Söylemez (2012), Kiper (2011, §§6.2 and 7.2), T068, [T070 — Dirichlet barycentric phase moments](T070-dirichlet-barycentric-phase-moments.md), T097, T098, T130; repository audit research/JITTERBUG_OCTAHDRON_FACE_MIDPOINT_KINEMATICS_2026-12-06.md.

## 1. Reference octahedron and face centres

Let the regular octahedron have edge length \(a>0\), \(r=a/\sqrt2\), vertices
\[
V=\{(\pm r,0,0),(0,\pm r,0),(0,0,\pm r)\},
\]
and faces indexed by \(s=(s_x,s_y,s_z)\in\{\pm1\}^3\):
\[
F_s=\{x:s_xx_1+s_yx_2+s_zx_3=r\}.
\]
The outward unit normal and face centroid are
\[
n_s=\frac{s}{\sqrt3},\qquad O_s=\frac r3s.
\]
Every face is an equilateral triangle of side \(a\). Its inradius is
\[
\rho_{\rm in}=\frac{a\sqrt3}{6}=\frac r{\sqrt6}.
\]
The perpendicular foot from \(O_s\) to each side is the corresponding edge midpoint \(M_e\). Thus the medial triangle of the face is the triangle with vertices at its three edge midpoints.

## 2. Kiper edge-symmetry condition: exact verification

Kiper's Theorem 2 for homothetic Jitterbug-like linkages requires the homothety centres of two adjacent support faces to be symmetrically placed with respect to their common edge. For the regular octahedron, adjacent faces differ in exactly one sign. If, for example, \(s'=(s_x,s_y,-s_z)\), their common edge lies in \(x_3=0\). Reflection
\[
R_z=\operatorname{diag}(1,1,-1)
\]
fixes every point of that edge and satisfies
\[
R_zO_s=O_{s'}.
\]
The same argument applies cyclically to \(x_1=0\) and \(x_2=0\). Hence all 12 shared edges satisfy the mirror-symmetry condition exactly.

For every adjacent pair and its shared-edge midpoint \(M_e\),
\[
|O_s-M_e|=|O_{s'}-M_e|=\frac r{\sqrt6}=\rho_{\rm in}.
\]
The octahedron is tangential: the sphere centred at the origin with radius \(r/\sqrt3\) is tangent to all eight face planes at the points \(O_s\). These facts verify the relevant support-geometry hypotheses; they do not by themselves prove that a particular 50-body/72-hinge assembly realizes the complete finite motion.

Kiper's Theorem 4 also gives a broader result for homohedral support polyhedra. In the present construction, choosing the face incenter is a distinguished choice among the possible face homothety centres because its perpendicular feet are exactly the three edge midpoints.

## 3. Cardan points and the face hexagram

For a face \(F_s\) and one of its support vertices \(V_x=(s_xr,0,0)\), let \(A=M_{xy}\) and \(B=M_{xz}\) be the midpoints of the two incident face edges. The triangle \(V_xAB\) is equilateral with side \(a/2\). Its circumcentre (equal to its centroid in this special case) is
\[
C_x=\frac{V_x+A+B}{3}
=\left(\frac{2s_xr}{3},\frac{s_yr}{6},\frac{s_zr}{6}\right).
\]
Cyclic permutations define \(C_y,C_z\). Directly,
\[
|C_x-A|=|C_x-B|=|C_x-V_x|
=\frac{a}{2\sqrt3}=\frac r{\sqrt6}.
\]
The six points consisting of the three edge midpoints and three Cardan points form a regular hexagon in the face plane, with side \(r/\sqrt6\). The face centroid \(O_s\), the Cardan circumcentres \(C_x,C_y,C_z\), and the edge midpoints \(M_e\) are different landmark classes and must not be interchanged. In particular, \(O_s\) is the face homothety centre; \(C_x\) is a Cardan construction point.

## 4. Facewise T098 gradient–barycentre law

Choose an oriented edge \(C_1C_2\) of a face, with \(|C_2-C_1|=a\), midpoint \(M\), unit direction \(u\), and in-plane unit normal \(u^\perp\) chosen so that the third face vertex is
\[
P_+=M+\frac{\sqrt3a}{2}u^\perp.
\]
The reflected point
\[
P_-=M-\frac{\sqrt3a}{2}u^\perp
\]
completes the opposite equilateral triangle. Its paired centroids are
\[
B_\pm=M\pm\frac{a}{2\sqrt3}u^\perp,\qquad
B_+-B_-=\frac a{\sqrt3}u^\perp.
\]
For \(f\in C^1\) on the positive triangle,
\[
\boxed{\mathcal G_+[f]
=\frac1{|\Delta_+|}\int_{\Delta_+}\nabla_F f\,dA
=\frac1{|\Delta_+|}\int_{\partial\Delta_+}f\,n_+\,ds.}
\]
Here \(\nabla_F\) is the tangential gradient in the face plane. For affine \(f\), this is exactly its constant tangential gradient. Under the edge reflection \(Q=2uu^T-I_F\), the reflected field \(f_-=f\circ\mathcal R^{-1}\) satisfies \(\mathcal G_-[f_-]=Q\mathcal G_+[f]\).

This is T098 applied separately to each of the 24 oriented face-edge pairs (8 faces × 3 edges). The negative triangle is a dual sampling domain, not an additional physical face of the octahedron. The face centroid \(O_s\) is \(B_+\) for every edge choice on that face; the negative centroid \(B_-\) depends on the selected edge.

For a smooth scalar density \(q\) on a face, T068 supplies the controlled barycentric expansion
\[
\frac1{|\Delta|}\int_\Delta q\,dA
=q(c_\Delta)+\frac12D_F^2q(c_\Delta):\Sigma_\Delta+R_\Delta,
\qquad
|R_\Delta|\le\frac{h_\Delta^3}{6}\sup_\Delta\|D_F^3q\|_{\rm op}.
\]
For the uniform triangle,
\[
\Sigma_\Delta=\frac1{12}\sum_{i=0}^2(v_i-c_\Delta)(v_i-c_\Delta)^T.
\]
The Hessian/covariance correction is exact for quadratic \(q\). It is not a constitutive law and does not imply a continuum convergence result.

## 5. Exponential gradient tilt and barycentre response

Let \(v_i\in\mathbb R^3\) be a finite set of landmarks and \(a_i>0\) baseline weights. For a scalar potential \(\phi_i\), define
\[
p_i(\tau)=\frac{a_i e^{\tau\phi_i}}{\sum_j a_j e^{\tau\phi_j}},
\qquad
c(\tau)=\sum_i p_i(\tau)v_i.
\]
Differentiating the normalized weights gives
\[
p_i'(\tau)=p_i(\tau)\left(\phi_i-\sum_jp_j(\tau)\phi_j\right),
\]
and therefore the exact barycentric response identity
\[
\boxed{\frac{dc}{d\tau}
=\sum_i p_i(v_i-c)\phi_i
=\operatorname{Cov}_{p(\tau)}(v,\phi).}
\]
If the potential is the restriction of an affine field with gradient \(g\), so that \(\phi_i=g\cdot v_i\), then
\[
\boxed{\frac{dc}{d\tau}=\Sigma_{p(\tau)}g,\qquad
\Sigma_p=\sum_i p_i(v_i-c)(v_i-c)^T.}
\]
Thus the gradient does not translate the barycentre directly: the covariance tensor of the current landmark distribution filters the gradient. This is the finite exponential-family identity underlying the gradient–barycentre response. For non-affine \(\phi\), the covariance formula remains valid, but the reduction to \(\Sigma g\) does not.

### 5.1 Closed form for the eight octahedral face centres

Take the eight face centres \(O_s=(r/3)s\) with equal baseline weights \(a_s=1\), and potential \(\phi_s=g\cdot O_s\). The partition function factorizes:
\[
Z(\tau)=\sum_{s\in\{\pm1\}^3}e^{\tau g\cdot O_s}
=8\prod_{k=1}^3\cosh\!\left(\frac{\tau r g_k}{3}\right).
\]
Consequently,
\[
\boxed{c_k(\tau)=\frac r3
\tanh\!\left(\frac{\tau r g_k}{3}\right),}
\]
\[
\boxed{\Sigma(\tau)=\frac{r^2}{9}
\operatorname{diag}\!\left(
\operatorname{sech}^2\!\frac{\tau rg_1}{3},
\operatorname{sech}^2\!\frac{\tau rg_2}{3},
\operatorname{sech}^2\!\frac{\tau rg_3}{3}
\right),}
\]
and \(c'(\tau)=\Sigma(\tau)g\). At zero tilt,
\[
c(0)=0,\qquad \Sigma(0)=\frac{r^2}{9}I_3,\qquad
c'(0)=\frac{r^2}{9}g.
\]
For \(a=100\) mm, \(r^2/9=10000/18\ {\rm mm}^2\). This is an exact weighted barycentre of the eight face centres, not the centre of mass of a physical assembly and not a measured displacement of the moving mechanism.

## 6. Covariance under homothetic deployment

For a strict homothety about \(O\),
\[
x_i(\lambda)=O+\lambda(x_i(1)-O),\qquad \lambda>0,
\]
all pairwise landmark distances scale by \(\lambda\). For a similarity that also permits a rigid rotation,
\[
x_i(\lambda)=b+\lambda R x_i(1),\qquad R\in SO(3),
\]
the same distance criterion holds. Conversely, for a labelled landmark set affinely spanning R^3, equality of all pairwise distances up to one positive factor implies congruence after scaling (up to a rigid motion); it does not identify a fixed homothety centre or exclude a reflection unless orientation is checked separately.

Under \(x\mapsto b+\lambda Rx\),
\[
c\mapsto b+\lambda Rc,\qquad
\Sigma\mapsto\lambda^2R\Sigma R^T.
\]
For a transported scalar field \(\widetilde f(x')=f(R^T(x'-b)/\lambda)\), the gradient transforms as
\[
\nabla_{x'}\widetilde f=\lambda^{-1}R\nabla_xf.
\]
The T098 mean-gradient and barycentre constructions therefore transform covariantly under similarities, while the covariance response scales quadratically. This supplies the correct bridge between the support-scale parameter and the gradient–barycentre law.

A branch audit must use support landmarks only (for example, the six axial vertices, eight face centres, twelve edge midpoints, or a declared union). It must not include multiple copies of a point attached to distinct rigid bodies as though they were independent support vertices. Distances internal to a rigid link remain fixed and cannot all scale nontrivially; therefore the full 50-body landmark cloud is not an appropriate homothety test.

## 7. What is proved and what remains open

**PROVED (analytic):**
1. The regular-octahedral face centres satisfy Kiper's adjacent-face mirror-symmetry condition on all 12 edges.
2. The inradius, face-centre-to-edge-midpoint distance, Cardan radius and regular-hexagon side are all \(r/\sqrt6=a/(2\sqrt3)\).
3. The facewise T098 paired-centroid and mean-gradient identities hold for each oriented face-edge pair.
4. The exponential tilt derivative is \(\mathrm dc/\mathrm d\tau=\operatorname{Cov}_p(v,\phi)\); for affine potential it is \(\Sigma_p g\).
5. The eight-face-centre ensemble has the stated closed-form hyperbolic-tangent barycentre and covariance.
6. Barycentres, covariance tensors and gradients have the stated similarity covariance.

**NUMERICALLY VERIFIED by the companion audit:** all 8 face-centre formulae, 12 edge-reflection tests, 24 T098 face-edge pairs, 24 Cardan points, 8 regular face hexagons, and affine mean-gradient boundary-flux identities.

**OPEN:**
1. finite continuation of the 50-body/72-hinge mechanism over a nontrivial interval;
2. normalized Jacobian rank and independent finite-difference Jacobian cross-check along the branch;
3. all-pair support-landmark scale residuals \((E_{\rm RMS},E_{\max})\) along the complete branch;
4. strict fixed-centre homothety versus similarity with a moving rigid frame;
5. segment/solid collision clearance for the HEX, DAP and VC bodies;
6. physical identification of the exponential tilt \(g\) and \(\tau\) with measured loads, material gradients or actuator controls.

The reference-configuration geometry is not evidence that the whole moving branch is homothetic. No global finite-motion theorem is claimed here.

## 8. Reproducibility

Run:
\`\`\`bash
python scripts/audit_t170_extended_jitterbug_barycentric_gradient.py
python -m unittest tests.test_t170_extended_jitterbug_barycentric_gradient -v
\`\`\`

The audit reports analytic-geometry residuals, the Kiper edge-reflection checks, T098 facewise gradient/barycentre residuals, the eight-centre covariance response, and synthetic positive/negative controls for the landmark similarity test.

## References

1. G. Kiper, *Design Methods for Planar and Spatial Deployable Structures*, PhD thesis, Middle East Technical University, 2011, especially §§6.2 and 7.2. Institutional PDF: https://open.metu.edu.tr/bitstream/handle/11511/21175/index.pdf.
2. G. Kiper and E. Söylemez, “Homothetic Jitterbug-like linkages,” *Mechanism and Machine Theory* 51 (2012), 145–158. DOI: https://doi.org/10.1016/j.mechmachtheory.2011.11.014.
3. G. Kiper and E. Söylemez, “Polyhedral linkages obtained as assemblies of planar link groups,” *Frontiers of Mechanical Engineering* 8(1) (2013), 3–9. DOI: https://doi.org/10.1007/s11465-013-0363-6.
4. Existing repository laws: T068 (triangle covariance quadrature), T070 (Dirichlet barycentres), T097 (Frank–Burgers reconstruction), T098 (two-circle positive-gradient/negative-barycentre duality), and T130 (Q6 discrete gradients and barycentres).
