# Q6 comparison with Borgi's Sheaf-MPNN and PolyNSD

**Date:** 2026-12-23  
**Status:** exact operator identification established for the degree-zero connection Laplacian; numerical implementation and higher-cell extension remain OPEN.  
**Scope:** Q6 cubical 2-skeleton only. This note does not claim a new theorem about continuum geometry or a completed neural-network benchmark.

## 1. External methods audited

The comparison uses the public papers and documentation:

- Alessio Borgi et al., [Polynomial Neural Sheaf Diffusion: A Spectral Filtering Approach on Cellular Sheaves](https://arxiv.org/abs/2512.00242).
- Alessio Borgi et al., [Sheaf-MPNN: A Library for Sheaf Neural Networks as Message Passing](https://arxiv.org/abs/2611.04670).
- [Sheaf-MPNN source repository](https://github.com/alessioborgi/sheaf-mpnn) and [API documentation](https://alessioborgi.github.io/sheaf-mpnn/).

The relevant Sheaf-MPNN identity is local incidence-wise evaluation of the sheaf Laplacian. For an edge e={u,v}, with restrictions F_{u<=e}, F_{v<=e}, its contribution at u is

  F_{u<=e}^T (F_{u<=e} x_u - F_{v<=e} x_v),

and the contribution at v is the analogous transpose-pulled-back expression. Summing over incident edges equals the global block operator. PolyNSD then applies a polynomial p_K of a spectrally rescaled normalized sheaf Laplacian, evaluated by a three-term recurrence; the published default uses a convex mixture of Chebyshev basis responses.

## 2. Existing Q6 assets — do not duplicate

The repository already contains the relevant mathematical infrastructure:

- PR #1448 (merged): rank-two orthogonal edge transports on the 192 Q6 edges, covariant D0 and face operator D1 on the 240 squares, and the degree-one Hodge operator.
- PR #1449 (merged): cubical lattice Bianchi product on all 160 3-cells, including a non-abelian SO(3) control.
- PR #1036 (merged): ordinary cellular sheaf restrictions on the filled square complex force trivial face holonomy when the restrictions are invertible.
- PR #1481 (merged): U(1) link transport, gauge covariance, and curvature obstruction.
- PR #1879 (closed, superseded, not merged): first explicit equivariant cellular-local-system experiment.
- PR #1880 (open draft at the time of this audit): S6-equivariant rank-five coefficient complex. Its coefficient action is a constant standard S6 representation; it is not a learned, incidence-dependent sheaf and it does not classify the curved Q6 connections.

The present work must extend these operators, not introduce another independent Q6 cell enumerator or another unrelated D0/D1 implementation.

## 3. Exact identification: Q6 connection D0 as a graph cellular-sheaf coboundary

Let each vertex stalk and edge stalk be R^r with the standard Euclidean inner product. Choose an orientation e=(u,v) for each edge and let T_{u->v} be the invertible transport already stored by the Q6 connection.

Define the two endpoint restriction maps by

  F_{u<=e} = -T_{u->v},       F_{v<=e} = I_r.

The edge coboundary block is therefore

  (delta_F x)_e = F_{u<=e} x_u + F_{v<=e} x_v
                = x_v - T_{u->v} x_u.

This is exactly the convention for D0 in src/q6_degree_one_cubical_weitzenboeck.py. Consequently, with the direct-sum Euclidean inner products,

  L_F = delta_F^* delta_F = D0^T D0.

This is an exact algebraic identity, not a floating-point observation. It identifies the Q6 degree-zero connection Laplacian with the graph-level cellular-sheaf Laplacian used by the Sheaf-MPNN formulation. The local message at u is

  F_{u<=e}^T (F_{u<=e} x_u + F_{v<=e} x_v)
    = T_{u->v}^T (T_{u->v} x_u - x_v),

and the message at v is

  F_{v<=e}^T (F_{u<=e} x_u + F_{v<=e} x_v)
    = x_v - T_{u->v} x_u.

The sum over edges is precisely the block action of D0^T D0. For orthogonal T, T^T=T^{-1}; for general invertible T the same formula remains the Euclidean adjoint formula, but gauge changes must also transport the stalk inner products if one wants invariant spectra.

**Orientation check.** Reversing e replaces T by T^{-1} and exchanges the endpoint restrictions up to the common edge-stalk frame. The resulting edge energy is unchanged when the corresponding edge-stalk coordinate change is applied consistently.

## 4. Important boundary: graph sheaf versus higher-order Q6 cellular complex

The exact identification above is degree zero on the 1-skeleton. It does not turn the whole cubical 2-skeleton into a graph neural sheaf.

The existing Q6 face operator satisfies, for a curved connection,

  D1 D0 = square-holonomy defect,

and is generally nonzero. Thus the pair (D0,D1) is not a cochain complex for a generic curved connection. In the flat case the obstruction vanishes and the usual cochain-complex identity is recovered.

Borgi's graph-level Sheaf-MPNN local rule directly reproduces L0=D0^*D0. It does not by itself implement the face term D1^*D1 in the degree-one Hodge Laplacian

  Delta_1 = D0 D0^* + D1^* D1,

nor the 3-cell Bianchi audit. A genuine higher-order extension must include square stalks, face restrictions, orientation conventions, and the curvature/holonomy obstruction explicitly. It must not silently impose D1 D0=0 on curved data.

## 5. PolyNSD transfer: mathematically legitimate first experiment

For a fixed Q6 sheaf/connection, let L_F=D0^*D0 and let M be the positive block-diagonal normalization used by the chosen model. Define the symmetric normalized operator

  Delta_F = M^{-1/2} L_F M^{-1/2}.

After establishing a valid upper spectral bound lambda_max, set

  L_tilde = (2/lambda_max) Delta_F - I.

For K>=1, evaluate a Chebyshev polynomial filter without materializing a dense global matrix:

  Z_0 = X,
  Z_1 = L_tilde X,
  Z_{k+1} = 2 L_tilde Z_k - Z_{k-1},
  P_K(L_tilde)X = sum_{k=0}^K theta_k Z_k,

with theta=softmax(eta) for the convex-mixture parameterization. Every multiplication by L_F can be performed as edge-local restriction, comparison in the edge stalk, transpose pullback, and vertex aggregation. The same sparse incidence pattern and fixed restrictions are reused across recurrence steps.

The spectral interval and non-expansive bound are conditional on the actual normalization and on verifying the spectral bound for this Q6 operator. Do not copy lambda_max=2.0 without proving that the chosen normalized operator has spectrum in [0,2]. Do not claim that a convex mixture alone establishes a bound if the basis functions or rescaling differ from the stated PolyNSD setup.

## 6. Required audit sequence

1. **Exact local/global equality:** construct a small deterministic Q6 rank-r example and compare the edge-local accumulation with the explicitly assembled D0^T D0. This should be an exact rational/integer block identity for rational transports, with a separate floating-point regression for orthogonal random transports.
2. **Orientation and gauge covariance:** reverse selected edge orientations; apply vertex frame changes G_v and the induced edge-frame changes; verify the coboundary and Laplacian transform by the corresponding block changes. For non-orthogonal G_v, transport the inner products rather than asserting ordinary Euclidean spectral invariance.
3. **Curved versus flat separation:** test D1D0 against the independently computed square holonomy defect, reusing PR #1448/#1449 code. The curved case must not be forced into a cochain complex.
4. **Polynomial recurrence:** compare K=1,2,3 recurrence outputs against direct polynomial evaluation on a small exact symmetric matrix; then compare local sparse products against global sparse products.
5. **Spectral scaling:** certify or numerically bound the spectrum of the exact selected normalization. Label a computed bound NUMERIC unless a rational/interval certificate is supplied.
6. **Equivariance:** test only the subgroup actually acting on the selected transport assignment. S6 coordinate permutation symmetry is not the same as the full Q6 automorphism group, and a generic curved connection need not be invariant under either.
7. **Higher-cell extension:** only after the graph-level identity is established, formulate stalks and restrictions on squares and 3-cells and derive the correct degree-one/degree-two operators.

## 7. Epistemic status

- **EXACT_ALGEBRAIC:** with F_{u<=e}=-T_{u->v}, F_{v<=e}=I, the graph sheaf coboundary is exactly the existing Q6 covariant D0, and its degree-zero Laplacian is D0^*D0.
- **EXACT_COMBINATORIAL:** Q6 has 64 vertices, 192 edges, 240 square faces and 160 cubes.
- **NUMERIC (existing audits):** matrix residuals, spectra and generic curved-connection tests in the merged Q6 audits.
- **OPEN:** implementation-level local/global regression; PolyNSD recurrence on Q6; a certified spectral bound for the selected normalization; a higher-order sheaf extension that includes square stalks and curved holonomy; equivariance classification for the curved connection family.
- **NOT CLAIMED:** a new theorem of Borgi, a reproduction of their benchmark results, a continuum Cartan/Weitzenbock identification, or a full Q6 higher-order neural sheaf.

## 8. Immediate next deliverable

Implement a single reference operator apply_q6_sheaf_laplacian_local(x, links, masses) reusing the canonical Q6 edge list and the established transport convention. Test it against D0.T @ D0 @ x for several rational rank-two transports and all coordinate-edge orientations. Then implement the Chebyshev recurrence over this local operator only after the normalization bound is checked. This is the clean bridge from the existing verified Q6 connection to Borgi's computational framework.
