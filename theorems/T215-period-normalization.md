# T215 — Period normalization of the throat class on T^6

Follow-up to T213/T214.  Two new exact facts:

## 1. The orbit sum is EXACT, not averaged

The 90 wall faces distribute over the 15 orbits of 2-cells
as **exactly 6 faces per orbit** -- every single orbit, no
exception.  The descended class [wT] = 6 * omega_all is
therefore canonical: the factor 6 is the literal count of
throat-wall faces per torus 2-cell, not a normalization
choice.

## 2. Period normalization = one free parameter

<wT, T^2_ij> = 6 * Area(T^2_ij) where Area depends on the
circle metric:

| circle metric | period | implied r0 (4 pi r0^2 = period) |
|---|---|---|
| combinatorial edge = 1 | 6.000 | r0 = 0.691 |
| smooth circumference 2pi | 236.87 | r0 = 4.342 |
| (reference) r0 = 1.3 Ellis baseline | 21.237 | -- |
| ball-side pairing T206-W2 | 4.118 | -- |

The continuum baseline r0=1.3 sits between the two natural
discrete normalizations; nothing forces either choice yet.

## What remains open

The period is now reduced to ONE geometric datum: the scale
of the circle factors (equivalently the identification of
the combinatorial edge length with a continuum length).
Candidates to fix it:

- the PSU spatial metric g = gc +/- gr pulled back through
  the T209 E_par map (rank-3 obstruction returns here);
- the map F: S^2 -> |K| whose degree would fix units;
- requiring the torus period to match the ball-side
  pairing 4.118 -> implies edge length ~0.686 (close to
  the r0=0.691 combinatorial value -- suggestive but not
  a proof).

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
