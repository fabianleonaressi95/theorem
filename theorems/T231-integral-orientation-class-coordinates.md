# T231 — Integral coordinates of the Q6 orientation-cover class

**Status:** EXACT CERTIFICATE — finite integral chain computation, subject to the T230 and T225 input certificates.  
**Depends on:** T224 (separate PR #1154; subdivision chain equivalence), T225 (separate PR #1156; integral relative homology), T229 (orientation double cover), T230 (PR #1171; integral relative chain map).  
**Audit:** \`audits/q6_t231_integral_orientation_class_coordinates.py\`.
**Tests:** \`tests/test_q6_t231_integral_orientation_class_coordinates.py\`.

## Statement

Let \((D,A_0)\) be the T224 two-sheet relative pair and let
\[
Z=\Phi_*[\widetilde\Sigma]\in C_2(D,A_0;\mathbb Z)
\]
be the T230 image of the T229 orientation fundamental class. Let
\[
S_{\rm rel}:C_*(K,A;\mathbb Z)\longrightarrow C_*(D,A_0;\mathbb Z)
\]
be the T224 subdivision chain equivalence. The audit constructs the inverse on the explicit T230 cycle, obtaining an integral cubical relative 2-cycle
\[
x=S_{\rm rel}^{-1}(Z)\in C_2(K,A;\mathbb Z)\cong\mathbb Z^{165}.
\]
It verifies \(\partial_2x=0\) exactly.

T225 supplies a \(74\times74\) minor of \(\partial_2\) with determinant \(+1\). If \(P\) is its set of pivot columns and \(F\) the complementary 91 columns, then
\[
\ker\partial_2\cong\mathbb Z^{91}
\]
has the canonical pivot-normalized basis whose \(F\)-coordinates are the standard basis. Consequently the 91 entries \(x_F\) are the exact integral coordinates of the orientation class in this basis.

## Inverse subdivision

For an original relative square \(q=[v_{00},v_{10},v_{11},v_{01}]\), the inverse is read from the T224 subdivision rule:
- an upper square maps to itself;
- a crossing square maps to the pair \([v_{00},v_{10},v_{01}]_-+[v_{10},v_{11},v_{01}]_+\);
- lower squares lie in \(A_0\) and are zero in the relative chain group.

The audit checks that the T230 cycle is supported on these subdivision cells, that both coefficients of every crossing-square pair agree, and that reconstruction gives exactly \(Z\). This is an integral chain-level inverse on this cycle, not a claim that the folding map is an inverse on every chain of \(D\).

## Integral kernel coordinates

Write \(\partial_2[R,P]\) for the T225 pivot minor, with \(\det\partial_2[R,P]=1\). For any \(x\in\ker\partial_2\), the pivot coordinates are uniquely determined over \(\mathbb Z\) by its free coordinates:
\[
x_P=-(\partial_2[R,P])^{-1}\partial_2[R,F]x_F.
\]
Thus \(x_F\in\mathbb Z^{91}\) is a complete, exact coordinate vector; no rational row reduction or floating-point rank threshold is used. The audit also verifies the chain equation directly.


## Exact certified coordinates

The audit returns the following 91-vector, in ascending order of the free columns (F={0,ldots,164}\setminus P), where (P) is the T225 pivot-column set:

[
\boxed{x_F=\texttt{[-2, -2, -2, -2, 4, 0, 4, 0, -2, 4, 0, -2, 0, 0, -2, -2, 0, 0, 4, 0, 0, 2, 2, -2, 2, 0, 0, -4, -2, -2, 0, -2, -2, 0, -2, 0, 0, 6, 0, 0, 0, 0, 0, 0, 0, 2, -2, 0, -2, 0, 0, 0, -2, 0, -2, 2, 4, -2, -2, -2, -2, 0, -2, -2, 0, -2, 0, 0, 6, 0, 0, -2, 0, -2, 0, 0, 0, 0, 2, 0, -2, -2, -2, 0, -2, -2, 0, -2, 0, 0, 6]}}
]

The exact pairing with the T206-W crossing-wall indicator is

[
\boxed{\langle\alpha_W,x\rangle=-60.}
]

Additional audit invariants: 151 relative target cells in the T230 support, relative (ell^1)-norm 334, 89 nonzero source-square coefficients, and source (ell^1)-norm 210. The chain reconstruction and both unit tests pass in GitHub Actions.

## Pairing with the T206-W wall indicator

The finite T206-W wall indicator is the 2-cochain equal to one on the 90 crossing squares and zero on the other relative squares. Its evaluation on the pulled-back cycle is
\[
\langle\alpha_W,x\rangle
=\sum_{q\ {\rm crossing}}x_q\in\mathbb Z.
\]
This is an exact integer period of the T230 class against that cochain. It also upgrades the source-side nontriviality of the T206-W wall class from the earlier numerical residual to an exact integral statement: since the relative carrier is two-dimensional, (C^3(K,A;mathbb Z)=0), so (alpha_W) is a cocycle. If it were a coboundary, its evaluation on the cycle (x) would vanish, contradicting (-60). Hence
[
\boxed{[\alpha_W]\ne0\quad\text{in }H^2(K,A;\mathbb Z).}
]
The nonzero pairing proves that the T206-W cohomology class detects the T230 orientation class. It does **not**, by itself, prove equality with a separately named PSU generator or primitivity of either class: that stronger identification requires a complete integral comparison of the relevant lattices and pairings.

## Scope

This theorem concerns the finite integral pair \((D,A_0)\) and its T224 subdivision-equivalent cubical model. It does not assert a smooth throat, a Lorentzian wormhole, a continuum period map, or physical PSU–Anti-Twin dynamics.

The coordinate vector is attached to the finite Q6 two-sheet carrier, not to the plain torus quotient.
