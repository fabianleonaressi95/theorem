# FPS-derived Q6 Dirac link transport: PSU/Anti-Twin two-cap benchmark

**Status: NUMERIC, conditional on the explicit embedding and numerical discretization below. This is the first FPS-derived Lorentz-spin link model on all 192 Q6 edges; it is not an exact nonlocal-gravity solution or a proof of a physical PSU–Anti-Twin wormhole.**

## 1. Explicit geometric identification

The Q6 graph is (T\times T), with 64 vertices, 192 edges, and 240 square faces. A vertex is a pair of trigram octants. To make continuum transport computable, this audit chooses the following embedding:

- first trigram factor: angular octants on a spherical section (r=3M) of the FPS GF1 Kerr–Schild geometry with (M=1,a=+0.7M,\ell=M/3), interpreted as the PSU cap;
- second trigram factor: the corresponding Anti-Twin chart with (a=-0.7M), pulled back by ((\theta,\phi)\mapsto(\pi-\theta,-\phi));
- every trigram edge is the shortest great-circle arc between its two signed octant directions.

This is a declared sampling convention. Q6 itself does not uniquely prescribe this embedding; results must be re-evaluated if the physical map from Q6 to the throat is changed.

## 2. Lorentz-spin connection

The FPS Kerr–Schild coframe (E^a{}_{\mu}) is used with signature ((-+++)). Its Levi-Civita connection is obtained numerically from the tetrad postulate,
[
\omega_\mu{}^a{}_b
=E^a{}_\nu(\partial_\mu e_b{}^\nu+
\Gamma^\nu{}_{\mu\lambda}e_b{}^\lambda).
]
The GF1 potential is evaluated as
[
\Phi=\frac{M}{\ell}\operatorname{Re}
\left[\frac{\operatorname{erf}((r+iy)/(2\ell))}
{(r+iy)/(2\ell)}\right].
]
Central finite differences approximate metric/tetrad derivatives. Each link transporter is a midpoint path-ordered product of the four-component Dirac connection,
[
U_{vw}\simeq\prod_j
\exp\left[-\frac14\omega_{\mu ab}(x_j)
\gamma^{ab}\,\Delta x_j^\mu\right].
]
The representation is (Spin(1,3)), not merely the compact (SU(2)) subgroup. A 4-component Dirac fibre at each of 64 vertices gives 256 complex components. The earlier 128-dimensional two-component construction remains the Weyl/spin-1/2 kinematic model; it is not the full four-dimensional Dirac module.

## 3. Two-cap links and holonomy

Each of the 12 trigram edges is integrated on each cap and reused over the other factor, giving 24 unique cap links and 192 Q6 graph links. The 240 elementary square holonomies are computed from the ordered link products. They are not prescribed to be trivial. Mixed-factor square holonomy tests the compatibility of the two cap actions on the shared Dirac fibre.

## 4. Positive covariant energy

Lorentz-spin transport is generally non-unitary in the ordinary positive-definite component norm. Therefore the energy matrix is assembled from
[
Q[\psi]=\sum_{(v,w)}\|\psi_v-U_{vw}\psi_w\|_2^2.
]
For each oriented edge its block contribution is
[
\begin{pmatrix}I&-U\\-U^\dagger&U^\dagger U\end{pmatrix}.
]
This construction is Hermitian positive semidefinite by construction. It is a covariant graph energy operator, not the Dirac operator itself.

## 5. Numerical limitations and next validation gates

The output records all square holonomies and the 256-dimensional energy spectrum. Before interpreting the spectrum physically, perform:
1. finite-difference step convergence;
2. path-ordering step convergence;
3. comparison of the numerical spin connection against an independent Cartan/anholonomy implementation;
4. alternative Q6-to-continuum embeddings;
5. explicit PSU/Anti-Twin throat transition functions and boundary conditions;
6. construction of a first-order Dirac operator with compatible Clifford edge directions.

No claim is made that the 49 mixed Q6 modes are independent eigenmodes or that this model solves the FPS nonlocal field equations.
