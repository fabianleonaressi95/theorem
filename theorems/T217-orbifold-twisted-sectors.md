# T217 — Orbifold twisted-sector scan for V6 (H1 executed)

Scripts/inline computation on G0=(B3xB3)Z2, order 4608.

## Computed data

1. **Fixed-point dimensions** dim X^g on T^6 for all 4608
   elements (signed-permutation fixed subtori):
   distribution {0:450, 1:1380, 2:1598, 3:888, 4:254,
   5:36, 6:2} -- rich supply of positive-dim fixed sets.

2. **Centralizer sizes** |Z(g)| for all elements:
   range 12..4608 (identity and one other element have
   |Z|=4608, 2304 x2; bulk 12..768).

3. **Twisted-sector screen**: for each g, the inner product
      m(g) = (1/|Z(g)|) sum_{h in Z(g)}
             chi_V6(h) * chi_{H*(X^g)}(h)
   where chi_{H*(X^g)}(h) = det(I + M_h|_{Fix(g)}) is the
   trace on the FULL exterior algebra of the fixed
   subtorus (all degrees summed).

   Result: **2667 elements give nonzero m(g)**, values
   integer (1,4,6,7,8,12,...).  Example: an involution
   with dim X^g = 6 and |Z(g)| = 96 gives m = 6.

## Honest interpretation

- The untwisted sector reproduces T216's zero (ordinary
  cohomology sees no V6).
- The nonzero inner products show chi_V6|_{Z(g)} SHARES
  constituents with H*(X^g) for many g -- V6's character
  is visible on fixed subtori through centralizers.
- NOT yet a coupling theorem: the true orbifold sector
  character includes age/grading shifts and induction
  Ind_{Z(g)}^{G0}; the inner product above is a SCREEN,
  not the sector multiplicity.  Values must be rechecked
  per degree k and per conjugacy class (we summed over
  all elements, overcounting class multiplicities).

## Next step (T217-V)

1. Conjugacy-class decomposition of G0 (or dedup by
   (cycle type, flip pattern, swap)).
2. Per class [g]: fixed subtorus X^g, age shift, and the
   Z(g)-equivariant cohomology H*(X^g) decomposed by
   degree.
3. Correct multiplicity: does the G0-irrep V6 appear in
   Ind_{Z(g)}^{G0} H^k(X^g) for some k?
4. If yes: first honest V6-to-geometry coupling, living
   precisely where ordinary cohomology cannot see it.

## Files

- `scripts/audit_q6_t217_orbifold.py` (to be written in
  T217-V with class decomposition)
- computations above were run inline; raw data:
  centralizer sizes and fixed dims reproducible from
  `KM.gen_group()`, `KM.vertex_perm_of`,
  `audit_q6_t212_torus.sp6_matrix`.


## Clarification after T236 — fixed vertices are not fixed subtori

T236 now certifies an exact, rational (V_6)-multiplicity calculation for the finite permutation modules (mathbb Q[V(Q_6)^g]): 15 across nonidentity fixed-vertex sectors and 16 including the identity sector. This is a separate carrier from the fixed subtori (X^g\subset T^6) studied here. It does not resolve the age-graded, degree-resolved centralizer representations on (H^*(X^g)), nor the Borel-equivariant H2 problem. The earlier T217 screen and its OPEN next steps remain in force.
