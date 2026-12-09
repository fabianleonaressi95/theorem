# T223 — A side-preserving two-sheet subdivision of the Q6 throat

**Status:** EXACT FINITE COMBINATORIAL CONSTRUCTION; RELATIVE-CLASS TRANSPORT BY SUBDIVISION  
**Depends on:** [T206-W](T206-w-throat-triad-relative-cohomology.md), [T222](T222-throat-torus-descent-obstruction.md)  
**Audit:** `audits/q6_t223_two_sheet_throat_subdivision.py`  
**Scope:** the Q6 two-skeleton and its latitude-defined PSU/Anti-Twin sides. This is not yet a torus quotient or a continuum geometric period map.

## 1. Why a refinement is needed

T222 proves that the plain opposite-face quotient forgets the side label: every quotient square has source representatives in the lower, upper, and crossing sectors. T223 therefore does not identify those 16 representatives. It keeps the Q6 carrier and refines precisely the crossing squares.

For a vertex (v\in\{0,1\}^6), set (\ell(v)=|v|-3). A square with free axes (i<j) and fixed bits of total weight (m) has corner weights (m,m+1,m+1,m+2). It crosses the throat exactly when (m=2).

## 2. Canonical diagonal cut

For each crossing square, write its corners as (v_{00},v_{10},v_{01},v_{11}), where the subscripts are the two free bits. Their weights are respectively (2,3,3,4). The two weight-three corners are exactly (v_{10}) and (v_{01}). Subdivide along their diagonal:
[
[v_{00},v_{10},v_{01}]_-,
\qquad
[v_{10},v_{11},v_{01}]_+.
]
The first triangle lies entirely in the closed lower sheet (ell\leq0); the second lies entirely in the closed upper sheet (ell\geq0). Their common diagonal is the explicit throat interface. With the displayed orientations, the induced orientations on the common diagonal are opposite, so the diagonal cancels in the boundary of the subdivided square.

No other square is subdivided. This defines a simplicial refinement of each crossing 2-cell, compatible on original edges because the cut introduces only an interior diagonal.

## 3. Exact finite counts

There are 15 choices of free-axis pair and 16 fixed-bit assignments per pair. The fixed-bit weight classification gives:
[
75\text{ lower squares}+75\text{ upper squares}+90\text{ crossing squares}=240.
]
Each of the 90 crossing squares is replaced by one lower and one upper triangle. Thus the refined carrier has:
- 64 original vertices;
- (192+90=282) edges, including 90 throat diagonals;
- (75+75+90+90=330) two-cells (150 unchanged squares and 180 triangles).

The audit checks every square, the corner weights, the side of each resulting triangle, and the opposite orientations on each shared diagonal.

## 4. Relative cohomology under subdivision

Let (K') be this refinement of (K), and let (A') be the induced subdivision of the original relative subcomplex (A=K_-\cup K_0). The subdivision is a subdivision of the **pair** ((K,A)), not a new quotient. The standard subdivision chain equivalence for a CW pair induces
[
H^2(K,A;\mathbb R)\cong H^2(K',A';\mathbb R).
]
Consequently any already-certified source class ([\alpha_W]\in H^2(K,A)) has a unique transported class in the refined pair. This statement is conditional on the source class being nonzero; T223 does not upgrade the disputed/heterogeneous T206-W source evidence into a new rank certificate.

At chain level, the subdivision operator sends an oriented crossing square to the sum of its two oriented triangles, $s([v_{00},v_{10},v_{11},v_{01}])=[v_{00},v_{10},v_{01}]+[v_{10},v_{11},v_{01}]$. The shared diagonal cancels in the boundary, so $\partial s=s\partial$ on each split square. The induced cochain map is $s^*$; it assigns the original square's value to each of the two oriented triangles. This is the subdivision pullback, not an independently chosen flux on each sheet.

## 5. What this construction establishes — and what remains open

**Established exactly:** a canonical side-respecting cut of all 90 crossing squares; 90 lower and 90 upper triangles; a shared equatorial diagonal on every cut square; exact finite cell counts; and the relative-cohomology invariance of subdivision of pairs.

**Not established here:** a map from (K') to (T^6); a nonzero push-forward or transfer to a torus pair; the geometric identification of the 90 diagonals with a smooth (S^2); a period normalization (4\pi r_0^2); or a continuum PSU/Anti-Twin metric.

The construction is therefore a rigorous two-side **refinement**, not yet a completed two-sheet toroidal quotient. The next step is to define a target pair and a chain map that preserves the shared throat interface, then audit its induced map on relative cohomology.

## Verdict

[
\boxed{\text{The Q6 throat can be cut into explicit lower/upper sheets without collapsing its side data.}}
]
