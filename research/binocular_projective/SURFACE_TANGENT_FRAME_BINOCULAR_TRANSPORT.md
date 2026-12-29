# Intrinsic tangent-frame transport on a binocular curved surface

**Status:** geometry audit implemented; test suite added; CI status must be checked on the resulting commit.  
**Epistemic label:** exact differential-geometric definitions + numerical finite-difference audit. No biological or matching-performance claim.

## 1. Why replace the pseudoinverse lift

The earlier expression
\[
v_L\mapsto J_R(P)J_L(P)^+v_L
\]
is an image-to-image least-norm construction. It is not, by itself, the Levi-Civita transport of a vector field on a surface. It can depend on the chosen ambient lift and on conditioning of the projection Jacobian.

The replacement uses a shared intrinsic orthonormal tangent frame
\[
E(u,v)=(e_1(u,v),e_2(u,v)),\qquad E^TE=I_2,
\]
on a parameterized surface \(X(u,v)\subset\mathbb R^3\). A tangent vector is represented by its two intrinsic components \(w=(w^1,w^2)\). Each camera sees a different image vector:
\[
w_L^{img}=J_L(X)Ew,\qquad w_R^{img}=J_R(X)Ew.
\]
The two image vectors need not agree. The intrinsic components are the common object being compared.

For a path \(c(s)=(u(s),v(s))\), the frame connection is
\[
\omega_i=\langle e_2,\partial_i e_1\rangle.
\]
With the frame convention used in the code, parallel transport of components obeys
\[
\frac{dw}{ds}=-\omega_i(c(s))\dot c^i(s)Jw,
\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
The implemented polygonal integrator accumulates the connection along segment midpoints and applies the corresponding planar rotation. It preserves the norm of the tangent components exactly up to floating-point roundoff.

## 2. Synthetic surface and cameras

The audit uses the non-planar Monge patch
\[
X(u,v)=\left(u,v,z_0+\frac{k_1}{2}u^2+\frac{k_2}{2}v^2+\tau uv\right),
\]
with \(z_0=4\), \(k_1=0.8\), \(k_2=-0.45\), and \(\tau=0.25\). The left and right pinhole cameras have centers \((-0.06,0,0)\), \((0.06,0,0)\) and converge toward \((0,0,4)\).

The projection differential restricted to the tangent plane is the \(2\times2\) map
\[
A_e(u,v)=J_e(X(u,v))E(u,v).
\]
Where this matrix is nonsingular, image tangent displacements can be represented in the shared frame by solving \(A_e w=w_e^{img}\). This is a local coordinate recovery, not an image correspondence algorithm.

## 3. What the audit checks

The script scripts/audits/binocular_surface_frame_transport.py reports:

- orthonormality of the surface frame;
- condition numbers of both camera-to-image tangent maps;
- preservation of intrinsic vector norm under parallel transport;
- accumulated connection angle along an open path;
- closed-loop holonomy around a parameter-space rectangle;
- recovery of the same intrinsic components from each camera's projected tangent vector.

The nonzero loop holonomy is the relevant curvature-sensitive quantity. A flat surface with a globally constant frame would give zero holonomy. For a curved surface, holonomy is related to the integral of Gaussian curvature over the enclosed patch (Gauss–Bonnet, with orientation/sign conventions).

The image vectors differ between eyes because the camera projection differentials differ. That is expected and is not an error: the common representation is the intrinsic tangent frame, not raw pixel orientation.

## 4. Connection to the original Citti–Sarti model

The original V1 construction is formulated on the roto-translation group
\[
SE(2)\simeq\mathbb R^2\rtimes S^1,
\]
with
\[
X_1=\cos\theta\,\partial_{x_1}+\sin\theta\,\partial_{x_2},
\quad X_2=\partial_\theta,
\quad X_3=[X_1,X_2].
\]
Its hypoelliptic operator is
\[
FP=X_1+X_2^2,
\]
and the paper constructs a symmetrized kernel from the fundamental solution, schematically
\[
K_{V1}(p,q)=\Gamma(p,q)+\Gamma(q,p).
\]
The cortical association variable is therefore a position-orientation lift on \(SE(2)\), not a 3D surface tangent bundle.

The mathematically clean interface is a map from the surface tangent direction to each image's local orientation:
\[
\vartheta_e(u,v;w)=\operatorname{atan2}
\big((A_e w)_2,(A_e w)_1\big)\pmod\pi.
\]
This yields two monocular orientation lifts \(p_e=(x_e,y_e,\vartheta_e)\in SE(2)/\{\vartheta\sim\vartheta+\pi\}\), while the shared \(w\) remains the common geometric source. A binocular cortical coupling can then compare the two Citti–Sarti kernels after pulling their arguments back to the same surface point/frame. It must preserve the paper's actual kernel/operator rather than replace it with PCA or an arbitrary graph smoother.

**Important boundary:** this commit does not discretize or solve the original Fokker–Planck fundamental-solution problem and does not claim that the induced binocular kernel is equivalent to Citti–Sarti's kernel. That requires a separate numerical PDE/kernel implementation and convergence tests. The present code establishes the differential-geometric input and its camera maps.

## 5. Scope and limitations

- The surface is known analytically; no surface reconstruction from images is attempted.
- The same surface point is used to compare the two projection differentials. No blind correspondence is solved.
- Camera calibration and poses are exact synthetic inputs.
- The finite-difference camera Jacobian and frame connection are numerical approximations.
- The local tangent map becomes ill-conditioned near projection singularities; its condition number is reported.
- The parallel transport is along specified parameter-space paths; it is not a global identification of tangent spaces independent of path. Nonzero holonomy is precisely the curvature effect.
- This is not a biological validation and not a Panum calibration.

## 6. Reproduction

Run:
    python scripts/audits/binocular_surface_frame_transport.py --json
    pytest -q tests/test_binocular_surface_frame_transport.py

The test file checks frame orthonormality, norm preservation, full rank of the local projected tangent maps, distinct left/right camera maps, intrinsic coordinate recovery, and nonzero loop holonomy.

## 7. Next experiment

Only after this geometry audit is independently tested should the next module:

1. sample a two-dimensional grid of surface points and tangent directions;
2. compute monocular orientation lifts in both images;
3. implement the original \(FP=X_1+X_2^2\) kernel on a controlled \(SE(2)\) grid, checking convergence as spatial/angular resolution changes;
4. compare the original Citti–Sarti association operator with a binocularly coupled version, keeping the surface transport and cortical diffusion as separate operators;
5. add blind matching only after a clearly specified observation model, candidate generation, and non-oracle scoring protocol exist.

No matching F1 score is reported here because this commit is a geometry/transport audit, not a matching benchmark.
