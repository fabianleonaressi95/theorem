# Explicit 3-D conductor routes with return paths for Q6/Aquarius

**Status:** geometric implementation and numerical audit; physical interpretation remains conditional on supplied route data and material parameters.

## Why this layer is separate

The graph-winding model in the preceding work specifies closed cycles on Q6 edges. Its projected edges are not automatically a realizable conductor layout. This layer instead accepts each coil as an ordered, user-supplied 3-D polyline in metres. The final point is connected to the first, so the input must explicitly include the outgoing path, bends, and return route. No missing return path is synthesized.

Each route represents one closed series turn. A multi-turn winding must be supplied as its actual conductor centreline; the code does not multiply an abstract loop by a turn count and pretend that this reproduces the geometry or mutual coupling.

## Geometry and field coupling

For route vertices \(r_k\), the oriented vector area is
\[
A=\frac12\sum_k r_k\times r_{k+1},\qquad r_{n}=r_0.
\]
In a uniform magnetic phasor field \(\widehat B\), the flux per turn is \(\Phi=A\cdot\widehat B\), and the Faraday emf convention is \(\widehat{\mathcal E}=-i\omega\Phi\). This vector-area expression is valid for a closed polygon, including a non-planar polygon, in a uniform field. It is not a general nonuniform-field flux integrator.

The route is split into straight segments. Segment DC resistance uses \(R=\rho\ell/(\pi a^2)\), including the explicit return segments. Segment mutual inductances use the existing softened-filament Neumann double integral. A coil/segment incidence matrix aggregates the segment operators:
\[
R_c=\operatorname{diag}(A_R R_s),\qquad L_c=A_L L_s A_L^T,
\]
where the implementation's segment-to-coil incidence is denoted by \(C\), giving more simply \(L_c=C L_s C^T\). The phasor system is
\[
(R_c+i\omega L_c)I=-i\omega\Phi.
\]

A clearance audit rejects non-adjacent conductor segments whose centreline separation is less than the specified diameter \(2a\). Adjacent segments of the same route are allowed to meet at their intended bend.

## Validation and limitations

Tests cover orientation reversal of flux, explicit inclusion of the closing return segment in resistance/inductance, mutual-inductance reciprocity, positive-semidefinite tolerance, crossing/clearance rejection, and invalid route input.

The inductance remains a regularized thin-filament approximation; resistance is DC and assumes uniform circular cross-section. Skin/proximity effects, insulation, joints, terminals, temperature dependence, nonuniform magnetic fields, and experimental calibration are not modelled. Clearance is a centreline geometric check, not a mechanical or dielectric certification. The implementation does not infer a physical route from Q6, and it introduces no new force law. A Q6-to-hardware embedding remains a separate, explicit modelling decision.
