# Geometry-derived Q6 edge R and L for Aquarius AC

**Status:** parameterized geometric model and numerical regression. This is a candidate wire-network model, not a reconstruction of a physical coil assembly.

Map Q6 vertices into metres by \(x(v)=sPv+o\), with explicit \(P\in\mathbb R^{3\times6}\), scale \(s\), and origin \(o\). Each of the 192 oriented graph edges becomes a straight segment. For explicit wire radius \(a>0\), compute
\[
L_{mn}=\frac{\mu_0}{4\pi}(\Delta x_m\cdot\Delta x_n)
\int_0^1\!\int_0^1
\frac{du\,dv}{\sqrt{\lVert x_m(u)-x_n(v)\rVert^2+a^2}}.
\]
The double integral is evaluated by tensor-product Gauss-Legendre quadrature. Softening regularizes self and coincident-segment terms; it is not an exact finite-cross-section conductor solution.

For uniform DC resistivity \(\rho\) and circular wire radius \(a\),
\[
R_m=\rho\frac{\ell_m}{\pi a^2}.
\]
The 192-by-192 \(L\) is reciprocal by construction. Tests check positive semidefiniteness for representative and full Q6 projections. Reversing an edge orientation reverses its mutual-inductance signs while preserving self-inductance.

The helper solve_rotating_field_q6_ac_from_geometry constructs projected segments, \(R\), and \(L\), then calls the existing three-phase → Q6 face flux → Faraday → Aquarius Kirchhoff solver.

**Limitations:** straight projected edges are idealized conductors; crossings and coincident segments need routing rules. No coil winding, return path, insulation, joints, terminal topology, skin/proximity effects, permeability response, experimental calibration, or new force law is inferred. The model is conditional on the supplied embedding, wire radius, resistivity, and conductor interpretation.
