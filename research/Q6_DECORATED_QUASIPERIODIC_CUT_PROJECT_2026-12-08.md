# Q6-decorated 6D-to-3D cut-and-project model

**Date:** 2026-12-08  
**Status:** explicit finite cut-and-project construction; physical interpretation OPEN.

## 1. Aim

Specify a reproducible 6D lattice projection into 3D, with the 64 Q6 hexagrams as finite internal decorations. The goal is to test whether Q6 labels modulate a quasiperiodic model set and its diffraction. This is not a claim that the PSU is a quasicrystal or that an experimental material has been explained.

## 2. Orthogonal 3+3 splitting

Set
\[
c=1/\sqrt3,\qquad s=\sqrt{2/3},\qquad \tan\theta=\sqrt2.
\]
Define
\[
P_\parallel=[cI_3\;sI_3],\qquad P_\perp=[-sI_3\;cI_3].
\]
Then
\[
P_\parallel P_\parallel^T=I_3,\quad
P_\perp P_\perp^T=I_3,\quad
P_\parallel P_\perp^T=0.
\]
For n=(m,r) in Z^3 x Z^3:
\[
x_\parallel=cm+sr,\qquad x_\perp=-sm+cr.
\]
If x_perp=0, then r=sqrt(2)m; irrationality forces m=r=0 for integer vectors. The analogous statement holds for x_parallel=0. This is an incommensurate 3+3 splitting.

**Important:** this is a product-type irrational projection, not the canonical icosahedral projection and not the golden-ratio module.

## 3. Q6 internal decoration

For each hexagram v in {0,...,63}, define
\[
q(v)=\left(Q_{\rm tot}(v)/6,\;Q_\Delta(v)/6,\;Q_\times(v)/9\right)\in[-1,1]^3.
\]
These are structural labels, not calibrated electric charges. For coupling lambda >= 0:
\[
y(n,v)=P_\perp n+\lambda q(v).
\]
With the centered cubic window W=[-w,w]^3, accept (n,v) iff
\[
\boxed{P_\perp n+\lambda q(v)\in W.}
\]
The physical position is x(n)=P_parallel n. Multiple accepted labels may decorate the same projected position.

## 4. Finite patch and structure factor

The implementation enumerates n in [-R,R]^6 intersect Z^6. This is a finite truncation with boundary effects, not a proof about the infinite model set.

For accepted positions x_j and optional label weights a_j:
\[
\boxed{S(k)=\frac1N\left|\sum_{j=1}^N a_j e^{-ik\cdot x_j}\right|^2.}
\]
Compare lambda=0 with lambda>0 using identical cutoffs and wavevector grids. Increase R and report peak-location and intensity convergence; a single finite cloud cannot establish quasiperiodic Bragg order.

## 5. Mathematical scope

- Orthogonality of the projection matrices: EXACT.
- Irrationality of slope sqrt(2): EXACT.
- 64 Q6 decoration vectors relative to declared observables: EXACT.
- Finite-window selection rule: DEFINITION.
- Finite patch and structure-factor implementation: IMPLEMENTED; CI validation pending.
- Pure-point diffraction for an infinite regular model set: CONDITIONAL on the full cut-and-project hypotheses, a relatively compact window with nonempty interior and boundary of measure zero, and lattice-density assumptions.
- Icosahedral symmetry, golden-ratio scaling, physical charge, ZPE, gravitational effects and PSU/Anti-Twin spacetime interpretation: NOT ESTABLISHED.

## 6. Falsifiable numerical programme

For increasing cutoffs R:
1. compute accepted-point counts and density estimates;
2. calculate S(k) on a fixed reciprocal-space grid;
3. compare lambda=0 and lambda>0;
4. compute label correlations and sector-resolved structure factors;
5. test whether candidate peaks stabilize as R increases rather than tracking finite-boundary artifacts.

A quasiperiodic signature requires stable non-periodic long-range order and a reproducible diffraction pattern. Visual irregularity alone is insufficient.

## 7. Implementation

- src/q6_quasiperiodic_cut_project.py: projection matrices, Q6 decorations, finite-patch enumerator, structure factor and audit.
- tests/test_q6_quasiperiodic_cut_project.py: algebraic, shape, determinism and observable tests.

Run: pytest -q tests/test_q6_quasiperiodic_cut_project.py

## 8. Epistemic register

| Statement | Status |
|---|---|
| Orthogonal 3+3 projection matrices | EXACT |
| Irrational slope tan(theta)=sqrt(2) | EXACT |
| 64 Q6 decoration vectors | EXACT |
| Finite-window selection rule | DEFINITION |
| Finite patch and structure-factor implementation | IMPLEMENTED; tests pending CI |
| Infinite regular model-set diffraction properties | CONDITIONAL |
| Canonical icosahedral symmetry / golden-ratio module | NOT CLAIMED |
| Physical charge, ZPE, PSU wormhole interpretation | OPEN |

**Bottom line:** this adds a testable Q6-decorated quasiperiodic model-set candidate. A numerical convergence study is the next decisive test; an icosahedral projection, if pursued, must be built separately.
