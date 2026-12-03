# Q6 Cartan: flat-background and finite-gauge validation

## Question

The matched corner (four complementary faces, cell-averaged coframe
bivector, full derivative of base transport) closes against the implemented
Palatini curvature-sector derivative on the configured non-flat background.
This audit asks whether that closure survives (i) identity links and
(ii) a finite vertex-dependent gauge transformation.

## Protocol

- Flat test: set every oriented canonical link to the identity in
  (SL(2,\mathbb C)), retain the edge coframe data, and compare the matched
  2+2 assembly with the curvature-sector derivative.
- Gauge test: apply one deterministic, non-infinitesimal vertex gauge map
  (U_{uv}\mapsto g_u U_{uv}g_v^{-1}), transform edge coframes with the
  existing spin action, and transform the varied-link generator by
  (X\mapsto g_u Xg_u^{-1}).
- Both tests use the same 24 representative links, six real
  \(\mathfrak{sl}(2,\mathbb C)\) generators per link, and ten incident
  4-cells per link. The audit reports scalar changes and matched residuals.

## Interpretation limits

A successful result supports numerical gauge covariance and robustness of
the matched assembly for these finite configurations. It does not prove a
general gauge-covariance theorem for every allowed input, a discrete
covariant Stokes theorem, convergence, or continuum Palatini/Einstein-Cartan
equivalence. The flat-link test is not a zero-action test: a directional
variation of identity links can produce nonzero first-order curvature.

The test deliberately retains the repository's 80-term logarithm and
derivative implementation. Results therefore concern that finite polynomial
action, up to floating-point tolerance.
