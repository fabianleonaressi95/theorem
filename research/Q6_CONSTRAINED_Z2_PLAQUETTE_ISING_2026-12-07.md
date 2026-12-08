# Q6 constrained Z2 plaquette-Ising model

**Status:** finite, exactly constrained statistical-mechanical model proposed for the Q6 cubical 2-skeleton. The code includes exact GF(2) rank checks and a reproducible Metropolis sampler. This is not a black-hole entropy derivation, a horizon model, or a Weitzenbock continuum theory.

## 1. Why the Q6 version must differ from the spherical triangulation

The 2D spherical toy model has triangular faces and each edge is incident to two faces. Q6 is the 6-dimensional cubical complex: it has 64 vertices, 192 edges, 240 square faces and 160 three-cubes. Each Q6 edge belongs to **five** square faces. A link flip therefore flips five plaquette variables, not two. We must not transfer the spherical incidence rule to Q6.

## 2. Z2 link variables and plaquette flux

Assign a link variable
\[
s_e\in\{-1,+1\}
\]
to each oriented Q6 edge. Since the group is Abelian and of order two, orientation reversal does not change the link value. For each square face:
\[
W_f=\prod_{e\subset\partial f}s_e.
\]
In additive notation over GF(2), this is \(w=D_1a\), where \(s_e=(-1)^{a_e}\).

Every elementary 3-cube has six square faces. Its Bianchi identity is:
\[
\boxed{\prod_{f\subset\partial c}W_f=+1.}
\]
In matrix form \(D_2D_1=0\pmod2\), where \(D_2\) is the cube-face incidence.

The implementation constructs all 160 three-cubes directly from their three varying coordinate directions and verifies the chain identity exactly over GF(2).

## 3. Exact count and gauge quotient

The exact ranks on the cubical Q6 complex are:
\[
\operatorname{rank}_{\mathbb F_2}D_1=129,\qquad
\operatorname{rank}_{\mathbb F_2}D_2=111.
\]
Since \(D_2D_1=0\) and \(240-111=129\),
\[
\boxed{\operatorname{im}D_1=\ker D_2,\qquad
\dim\ker D_2=129.}
\]
Thus there are \(2^{129}\) admissible plaquette-flux configurations. The 192 link bits have a 63-dimensional vertex-gauge orbit (the constant gauge transformation acts trivially), so the gauge quotient also has \(2^{192-63}=2^{129}\) configurations.

This count is a finite combinatorial statement. It is not yet a physical entropy. In particular, it does not identify Q6 with a black-hole horizon or calibrate one independent flux bit to a Planck area.

## 4. Dynamics: local link flips

The face-dual interaction graph joins two square faces when they share an edge. Define
\[
H(W)=-J\sum_{\langle f,g\rangle}W_fW_g-h\sum_fW_f.
\]
A proposed move flips one link:
\[
s_e\mapsto-s_e.
\]
It flips exactly the five plaquette fluxes incident to that edge. Because every 3-cube containing the edge contains exactly two of those incident faces, all cube Bianchi products remain \(+1\).

The Metropolis acceptance probability is
\[
P_{\rm acc}=\min(1,e^{-\beta\Delta H}).
\]
One sweep attempts each of the 192 links once in random order. The implementation records energy, plaquette magnetization, acceptance, and lag-one autocorrelations. The seed and all simulation parameters are returned with the time series.

## 5. Gauge invariance

For vertex gauge variables \(g_v=\pm1\), transform
\[
s_{(v,w)}\mapsto g_v s_{(v,w)}g_w.
\]
Every plaquette flux is invariant because each vertex gauge factor appears twice around a closed square. The energy and all observables built from \(W_f\) are therefore gauge-invariant.

## 6. What this model does and does not establish

**Exact finite facts tested by the implementation**
- Q6 has 160 elementary 3-cubes, each bounded by six square faces.
- Every edge is incident to five square faces.
- The GF(2) ranks are 129 and 111 for \(D_1\) and \(D_2\), respectively.
- \(D_2D_1=0\) and \(\operatorname{im}D_1=\ker D_2\).
- Vertex gauge transformations preserve plaquette flux.
- Single-link Metropolis moves preserve all cube Bianchi identities.

**Model choices**
- Ising coupling \(J\), external field \(h\), inverse temperature \(\beta\).
- Face-dual nearest-neighbour interaction.
- Single-link Metropolis update schedule.

**Not established**
- Bekenstein-Hawking \(S=A/(4\ell_P^2)\), logarithmic corrections, or any Planck-area calibration.
- That Q6 is a horizon cross-section or a 2D spherical triangulation.
- A thermodynamic phase transition: Q6 is one finite graph; a scaling family is required.
- A continuum gauge field, Lorentz invariance, teleparallel connection, or PSU/Anti-Twin dynamics.

## 7. Next falsifiable steps

1. Run the sampler at \(J>0\), \(J<0\), and \(J=0\), with multiple seeds and thermalisation checks.
2. Estimate integrated autocorrelation times and compare independent initial conditions.
3. Build a controlled family of Q6-derived complexes/refinements before making thermodynamic-limit claims.
4. Only after specifying a genuine 2D horizon complex, compare its independent physical flux count with area and the Bekenstein-Hawking coefficient.
5. Couple this Z2 sector to the existing finite-time Q6 gauge model only through an explicitly gauge-invariant action; do not identify Z2 plaquette flux with Weitzenbock torsion.

