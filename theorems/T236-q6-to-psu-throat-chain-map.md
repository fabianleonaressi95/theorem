# T236 — Exact Q6 wall-period chain map into the cellular PSU throat

**Status:** EXACT_CERTIFICATE for the rank-one wall-period map; faithful equatorial-interface extension remains OPEN.  
**Dependencies:** [T225](T225-integral-relative-homology-two-sheet.md); [T231](T231-integral-orientation-class-coordinates.md); [T232](T232-orientation-class-divisibility.md); [T233](T233-integral-orthogonal-splitting.md); [T234](T234-integral-psu-comparison-criterion.md); [T235](T235-cellular-psu-throat-target.md).  
**Audit:** \`audits/q6_t236_q6_to_psu_throat_chain_map.py\`.  
**Tests:** \`tests/test_q6_t236_q6_to_psu_throat_chain_map.py\`.

## 1. Chain-level construction

Let \(C_*(K,A;\mathbb Z)\) be the canonical cubical relative chain complex used in T225, with
\[
(C_0,C_1,C_2)=(\mathbb Z^{22},\mathbb Z^{96},\mathbb Z^{165}).
\]
Let \(P_*=C_*(K_{\rm PSU};\mathbb Z)\) be the T235 cellular throat collar, with
\[
(\operatorname{rank}P_0,\ldots,\operatorname{rank}P_4)=(6,19,22,11,2).
\]
Let \(z_T=f_T\otimes v_0\otimes t_0\in P_2\) be the canonical torus throat 2-cell.

T231's exact subdivision record assigns to every source relative square one of two types: upper-square or crossing-square. Define the integral 2-cochain
\[
\alpha_{\rm chain}(q)=
\begin{cases}
1,&q\text{ is a crossing-square},\\
0,&q\text{ is an upper-square}.
\end{cases}
\]
This is the chain-level representative of the T206-W wall functional used by T232: its evaluations on the complete T225 free \(H_2\)-basis are exactly the 91 integers in T232's \`cohomology_dual_coordinates\`.

Define
\[
F_0:\mathbb Z^{22}\to\mathbb Z^6,\quad F_0=0,
\qquad
F_1:\mathbb Z^{96}\to\mathbb Z^{19},\quad F_1=0,
\]
and
\[
F_2(q)=\alpha_{\rm chain}(q)\,z_T.
\]
In matrix form \(F_2=z_T\alpha_{\rm chain}\), a \(22\times165\) integer matrix with one possibly nonzero row. Since \(\partial z_T=0\) and \(F_1=F_0=0\),
\[
\partial^P_1F_1=F_0\partial^C_1,\qquad
\partial^P_2F_2=F_1\partial^C_2.
\]
Thus \(F:C_*(K,A)\to C_*(K_{\rm PSU})\) is an integral chain map. T224 identifies \((K,A)\) with the subdivided two-sheet pair \((D,A_0)\) by a chain-homotopy equivalence, so the induced homology map is the corresponding Q6 relative-homology comparison. This audit does not claim that the degree-1 map is a nonzero realization of each subdivided equatorial diagonal. It is supported in the shared throat 2-cell.

## 2. Induced homology map and exact Smith data

T225 gives \(H_2(D,A_0;\mathbb Z)\cong\mathbb Z^{91}\). Evaluating \(F_2\) on the T225 free kernel basis gives
\[
F_*=\alpha_W:\mathbb Z^{91}\longrightarrow\mathbb Z.
\]
T232 certifies that the coordinate gcd of \(\alpha_W\) is exactly one. Therefore the Smith normal form of this \(1\times91\) map has its sole nonzero invariant equal to \(1\):
\[
\operatorname{SNF}(F_*)=(1).
\]
Consequently
\[
\ker F_*=\ker\alpha_W=L_W\cong\mathbb Z^{90},
\qquad
\operatorname{coker}F_*=0.
\]
The kernel is saturated. The audit constructs the same explicit unimodular split basis as T233; its determinant is \(\pm1\), so the kernel statement is integral, not merely rational.

For the primitive orientation class \(y\) from T232–T233,
\[
F_*(y)=\alpha_W(y)=-30.
\]
Since \(F_*\) is surjective, the image of the orientation class generates \(30\mathbb Z\subset\mathbb Z\), and hence
\[
[\mathbb Z:F_*(\mathbb Zy)]=30.
\]
This is the target-image version of the T233 index-30 datum. It is not inferred from injectivity (the map has rank-one target and a rank-90 kernel).

## 3. Exact limitation: the map collapses interface 1-chains

The constructed chain map sends every source relative 1-chain to zero:
\[
F_1=0.
\]
In particular, it cannot realize the 90 shared equatorial diagonals as nonzero target 1-chains. The map is supported on the throat 2-cell and realizes the wall period exactly, but it does **not** give a faithful or nondegenerate map of the equatorial interface graph.

This is not hidden in the certificate. It identifies the next construction problem precisely: enlarge the target 1-skeleton (and, if necessary, its 2-cells) so that a nonzero interface map can be defined while preserving the source square-boundary relations and the same induced wall functional. A proposed interface assignment must satisfy
\[
F_1\partial^C_2=0
\]
exactly; assigning edge labels without this cocycle constraint is invalid.

The map is therefore an exact rank-one wall-period comparison, not yet the full PSU geometric gluing map.

## 4. Classification

- **EXACT_CERTIFICATE:** explicit integer chain-map matrices \(F_0,F_1,F_2\) and exact chain-map identities.
- **EXACT_CERTIFICATE:** induced map \(\mathbb Z^{91}\to\mathbb Z\), SNF invariant \(1\), saturated kernel rank \(90\), zero cokernel.
- **EXACT_CERTIFICATE:** the primitive orientation class maps to \(-30\) times the primitive throat torus generator; the resulting target index is \(30\).
- **OPEN:** faithful nonzero map on the 90 equatorial interface diagonals, higher-cell geometric refinement, Cartan coframe/connection, Lorentzian action and physical wormhole solution.
- **Not claimed:** injectivity of \(F_*\), preservation of all Q6 interface geometry, or a continuum physical PSU throat.
