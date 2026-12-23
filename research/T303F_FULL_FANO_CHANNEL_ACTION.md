# T303f — Full Fano incidence and the two-channel action constraint

## Full incidence
The seven nonzero vectors of F_2^3 are the projective points. The normal cap is C={x: x_1+x_2+x_3=1}; the complementary line is L0={x!=0: x_1+x_2+x_3=0}. Every Fano line is {u,v,u+v}. There are seven lines: L0 and six lines each containing two cap points and one point of L0. Thus the four cap points plus the three diagonal points form the complete seven-point Fano plane.

## The seven line charts
Enumeration gives |GL(3,2)|=168. It acts transitively on the seven Fano lines; the stabilizer of one line has order 24 and is isomorphic to S4. The Jitterbug normal formula selects one such cap/line chart. The other six charts are its GL(3,2) orbit; they are not thereby six additional physical configurations.

## What the two parity tetrahedra intertwine
The map (a,b,c) -> (-bc,-ac,-ab) is invariant under global sign complement. Both parity tetrahedra map bijectively to the same four cap points. Under this pointwise identification, a pair (g_L,g_R) preserves the identification iff g_L x = g_R x for every nonzero x. Since those vectors span F_2^3, this is equivalent to g_L=g_R. Hence the common action is diagonal GL(3,2), order 168. If the distinguished normal line is held fixed, it reduces to diagonal S4, order 24.

The independent product has order 168^2=28224; its subgroup preserving the shared pointwise normal identification has order 168 (index 168). In the fixed-line chart, the corresponding comparison is S4 x S4 versus diagonal S4 (index 24).

## Interpretation
This is an exact obstruction to deriving two independent actions from the present shared normal-point identification alone. It is not a no-go theorem for every possible Q6/Jitterbug extension. Independent actions could still arise from additional channel data that distinguish the copies, or from two independently varying Fano frames. Such data are not supplied by the current eight-panel normal quotient.

## Epistemic status
- **EXACT_FINITE_CERTIFICATE:** seven-point/seven-line Fano completion.
- **EXACT_FINITE_CERTIFICATE:** GL(3,2) order 168, transitive orbit of seven lines, line stabilizer order 24.
- **EXACT_FINITE_CERTIFICATE:** shared pointwise normal identification forces a diagonal common action.
- **OPEN_NOT_ESTABLISHED:** intertwiner for full independent GL(3,2)_L x GL(3,2)_R.
- **OPEN:** physical spin interpretation and a geometric mechanism producing two independent Fano frames.

## Reproduction
```bash
python -m unittest tests.test_t303f_full_fano_channel_action -v
python scripts/audit_t303f_full_fano_channel_action.py
```
