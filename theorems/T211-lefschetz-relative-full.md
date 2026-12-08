# T211 — Lefschetz on the full cubical complex and throat pair

Script: `scripts/audit_q6_t211_lefschetz.py`
Data: `audits/Q6_T211_LEFSCHETZ.json`

## Verified facts

- Absolute cohomology of the cubical complex of I^6:
  `H* = (1,0,0,0,0,0,0)` — the 6-ball is contractible,
  confirmed numerically in every degree.
- Throat-relative pair `(I^6, A)` with
  `A = {cells with all vertex lats <= 0}` (minus side +
  equator; verified downward-closed, 0 violations):
  relative cochain dims `(22,96,165,140,60,12,1)` and
  coboundary ranks `(22,74,91,49,11,1,0)` telescope
  exactly -> **H*(I^6,A) = 0 in ALL degrees: the pair is
  acyclic**.

## Structural dichotomy (the real obstruction)

| Complex | Cohomology | Room for cup/Lefschetz |
|---|---|---|
| K^(2) skeleton (absolute) | b=(1,0,111) | none: no cells deg>=3 |
| (K, K_-uK0) triad | H^2=91 only | none: 2-dim complex |
| (I^6, K^(2)) | H^3=111 only | concentrated in one degree |
| (I^6, A_throat) | ACYCLIC | full degrees but trivial |

Nontrivial cohomology exists ONLY in truncated or
skeleton-relative complexes, where the cup product has no
room to land; the full complex has room but is acyclic.
This is now a verified numerical fact, not a conjecture.

## Consequence for the Adiprasito question

A Lefschetz structure on the cubical Q6 carrier with the
standard differential requires leaving this dichotomy:

1. **Torus quotient** T^6 = I^6/(opposite faces):
   H* = exterior algebra Lambda*R^6, dims C(6,k),
   symmetric -- the ONLY option giving full graded
   cohomology.  T^6 = (S^1)^6 as complex 3-torus admits
   hard Lefschetz via the Kähler form.  Cost: loses the
   ball carrier and possibly part of the throat equator
   structure; symmetry G0 must be re-examined on the
   quotient.
2. **Different subcomplex/pair**: any subcomplex that is
   neither contractible nor a deformation retract of a
   half-space -- e.g. skeleton pairs (K^(k),K^(k-1)) or
   complexes built from the hexagram incidence beyond
   cubical faces.  Not yet identified.
3. **Deformed differential**: cohomology stops being
   topological; weakest option, model-dependent.

The wall class alpha_W remains nontrivial over Q in
H^2(K,K_-uK0)=91 (T210) but cannot serve as Lefschetz
class omega: every complex where it lives has no degree-4
target for omega cup omega.
