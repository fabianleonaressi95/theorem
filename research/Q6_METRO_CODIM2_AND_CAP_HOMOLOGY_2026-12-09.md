# Q6 metro: codimension-two star links and complete cap homology

**Status: PASS — 67,484,160 codimension-two prefix-link thresholds and 111,990 complete local H2 calculations.**
**Scope: necessary PL-link and local-topology certificates; not yet a full métro construction.**

## 1. Ambient star unions: a codimension-two local test

Let (M) be the explicit combinatorial (S^6) from the ambient-link audit, and let
(v_1,ldots,v_{304}) be the fixed face-centre tabula order. For a cut (r), set
(W_r={v_1,ldots,v_r}). An ambient 6-simplex (sigma) belongs to the union
[
A_r=igcup_{vin W_r}operatorname{st}_M(v)
]
if and only if its unique republic triangle (sigmacapGamma) contains a
vertex of (W_r). Label (sigma) by the least global rank among those three
vertices. Thus membership in (A_r) is a sublevel-set condition on this label.

Every codimension-one face of (M) is incident to exactly two 6-simplices:
the audit finds 161,280 such faces. Every codimension-two face has a circular
link. The exact incidence reconstruction finds 222,720 codimension-two faces,
and every link is a connected cycle:
- 184,320 cycles have length 4;
- 38,400 cycles have length 6.

For every codimension-two link cycle and every one of the 303 cuts, the
selected 6-simplices form either the empty set, the full cycle, or one
connected interval. This is checked without enumerating all selected
subsets: each cycle edge contributes a threshold-transition interval, and
an exact difference-array sweep verifies that the number of boundary
transitions is always 0 or 2.

Total thresholds checked:
[
222,720cdot303=67,484,160.
]

**Meaning:** no prefix star union has multiple disjoint boundary arcs around
any codimension-two face. This is a strong local PL gate. It does not by
itself recognize the higher-codimension links as PL balls or spheres, and
(A_rsubset M) is not being identified with the desired métro (U).

## 2. Complete H2 of the external ambient-link intersections

For each external ambient vertex (x), let
[
L_x=operatorname{lk}_M(x)[V(Gamma)].
]
The previous audit checked all 111,990 nonempty prefix/suffix induced
subcomplexes of these 234 two-dimensional complexes and proved connectedness
and (H_1(-;mathbb F_2)=0). The new audit computes (H_2) as well.

### Complete-cap lemma

Each triangle of (L_x) belongs to a unique square-centre fan. Fix a square
centre (c), with cyclic corners (a_0,a_1,a_2,a_3). A 2-chain supported on
the fan triangles
[
(c,a_0,a_1), (c,a_1,a_2), (c,a_2,a_3), (c,a_3,a_0)
]
can have zero boundary along the radial edges (ca_i) only if all four
coefficients are equal. Therefore every 2-cycle is a sum of complete square
fans. The remaining boundary on the four cube edges is precisely the
cubical square boundary.

For any selected vertex set (Ssubseteq V(L_x)), let (mathcal C(S)) be
the square fans whose centre and four corners all belong to (S). Let
[
partial_{square,S}:mathbb F_2^{mathcal C(S)}
   longrightarrow mathbb F_2^{E(Q_6)}
]
send each complete fan to its four-edge cubical boundary. Then
[
H_2(L_x[S];mathbb F_2)
congkerpartial_{square,S},
qquad
eta_2=|mathcal C(S)|-operatorname{rank}partial_{square,S}.
]
The script independently computes the rank of the full simplicial triangle
boundary and checks this cap-kernel formula for every one of the 111,990
prefix/suffix cuts.

### Results

All 111,990 complexes are connected and have (H_1(mathbb F_2)=0).
Their (H_2) need not vanish; the complete distribution is recorded by the
machine-readable report. The maximum ranks by external-vertex type are:

| External vertex type | Maximum local (eta_2) |
|---|---:|
| 3-face centre | 1 |
| 4-face centre | 7 |
| 5-face centre | 31 |
| suspension apex | 101 |

These values are consistent with the 2-skeleta of cube boundaries:
[
1, 7, 31, 111
]
for the complete 3-, 4-, 5-, and 6-cube boundary models. The maximum 101
for proper apex-link prefix/suffix cuts is below the full-republic value
111.

The nonzero (H_2) ranks are **not failures**. They record genuine closed
combinations of square caps and must be retained in any local regular-
neighbourhood model. In particular, replacing the local topology by an
acyclic or ball assumption would be incorrect.

## 3. Reproducibility

- `scripts/audits/q6_ambient_codim2_star_link_intervals.py`
- `scripts/audits/q6_ambient_link_h2_caps.py`
- `tests/test_q6_ambient_codim2_star_link_intervals.py`
- `tests/test_q6_ambient_link_h2_caps.py`
- `.github/workflows/q6-metro-codim2-caps.yml`

## 4. Remaining theorem obligations

Still open:
1. Build one explicit relative subdivision and codimension-zero PL submanifold
   (Usubset M), preserving the tabula vertices and order.
2. Prove that the actual (N_{W_r}U) are regular neighborhoods and PL
   manifolds with boundary, not merely that the ambient star unions pass
   their codimension-two link test.
3. Recognize every higher-codimension link as a PL ball or sphere.
4. Verify the boundary and terminal-link conditions (2)–(3).
5. Compute the actual geometric inclusion maps and certify (5')–(6').

No status upgrade is made to Theorem 9.2.
