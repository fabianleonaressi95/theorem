# Exact spherical-log disparity: D6 audit extension

**Status: MODEL / NUMERIC AUDIT IN PREPARATION.** This module supplies an exact intrinsic disparity feature on the unit sphere; it does not assert a physiological model.

For unit retinal rays \(r_L,r_R\), define the geodesic midpoint
\[
c=\frac{r_L+r_R}{\|r_L+r_R\|},
\]
and the intrinsic tangent disparity
\[
\Delta_c=\operatorname{Log}_c(r_R)-\operatorname{Log}_c(r_L)\in T_cS^2.
\]
The two coordinates are components in the orthonormal azimuth/elevation frame at \(c\). Exchanging the eyes preserves \(c\) and reverses \(\Delta_c\). At small angular separations this agrees to first order with the coordinate difference \((h_R-h_L,v_R-v_L)\).

The logarithm is undefined for antipodal rays; the implementation rejects that case explicitly. Identical rays return zero disparity. The construction is intrinsic to the sphere, unlike the first-order chart subtraction used in the original benchmark.

This is a geometry-level feature definition only. It does not by itself establish that the sheaf connection improves prediction, that the 49 mixed Q6 states are physiological, or that the feature corresponds to neural encoding. The discriminating experiment must compare, on identical stimulus splits and noise realizations:

1. first-order disparity + flat graph connection;
2. first-order disparity + Levi-Civita sheaf connection;
3. exact spherical-log disparity + flat graph connection;
4. exact spherical-log disparity + Levi-Civita sheaf connection.

Threshold provenance, stimulus-level splits, and all 1+7+7+49 sectors must remain explicit. Multi-seed and multi-noise results are required before drawing a predictive conclusion.
