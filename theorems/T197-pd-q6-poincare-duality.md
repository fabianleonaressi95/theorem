# T197-PD — Discrete Poincaré duality audit on Q6

**Status:** audit complete (`scripts/audit_q6_poincare_duality.py`
→ `audits/Q6_POINCARE_DUALITY.json`). Answers the question left
open by T197: does the carrier admit Poincaré duality, and if
not, which complex does?

## 0. The answer to "abstract complex or 3D realization?"

Neither, as it stands.  The audit shows exactly which object has
PD and which does not:

| complex | closed pseudomanifold? | PD? |
|---|---|---|
| 2-skeleton (our carrier: 64+192+240) | **no** — every edge in **5** squares | **impossible** |
| full 6-cube I⁶ | manifold *with boundary* | only relative (Lefschetz) |
| boundary ∂I⁶ ≃ S⁵ | **yes** — every ridge in exactly **2** facets | **yes** |

## A. Why the 2-skeleton cannot have PD

Every edge of Q6 lies in exactly **5** square faces (a free axis
plus one of the 5 remaining axes).  A closed surface needs each
edge in exactly 2 faces.  The carrier is a 5-sheeted branching
structure along every edge — topologically it is a "thick"
2-dimensional object, not a surface.  Absolute PD is not merely
unproven: it is **structurally impossible**.

## B. The boundary ∂I⁶ IS a closed orientable 5-manifold

The boundary complex (all 728 proper faces, top cells = the 12
pentacubes... five-cubes) passes every test:

- **Closed pseudomanifold**: every 4-face (ridge) is incident to
  exactly **2** five-faces (facets).  Each facet has 10 ridges.
- **Orientable**: ker d₅ has dimension 1 — the fundamental class
  exists.
- **Betti**: b = (1,0,0,0,0,1) — exactly S⁵.
- **PD**: H⁰ × H⁵ → ℤ nondegenerate (the only nonzero pairing).

So PD holds — but on S⁵, whose cohomology is trivial.  The
interesting cohomology of the program does NOT live here.

## C. Relative (Lefschetz) duality on (I⁶, ∂I⁶)

Relative cochains = interior cells only = the single 6-cell:
H⁶(I⁶,∂I⁶) = ℤ ≅ H₀(I⁶) = ℤ, all other groups zero.  Exact but
degenerate — the solid cube has no bulk topology.

## D. Where the b₂ = 111 actually lives

The chain of equalities:

    b₂(2-skeleton) = 240 − rank d₂ = 111
    rank d₃         = 111   (the 160 three-cells)

The 3-cells kill **exactly** the 111 independent 2-cycles of the
skeleton.  The discrete curvature 2-form of T190 represents a
class in H²(skeleton) that is pure "bulk" cohomology — it has no
PD partner inside the complex, and it is annihilated precisely
when the missing dimension is filled in.

## E. The C²×C⁴ incidence pairing

Each square lies in exactly 6 four-faces; the 240×60 incidence
matrix has **full rank 60**.  This is a combinatorial duality of
*inclusion*, not of cohomology — H⁴ of the full complex is 0, so
it cannot serve as PD.  Documented as an approximate-duality
diagnostic only.

## Consequence for the Kirchhoff–Maxwell program

The user's instinct was right: we cannot build EM on the
2-skeleton and expect Hodge/PD structure.  The options are now
precise:

1. **Work on ∂I⁶ ≅ S⁵** — PD holds, but the carrier becomes the
   12 five-cubes (728 cells), a different object with trivial
   cohomology.  The rep×sign structure would need re-embedding.
2. **Work on the pair (I⁶, ∂I⁶)** — Lefschetz duality, but the
   relative complex is one cell: no room for EM dynamics.
3. **Thicken the 2-skeleton** into a genuine closed pseudomanifold
   (e.g., a surface-like complex where each edge has valence 2 in
   the face poset) — this is a *new construction*, not a property
   of Q6.
4. **Accept the 2-skeleton as a "bulk with branching"** and use
   the Hodge decomposition (which DOES hold: ker/im/ℋ splitting is
   valid on any cochain complex) without PD — Maxwell's
equations need D²=0 and a Hodge star, not PD per se.

Option 4 is the least invasive: the combinatorial Hodge Laplacians
are well-defined on the skeleton (T197), cohomology is honest
(b₂=111), and the missing PD only blocks *duality-based* arguments
(e.g., identifying primal and dual fields), not the field
equations themselves.
