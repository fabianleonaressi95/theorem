# Case-3 panel lift as a phase-cycle closure problem

**Target:** Issue #768  
**Implementation:** phase-cycle reduction script and tests  
**Epistemic status:** the formulation is exactly equivalent to the fixed-normal equilateral-panel gluing problem. The rank screens below are numerical samples, not a proof of off-diagonal nonexistence.

## 1. Replace metric equations by rigid local triangles

For each panel \(p\), let \(n_p\) be its prescribed unit normal. Choose an orthonormal tangent frame
\[
u_p\cdot n_p=v_p\cdot n_p=0,\quad
|u_p|=|v_p|=1,\quad u_p\cdot v_p=0,\quad
u_p\times v_p=n_p.
\]
The implementation obtains this frame rationally over the normal field:
\[
u_p=\frac{r_p-(r_p\cdot n_p)n_p}{2\sqrt2/3},
\qquad v_p=n_p\times u_p,
\]
where \(r_p\) is a reference normal with \(r_p\cdot n_p=1/3\). The reference is selected from the fixed \(A\) or \(B\) normal, so the denominator is constant.

An equilateral triangle of side one in panel \(p\) is determined by one phase
\(\phi_p\) and one chirality \(\sigma_p\in\{-1,+1\}\). Define
\[
u_p(\phi_p)=\cos\phi_p\,u_p+\sin\phi_p\,v_p,\qquad
v_p(\phi_p)=n_p\times u_p(\phi_p).
\]
In the fixed local edge order \(k=0,1,2\), its centred vertices are
\[
r_{p,0}=\frac{u_p(\phi_p)}{\sqrt3},
\]
\[
r_{p,1}=-\frac{u_p(\phi_p)}{2\sqrt3}
          +\frac{\sigma_p}{2}v_p(\phi_p),\qquad
r_{p,2}=-\frac{u_p(\phi_p)}{2\sqrt3}
          -\frac{\sigma_p}{2}v_p(\phi_p).
\]
They sum to zero, lie in \(n_p^\perp\), and their three pairwise distances are exactly one. Thus the panel metric constraints are built into the local coordinates.

## 2. Gluing becomes five cycle equations

The panel adjacency graph is the cube: 8 panel vertices, 12 physical joints, and cycle rank
\[
12-8+1=5.
\]
For a physical edge \(e=(p,q)\), shared by panels \(p,q\), gluing requires
\[
c_p+r_{p,e}=c_q+r_{q,e},
\]
where \(c_p,c_q\) are the panel centroids. Equivalently,
\[
c_q-c_p=r_{p,e}-r_{q,e}.
\]
The right-hand side is an edge 1-cochain on the cube graph. It is the coboundary of panel centroids if and only if its sums around the five independent graph cycles vanish. This removes all eight centroid vectors (up to global translation).

Now put \(a_p=\cos\phi_p\), \(b_p=\sin\phi_p\). Each local vertex offset is linear in \((a_p,b_p)\). Therefore the five vector cycle equations form one linear system
\[
M(s_C,s_D,\sigma)\,x=0,\qquad
x=(a_1,b_1,\ldots,a_8,b_8)^T,
\]
with \(M\in\mathbb R^{15\times16}\). The remaining phase constraints are only
\[
a_p^2+b_p^2=1,\qquad p=1,\ldots,8.
\]
This is an exact reformulation: a solution of these cycle and unit-circle equations reconstructs the centroids by integration on a spanning tree; the five cycle conditions make the reconstruction path-independent. The joint centres and panel offsets then follow.

## 3. Numerical rank screen

The script screens all \(2^8=256\) chirality assignments. At two generic parameter pairs,
\[
(s_C,s_D)=\left(\tan(0.7/2),\tan(1.3/2)\right),\quad
\left(\tan(1.0/2),\tan(1.5/2)\right),
\]
all 256 sampled matrices have rank 15. Their phase kernel is therefore one-dimensional; unit-circle compatibility requires the eight two-component blocks of a kernel vector to have equal nonzero norm.

At the diagonal sample \(\theta_C=\theta_D=1.2446686345\), the rank distribution is 240 matrices of rank 15 and 16 of rank 14. Those 16 rank-14 chirality patterns have opposite signs within each duplicate-normal panel pair:
\[
(K123,K145),\ (K236,K456),\ (K124,K135),\ (K246,K356).
\]
At the second diagonal sample \(\theta_C=\theta_D=2\pi/3\), the observed distribution is 160 of rank 15, 92 of rank 14, 2 of rank 13, and 2 of rank 12. This more singular rank pattern is retained explicitly rather than forced into the first sample's classification.

These rank counts are floating-point screens at named parameter samples. They do not prove that the matrix has rank 15 for every off-diagonal pair, nor do they check the unit-circle constraints for every kernel. They are a guide to the next exact elimination.

## 4. Next algebraic step

For rank 15, the kernel of \(M\) is a line. Its eight block norms must all agree so that one common rescaling makes every \((a_p,b_p)\) unit. This yields seven scalar compatibility equations in only \(s_C,s_D\) for each chirality pattern. At rank 14 or lower, the higher-dimensional kernel must be intersected with the eight unit circles.

The next task is to derive exact minors/kernel coordinates for \(M\), clear denominators, and analyze these block-norm conditions. The current report does not establish static metric feasibility or nonexistence; issue #768 remains OPEN.
