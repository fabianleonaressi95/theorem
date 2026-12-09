# T208 corrective note — primal/dual carrier obstruction

Status: **CORRECTION / OPEN**, based on the merged T209 geometry (merge `77558a7353f238f4e55c1801334a5f6d3f978644`).

## 1. What T209 resolves

T209 supplies two exact orthogonal decompositions of the ambient space,
`R^6 = E_parallel ⊕ E_perp`, with dimensions 3+3 and verified projector
identities. The sector split preserves the full `B3 × B3` action; the
diagonal split preserves the diagonal `B3` action.

This is an ambient decomposition and a finite projected point-cloud
analysis. It does **not** by itself construct a cellulation of the internal
space, a barycentric dual block complex, or a cut-and-project tiling.
The popcount coordinate remains a combinatorial level function, not a
geometric radial coordinate. The 20 weight-three vertices lie on a common
parallel-space sphere of radius `sqrt(3)/2`; no ball/cube window in the
tested perpendicular spaces selects exactly those 20 vertices.

## 2. A rigorous obstruction in the current T208 star ansatz

The current script defines
`star_k : C^k(K) -> C^{6-k}(K)` on the **same primal cubical carrier**.
The primal cell counts are

| k | dim C^k(K) |
|---:|---:|
| 0 | 64 |
| 1 | 192 |
| 2 | 240 |
| 3 | 160 |
| 4 | 60 |
| 5 | 12 |
| 6 | 1 |

Consequently, any composition
`star_{6-k} star_k : C^k(K) -> C^k(K)`
has rank at most `min(dim C^k, dim C^{6-k})`. For k=0,1,2 this upper
bound is respectively 1, 12, 60, strictly below 64, 192, 240.
Thus it is **mathematically impossible** for this same-primal-carrier
composition to equal `±I` in those degrees. This is not a floating-point
tolerance issue and cannot be fixed by tuning the mass matrix.

The k=3 dimensions happen to match (160), but the existing numerical
pairing still fails its involution test. Matching dimensions alone do
not establish a Hodge star.

## 3. Correct target: a genuine dual block carrier

A geometric discrete Hodge operator must map primal k-cochains to
(6-k)-cochains/chains on a **dual carrier** whose (6-k)-cells are indexed
by primal k-cells. In particular, the dual group has dimension
`dim C^k(K)`, not `dim C^{6-k}(K)` of the primal complex.

For the cubical 6-ball, boundary conditions matter. The natural
Poincare–Lefschetz pairing is between absolute cohomology and relative
homology/cohomology at the boundary; it is not an unqualified
self-duality of the absolute primal cochain complex. The implementation
must therefore construct the barycentric dual block decomposition
(or a separately certified dual mesh), identify boundary dual cells,
and state the absolute/relative complexes explicitly.

Only after that construction should we define primal and dual mass
matrices and test the signed double-star identity between the two
carriers. The Hodge star should be an isomorphism between the appropriate
primal and dual spaces, not a forced square matrix on the primal spaces.

## 4. What remains valid in T208

The following results are retained as separate statements, subject to
their existing audit scope:

- `delta^2 = 0` for the cubical cochain complex.
- FEM codifferential adjointness and positivity/symmetry of the reported
  Laplacians, computed from the mass matrices.
- The relative rank calculation for the proposed throat class:
  `dim H^2(K,A)=91`, with the stated nontriviality rank certificate.
- The wall chain is not a relative cycle (reported boundary leakage 120).
- No `V6 -> H^2` coupling is established.

These facts do not imply the existence of a discrete Hodge star or a
Poincare duality theorem for the proposed PSU carrier.

## 5. Corrected verdict

T208's same-primal DEC star is **structurally impossible** in degrees
0, 1, and 2 by rank, and its degree-3 candidate also fails the current
test. The earlier wording that the double-star test was merely a
Whitney-closure obstruction is incomplete: the more immediate defect is
the use of the wrong target carrier.

T209 resolves the ambient 3+3 decomposition but not the dual cellulation.
The next theorem-sized task is therefore:

**T210 — construct and certify the barycentric dual block complex of the
Q6 cubical 6-ball, including its boundary-relative chain maps, then
define a primal/dual Hodge pair and verify the signed double-star identity.**

No Hard Lefschetz, Poincare duality, normalized throat period, or
`V6 -> H^2` conclusion is claimed by this correction.
