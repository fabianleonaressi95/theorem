# T331 — M_T endpoint refined singular-spectrum audit

T330 found a marked decrease in the smallest retained singular value near
r = 0.49. T331 refines that observation at six interior samples approaching
the endpoint r = 1/2.

For each sample it reconstructs the same frozen T323 configuration, fixes the
global SE(3) gauge, evaluates the 120 x 114 Jacobian, and records numerical
rank, residual, smallest retained singular value, smallest singular value,
and a condition proxy.

A passing result only establishes a strictly decreasing sampled spectral
trend while the numerical rank remains 113. It does not infer the endpoint
rank by extrapolation, prove a singularity at r = 1/2, or establish global
connectivity between M_O and M_T.

Epistemic status: NUMERIC_ENDPOINT_SPECTRAL_TREND_ON_FINITE_INTERIOR_SAMPLES;
EXACT_ENDPOINT_AND_GLOBAL_CONNECTIVITY_REQUIRE_SEPARATE_CERTIFICATES.

Run: `python scripts/audits/t331_mt_endpoint_spectral_refinement.py`
