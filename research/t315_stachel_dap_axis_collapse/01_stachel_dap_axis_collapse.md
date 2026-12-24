# T315 — Exact DAP-axis collapse required by the Stachel endpoint data

## Purpose

T312 showed that the common octahedral polyhedron does not identify the two
20-body endpoint configurations. T314 showed that the trace reflection is
not a kinematic branch switch. T315 extracts a further exact necessary
condition from the DAP axis-pair multisets.

## Local DAP graph at the positive x octahedral vertex

Use the four tetrahedral face-normal lines
- A = (+++)
- B = (++-)
- C = (+-+)
- D = (+--).

The endpoint data are

\[
M_O=\{\{A,B\},\{C,D\}\},\qquad
M_T=\{\{B,C\},\{B,C\}\}.
\]

The two M_O edges are disjoint. The M_T multiset is a repeated cross-edge.
A permutation of the four line labels preserves the property that the two
edges are disjoint, so it cannot turn M_O into M_T. The script exhausts all
24 label permutations exactly.

The M_T degree multiset is (2,2,0,0), whereas M_O has degree multiset
(1,1,1,1). Thus this is not a relabelling of the same local DAP graph.

If the endpoint lines B and C are retained, the labelled endpoint map is
\[
A\mapsto C,\quad B\mapsto B,\quad
C\mapsto C,\quad D\mapsto B.
\]
Consequently the A-line from the first M_O DAP must coincide with the
C-line from the second, and the D-line from the second M_O DAP must
coincide with the B-line from the first. These are two cross-DAP axis-line
identifications. This is a necessary endpoint collapse, not a proof that
the required continuous motions of the axes are realizable.

## Panel support planes

The same endpoint data change the panel-plane multiplicity partition from
\[
1+1+1+1+1+1+1+1
\]
to
\[
2+2+2+2.
\]
Thus four pairwise support-plane coincidences are required at the M_T
endpoint. This counts support-plane classes only; it does not assert that
the two triangular panels in each class have identical material frames.

## What this proves and what remains open

- **EXACT_COMBINATORIAL:** no permutation of the four local axis labels
  identifies the two DAP-pair multisets.
- **EXACT_COMBINATORIAL:** the target local incidence requires two
  cross-DAP axis-line identifications for the displayed labelled matching.
- **EXACT_COMBINATORIAL:** eight singleton panel support planes become four
  double support planes, requiring four pairwise support coincidences.
- **OPEN:** whether all required axis and panel coincidences can occur
  simultaneously while the 24 revolute constraints and rigid-body lengths
  remain satisfied.
- **OPEN:** whether a singular configuration admits a continuation from
  one mechanism branch to the other.
- **OPEN:** whether a closed 20-body path and global SU(2) holonomy exist.

The audit is exact finite combinatorics, not a 3-D kinematic proof.

## Reproduction

```sh
python3 scripts/audits/t315_stachel_dap_axis_collapse.py
```

Only the Python standard library is required.
