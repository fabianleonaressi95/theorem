# T324 — Lift the tetrahedral branch M_T into the frozen M_O linkage variety

## Objective

T323 froze the 24 body-local revolute incidences at one M_O pose and defined
one nonlinear configuration variety
\[
F^{-1}(0)\subset SE(3)^{20}.
\]
The next question is whether Stachel's separate tetrahedral construction
\(M_T\) is a family for that **same fixed body-local mechanism**, rather
than merely a second drawing with similar dimensions.

## Exact incidence-graph result

The eight M_T panels are indexed by four tetrahedral faces and two panel
sheets (plus/minus). The twelve DAPs connect pairs of panels at the twelve
shared edge-fraction points. T324 reconstructs this graph combinatorially
and exhaustively checks all \(8!\) vertex bijections against the cube graph
\(Q_3\).

Result: the M_T panel–DAP incidence graph is isomorphic to the M_O cube
graph. There are exactly 48 graph isomorphisms, the automorphism count of
\(Q_3\). The script records one explicit isomorphism and maps all twelve
DAPs through it.

## Lifting body-local frames

At M_O reference parameter \(t=1/2\), T323 provides the frozen local data:
- each panel has three hinge points forming a unit equilateral triangle,
  with all three revolute axes parallel to its panel normal;
- each DAP has two intersecting hinge axes with the fixed acute line angle
  \(\arccos(1/3)\).

For each sampled M_T configuration, T324:
1. maps the eight M_T panel bodies to M_O panel labels using the exact graph
   isomorphism;
2. maps each of the twelve M_T DAPs to the corresponding M_O cube edge;
3. uses proper Kabsch rotations to identify the three labelled panel hinge
   points and their unoriented axis lines with the frozen panel-local data;
4. aligns each DAP's two axis lines with its frozen local pair;
5. transforms the M_T world poses into the frozen M_O local frames and
   evaluates the same 120 scalar nonlinear constraints from T323.

The five samples are \(r=0.05,0.125,1/3,0.375,0.49\).

## Numerical result

CI run 51369313889 passed. Across the five M_T samples:
- maximum nonlinear constraint residual: 3.45e-16;
- maximum local-frame alignment residual: 4.46e-16;
- scale-relative finite-difference Jacobian rank: 113 at every sample
  (nullity 7).

A central-difference tangent at r=0.25 has norm 7.2538 after quotienting
global SE(3), with relative constraint residual 2.67e-8. This independently
exhibits the non-rigid tangent direction on M_T. The scale-relative rank
threshold is used because a machine-epsilon-only cutoff promoted numerical
roundoff singular values to spurious rank.

## What a successful audit establishes

The sampled M_T poses, after body relabelling and proper local-frame changes,
satisfy the **same fixed nonlinear \(SE(3)^{20}\) constraint system** as
M_O. Combined with the exact M_T parameterization and the exact M_O
certificate, this gives two explicit finite-motion families in one abstract
linkage configuration variety, with one internal infinitesimal motion along
each sampled branch.

## What it does not establish

- It does not show that the two families lie in the same connected component.
- It does not construct a continuous path between them.
- It does not remove the exact endpoint mismatch in panel-plane multiplicities
  and DAP axis-pair incidence.
- It does not prove a singular branch switch, collision-free motion, or
  physical actuation.

**Epistemic status:** EXACT_COMBINATORIAL_GRAPH_ISOMORPHISM;
NUMERIC_LOCAL_FRAME_LIFT_AND_CONSTRAINT_RESIDUALS;
GLOBAL_COMPONENT_CONNECTIVITY_OPEN.

Run:
```sh
python scripts/audits/t324_mt_frozen_variety_lift.py
```
