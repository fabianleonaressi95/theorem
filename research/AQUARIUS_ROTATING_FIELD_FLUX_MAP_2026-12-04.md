# Aquarius: geometric flux map for a rotating three-phase field

**Status:** exact polygon-area reduction plus deterministic numerical regression. The model uses a spatially uniform prescribed field and explicit polygonal loop geometry; it is not a measured apparatus model.

## 1. Field convention

For three balanced phase axes
\[
\alpha_k=\frac{2\pi k}{3},\qquad k=0,1,2,
\]
and phase excitations proportional to \(B_p\cos(\omega t-\alpha_k)\), the rotating-field synthesis gives
\[
\mathbf B(t)=\frac{3B_p}{2}
\begin{pmatrix}\cos(\omega t+\varphi)\\
\sin(\omega t+\varphi)\\0\end{pmatrix}.
\]
Using the convention \(\mathbf B(t)=\Re(\widehat{\mathbf B}e^{i\omega t})\), the peak phasor is
\[
\widehat{\mathbf B}=\frac{3B_p}{2}e^{i\varphi}(1,-i,0)^T.
\]
The sign of the second component fixes the rotation convention. Reversing the phase sequence changes the sign of that component.

## 2. Polygon geometry and flux

For an ordered planar polygon with vertices \(r_0,\ldots,r_{n-1}\), closed implicitly, define its oriented area vector
\[
\mathbf A=\frac12\sum_{j=0}^{n-1}r_j\times r_{j+1},\qquad r_n=r_0.
\]
It is translation invariant, has magnitude equal to polygon area, and reverses sign under orientation reversal. For a uniform field and an \(N\)-turn winding following this polygon,
\[
\widehat\lambda=N\,\mathbf A\cdot\widehat{\mathbf B},
\qquad
\widehat{\mathcal E}=-i\omega\widehat\lambda.
\]
Here \(\lambda\) is flux linkage in Wb-turn. This is an exact surface integral for a uniform field and planar polygon. It is not exact for a spatially varying field; then one must integrate \(\mathbf B(r)\cdot n\) over a specified finite surface.

The implementation rejects non-planar and degenerate polygons, preserves orientation, accepts explicit turn counts, and returns flux-linkage and Faraday-emf phasors.

## 3. Regression checks

The tests verify:
- the oriented area vector and translation invariance;
- the \(3/2\) balanced three-phase field amplitude;
- phase-shift and orientation-reversal behavior;
- Faraday scaling \(|\widehat{\mathcal E}|=\omega|\widehat\lambda|\);
- zero flux for a loop whose normal is parallel to the field's rotation axis;
- rejection of degenerate and non-planar polygons.

## 4. Relation to Q6 and the AC network

The chain can now be written with an explicit geometry layer:
\[
\text{balanced three-phase drive}
\to\widehat{\mathbf B}
\to(\mathbf A_f,N_f)
\to\widehat\lambda_f
\to\widehat{\mathcal E}_f
\to Z_{\rm loop}(\omega)\widehat I.
\]
The final circuit solve is provided by the merged Aquarius AC model in PR #844. The present module supplies a possible flux phasor only when the physical loop polygon and turn count are independently specified.

A Q6 square face is an abstract oriented 2-cell, not a physical planar loop in metres. To assign a physical flux to a Q6 face requires an embedding \(x:Q_6\to\mathbb R^3\), a choice of which embedded face boundary carries a winding, a scale, turn count, and a field placement. None is inferred here. The abstract face-to-physical-coil map therefore remains **OPEN**.

## 5. Epistemic boundaries

| Statement | Status |
|---|---|
| Polygon area-vector formula | EXACT for ordered planar polygon |
| Uniform-field flux linkage \(N\mathbf A\cdot\widehat{\mathbf B}\) | EXACT under the stated uniform-field assumption |
| Three-phase resultant field and phasor convention | EXACT for the balanced ideal phase model |
| Faraday phasor \(-i\omega\widehat\lambda\) | EXACT under the adopted \(e^{i\omega t}\) convention |
| Unit tests for orientation, phase, frequency and planarity | NUMERICALLY VERIFIED |
| Finite-coil field gradients, fringing, iron-core response and saturation | OPEN / not modelled |
| Q6 embedding, physical winding assignment and calibrated scale | OPEN |
| Mechanical coupling to the Jitterbug path and energy balance including actuator work | OPEN |

This is a falsifiable geometry-to-flux interface, not a claim of generator performance, energy gain, or a new electromagnetic law.
