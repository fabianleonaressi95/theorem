# Continuum Borel selector on the Q6 square 2-skeleton

**Date:** 2026-11-30  
**PR:** #645  
**Status:** CLASSICAL / PROVED for the finite Klein-four action on the compact geometric Q6 2-skeleton; refinement compatibility is exactly audited at levels n=1,2,4,8. This is not a selector theorem for the 188D RGS carrier, full D4, E0, or an unspecified physical continuum.

## 1. The actual continuum carrier

Let K be the square 2-skeleton of the six-cube:
[
K=igcup_{substack{Isubset{1,ldots,6}\|I|=2}}
 igcup_{epsilonin{0,1}^{I^c}}
{xin[0,1]^6:x_j=epsilon_j	ext{ for }j
otin I}.
]
Equivalently, x belongs to K exactly when at most two of its six coordinates are strictly between 0 and 1. Let X=|K| with its subspace topology. It is a compact metrizable polyhedron, but it is singular/non-manifold: five square faces meet along each original Q6 edge.

This is the geometric realization already used by the repository's square-grid refinement scaffold. At level n, every original square is subdivided into n^2 squares with globally identified shared vertices. The refinement is a subdivision of the same underlying polyhedron, not a claim that the singular carrier becomes a manifold.

## 2. The stored Anti-Twin and antipodal action extends to X

Define
[
	au(x_1,ldots,x_6)=(x_1,x_2,x_3,1-x_4,1-x_5,1-x_6),
qquad
a(x)=mathbf1-x.
]
These are commuting affine involutions. Their product flips the first three coordinates. They generate
[
H={1,	au,a,	au a}congmathbb Z_2	imesmathbb Z_2.
]
Each map permutes coordinate square faces, so restricts to a PL homeomorphism of X. The action is free: a fixed point of any nonidentity element must have three (for 	au or 	au a) or six (for a) coordinates equal to 1/2. Such a point has at least three interior coordinates and therefore cannot lie in K.

Consequently every H-orbit in X has exactly four points. This extends the stored 64-state action to the entire geometric 2-skeleton, rather than merely repeating the vertex calculation.

## 3. Explicit complete Borel invariant and selector

Order [0,1]^6 lexicographically. For x in X define
[
r_H(x)=min_{m lex}{x,	au x,ax,	au ax}.
]
Because the orbit is finite and each orbit point depends continuously on x, the finite lexicographic minimum is a Borel map. It satisfies
[
r_H(x)in Hx,qquad xHyRightarrow r_H(x)=r_H(y),
qquad r_H(r_H(x))=r_H(x).
]
Its range is a Borel transversal.

A complete invariant is the lexicographically sorted orbit tuple
[
c_H(x)=operatorname{sort}_{m lex}(x,	au x,ax,	au ax)in X^4.
]
It is Borel and
[
c_H(x)=c_H(y)iff Hx=Hyiff xHy.
]
Thus the orbit relation on X is smooth. This is an explicit construction, not an appeal to amenability or an arbitrary choice of representatives. Continuity of r_H is **not** claimed; lexicographic tie-breaking is only asserted to be Borel.

## 4. Compatibility with the stored refinement sequence

At subdivision level n, vertices are six-tuples p in {0,...,n}^6 with at most two coordinates strictly between 0 and n. The induced action is
[
pmapsto(p_1,p_2,p_3,n-p_4,n-p_5,n-p_6),quad
pmapsto(n-p_1,ldots,n-p_6),
]
and their composition. It preserves the vertex, edge and square-face sets and hence the subdivided cellular carrier. The same affine maps act on each square at every level, so the action is compatible with the identity identifications of the subdivisions with X.

The audit checks levels n=1,2,4,8:
- all three nonidentity transformations preserve every cell set;
- the Klein-four relations hold;
- all vertex orbits have size four;
- the lexicographic selector is orbit-constant and idempotent;
- the number of vertex orbits is one quarter of the vertex count.

The finite checks are reproducibility checks for the refinement implementation. The continuum Borel-selector theorem above follows from the explicit finite-group action on X, not by extrapolating finite tests.

## 5. Relation to RGS and the exact boundary

This result closes one precise part of the Q6/RGS programme:
- the Anti-Twin/antipodal symmetry acts on the actual geometric Q6 square 2-skeleton;
- it acts compatibly on all square-grid FEEC refinement levels;
- its continuum orbit relation on that carrier is smooth and has an explicit Borel complete invariant.

It does **not** yet construct an action on the archived 188D RGS tangent carrier or prove that the RGS operators K0, Z_A, Z_S intertwine this PL action. The existing RGS grading audit reports that K0 mixes the two Z_S grading sectors; it must not be silently promoted to an H-equivariant RGS action. A separate intertwiner/basis-provenance theorem is required for that extension.

It also does not settle:
- the full D4 orbit relation;
- the E0 finite-flip action on Cantor space (which remains non-smooth);
- Banach–Tarski or Vitali;
- Mosco/resolvent/spectral convergence of the singular FEEC sequence;
- a smooth-manifold or Lorentzian spacetime limit.

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| X is a compact metrizable square 2-skeleton | CLASSICAL / PROVED |
| H acts by PL homeomorphisms on X | PROVED from coordinate-face preservation |
| H action is free, all orbits have four points | PROVED from the at-most-two-interior-coordinate condition |
| r_H is a Borel orbit selector | PROVED |
| c_H is a complete Borel invariant | PROVED |
| Refinement cell-set preservation at n=1,2,4,8 | EXACT FINITE AUDIT |
| Extension to the 188D RGS carrier | OPEN |
| FEEC continuum convergence | OPEN |
| Full D4 selector / E0 selector | NOT CLAIMED |

## 7. Reproduction

```bash
python -m unittest tests.test_q6_continuum_borel_selector -v
python audits/q6_continuum_borel_selector.py
```

The audit imports the repository's existing `build_q6_two_skeleton_refinement`; it does not create a replacement Q6 complex.


## 8. Transfer boundary to the RGS embedding

The abstract Q6 Klein-four action does not transfer wholesale to the recovered RGS 64-point embedding in R^3. The RGS coordinate inversion is XOR 7, whereas the abstract graph antipode is XOR 63. The geometric tangent audit in `research/Q6_RGS_KLEIN_FOUR_TANGENT_LIFT_OBSTRUCTION_2026-11-30.md` shows that XOR 7 has the spatial lift T=-I_3, while XOR 63 and the product XOR 56 have no orthogonal spatial lift for this seed. Thus the Anti-Twin C2 subgroup has a basis-aware 188D tangent intertwiner; the full Klein-four geometric lift is obstructed for this embedding. This does not invalidate the Borel selector on the abstract Q6 square 2-skeleton.
