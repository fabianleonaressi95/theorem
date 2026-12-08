# T215 — Period normalization of the throat class on T^6

Follow-up to T213/T214.  Two new exact facts:

## 1. The orbit sum is EXACT, not averaged

The 90 wall faces distribute over the 15 orbits of 2-cells
as **exactly 6 faces per orbit** -- every single orbit, no
exception.  The descended class [wT] = 6 * omega_all is
therefore canonical: the factor 6 is the literal count of
throat-wall faces per torus 2-cell, not a normalization
choice.

## 2. CORRECTION: the period is cohomological, not metric

CORRECTED (Adiprasito review): if a_i are INTEGRAL
generators of H^1(T^6;Z), then

    <wT, [T^2_ij]> = 6

is a TOPOLOGICAL period -- it does NOT depend on the circle
metric.  Writing a_i = dx_i/L_i for physical coordinates
with period L_i leaves the integral class invariant; what
changes with L_i are geometric AREAS and the metric volume,
not the cohomological pairing.  The earlier table compared
normalizations of differential FORMS, not periods.

What remains genuinely open: identifying the integral
class wT with a geometric area form requires a metric AND
a units choice; the number 6 alone does not determine r0.
The comparison 6 <-> 4 pi r0^2 needs the geometric map F
and a unit convention.  The ball-side pairing 4.118 lives
in a different (relative, ball) group -- no direct
comparison is licensed.

## Program status after T215

Proved chain: alpha_W nontrivial over Q (T210) -> descends
to canonical G0-invariant symplectic class omega_all on
T^6 (T213) -> hard Lefschetz verified (T212/T213) ->
periods computed, normalization reduced to one parameter
(T214/T215).  The Q6 -> PSU bridge now has: topology
(T197-200), channel V6 (T201), Leibniz DGA (T202),
Whitney forms (T203), throat class (T206-W/T210),
torus Lefschetz (T212-215).  Remaining: geometric
normalization + V6 coupling on T^6.
