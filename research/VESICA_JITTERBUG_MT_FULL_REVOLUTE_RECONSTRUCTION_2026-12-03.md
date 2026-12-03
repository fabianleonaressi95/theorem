# Full tetrahedral M_T reconstruction: coordinates and revolute Jacobian

**Date:** 2026-12-03  
**Source:** H. Stachel, *The HEUREKA-Polyhedron*, Colloquia Mathematica Societatis János Bolyai 63 (1991), pp. 456-457, Figs. 7-8.  
**Status:** numerical reconstruction of the full M_T rigid-body branch; not a Maxwell or alpha derivation.

## 1. Source constraints translated into coordinates

Stachel describes M_T by inscribing a symmetric pair of regular triangles in each face of a regular tetrahedron. The eight triangles are the eight panel bodies. At the intermediate position \(r=1:2\), their twelve distinct vertices form a truncated tetrahedron; the panel edges are diagonals of its four hexagons.

Choose the regular tetrahedron
\[
v_0=(1,1,1),\quad v_1=(1,-1,-1),\quad
v_2=(-1,1,-1),\quad v_3=(-1,-1,1).
\]
Its edge length is \(\sqrt 8\). For each consistently outward-oriented face \((i,j,k)\), define the two complementary panels by
\[
p_{ij}(t)=(1-t)v_i+t v_j,\quad
p_{jk}(t)=(1-t)v_j+t v_k,\quad
p_{ki}(t)=(1-t)v_k+t v_i,
\]
and the same triple with \(t\) replaced by \(1-t\).

The squared side length of either panel before common dilation is
\[
\ell(t)^2=8(1-3t+3t^2).
\]
Multiplication by \(\ell(t)^{-1}\) makes all eight panels rigid unit equilateral triangles. This is a common scale choice, not a fitted parameter.

At \(t=1/3\), each tetrahedron edge contains exactly two distinct panel vertices, at fractions \(1/3\) and \(2/3\). Therefore the construction has:
- 8 equilateral panel bodies;
- 12 distinct panel vertices;
- exactly 2 panel incidences at every vertex;
- 12 special joints, one at each shared vertex.

At \(t=1/3\), the panel side squared length before normalization is \(8/3\), and the common scale is \(\sqrt{3/8}\).

## 2. Special-joint sectors

The outward normals of two adjacent tetrahedron faces satisfy
\[
n_f\cdot n_g=-\frac13.
\]
Stachel's alternating normal convention reverses the oriented normal on one panel of each shared pair. Thus the two oriented sector axes satisfy
\[
\hat a\cdot\hat b=\frac13,\qquad
\theta=\arccos(1/3)=70.528\ldots^\circ.
\]
This is the sector angle stated in the source (approximately \(70.52^\circ\)).

For every one of the 12 shared vertices, construct one rigid sector body whose two local hinge axes map to \(\hat a\) and \(\hat b\). Each sector is connected to its two incident panel bodies by two revolute joints. The resulting full model has 20 rigid bodies and 24 revolute joints.

## 3. Instantaneous constraint Jacobian

Each revolute joint contributes five instantaneous constraints:
- two constraints eliminating relative angular velocity perpendicular to the hinge axis;
- three constraints enforcing equality of the two bodies' velocities at the joint point.

With six spatial-twist coordinates per body, the assembled constraint matrix is \(120\times120\). The twist convention in the implementation is \((\omega,v)\), with point velocity \(v+\omega\times x\).

The implementation is in:
- scripts/reconstruct_jitterbug_mt_edge_coordinates.py
- scripts/audit_jitterbug_mt_full_revolute_jacobian.py

Tests are in:
- tests/test_reconstruct_jitterbug_mt_edge_coordinates.py
- tests/test_audit_jitterbug_mt_full_revolute_jacobian.py

The full Jacobian is evaluated at \(t=0.1,1/3,0.4\), away from the endpoint degeneracies. The expected and tested result is rank 113 and nullity 7 at each sample. Six null directions are global \(SE(3)\) motions. The seventh is checked by differentiating the reconstructed panel/sector poses with respect to \(t\), and verifying that this internal branch tangent lies in the Jacobian nullspace.

The finite-difference tangent test is a numerical integrability check of this explicit one-parameter pose curve; it is not a proof of global uniqueness of the motion or a classification of all HEUREKA motions.

## 4. Scope and remaining limits

**Established by this reconstruction**
- explicit rational tetrahedral edge-point construction;
- eight unit equilateral panel poses for interior \(t\);
- twelve two-panel shared vertices;
- twelve sector poses with the source-prescribed axis angle;
- a 20-body / 24-revolute constraint Jacobian;
- numerical rank 113 and one internal tangent after quotienting global \(SE(3)\), at the tested samples.

**Not established**
- a symbolic closed-form factorization of the full Jacobian for all \(t\);
- endpoint regularity at \(t=0\) or \(t=1/2\), where the panel configuration degenerates or becomes multiply covered;
- a global classification of all possible HEUREKA motions;
- any \(U(1)\) reduction, electromagnetic field, discrete Hodge operator, Maxwell coefficient \(C_{\rm eff}\), charge normalization \(q_{\rm eff}\), or prediction of \(\alpha\).

The mechanical reconstruction supplies a concrete \(M_T\) kinematic branch for the subsequent discrete-geometry programme. It does not derive an electromagnetic coupling. The Maxwell/alpha bridge remains OPEN and must be built independently from a 4D cell complex, a gauge bundle, and a geometrically justified discrete Hodge operator.
