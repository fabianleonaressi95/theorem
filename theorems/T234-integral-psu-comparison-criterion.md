# T234 — Q6–PSU integral comparison criterion via mapping cone and wall period

**Status:** CONDITIONAL THEOREM (proved for every supplied finite-free integral chain map); construction of the PSU target and its comparison map remains OPEN.  
**Depends on:** T224, T225, T230, T231, T232, T233.  
**Audit:** \`audits/q6_t234_integral_psu_comparison_criterion.py\`.  
**Tests:** \`tests/test_q6_t234_integral_psu_comparison_criterion.py\`.

## 1. Why this theorem is needed

T224 supplies an explicit finite Q6 two-sheet pushout \(D=D_-\cup_I D_+\), with the equatorial Johnson graph \(I=J(6,3)\) retained as shared 1-cells. T230 supplies an integral relative chain map from the orientation cover into \((D,A_0)\). T233 computes the finite Q6 lattice
\[
L=H_2(D,A_0;\mathbb Z)\cong\mathbb Z^{91}
\]
together with a primitive wall functional \(\alpha_W\), a primitive orientation class \(y\), and
\[
L=\mathbb Zb_0\oplus L_W,\qquad L_W=\ker\alpha_W,\qquad
\alpha_W(b_0)=1,\quad \alpha_W(y)=-30.
\]
The RGS/PSU Cartan proposal defines continuum/discrete geometric variables and a two-sheet involution, but it does not provide a finite-free integral PSU throat chain complex with a relative subcomplex and an integer comparison matrix. The present theorem isolates exactly what can be proved once those missing inputs are supplied.

## 2. Relative chain-map input contract

An admissible comparison consists of:
- finite-rank free abelian chain complexes \(C_*\) and \(P_*\);
- named subcomplexes \(A_*\subset C_*\) and \(Q_*\subset P_*\);
- an integral chain map of pairs \(F:(C_*,A_*)\to(P_*,Q_*)\), represented on relative groups by integer matrices \(F_n\);
- a target wall functional \(\beta\in\operatorname{Hom}(H_2(P,Q;\mathbb Z),\mathbb Z)\), if wall compatibility is claimed.

The chain identities are
\[
\partial^P_nF_n=F_{n-1}\partial^C_n
\quad\text{for every }n,
\]
and the pair condition is \(F(A_n)\subseteq Q_n\). The induced relative map is denoted
\[
F_*:H_2(C,A;\mathbb Z)\to H_2(P,Q;\mathbb Z).
\]
A continuum metric, a Lorentzian coframe/link assignment, the involution \(J_{\rm AT}\), or a floating-point interpolation is not by itself this integral input.

## 3. Theorem A — mapping-cone certificate

Let \(F:C_*\to P_*\) be a chain map between bounded chain complexes of finite-rank free abelian groups. Define
\[
\operatorname{Cone}(F)_n=P_n\oplus C_{n-1},
\qquad
d^{\operatorname{Cone}}_n(p,c)=
(\partial^P_np+F_{n-1}c,-\partial^C_{n-1}c).
\]
Then:

1. \(d^{\operatorname{Cone}}_{n-1}d^{\operatorname{Cone}}_n=0\).
2. There is a natural long exact sequence
\[
\cdots\to H_n(C)\xrightarrow{F_*}H_n(P)
\to H_n(\operatorname{Cone}(F))
\to H_{n-1}(C)\xrightarrow{F_*}H_{n-1}(P)\to\cdots.
\]
3. Consequently there is a short exact sequence
\[
0\to\operatorname{coker}(F_*:H_n(C)\to H_n(P))
\to H_n(\operatorname{Cone}(F))
\to\ker(F_*:H_{n-1}(C)\to H_{n-1}(P))
\to0.
\]
4. \(F\) is a quasi-isomorphism if and only if \(\operatorname{Cone}(F)\) is acyclic.

The same statements apply to relative complexes \(C_*(K,A)\) and \(C_*(P,Q)\) whenever \(F\) is a chain map of pairs.

**Proof.** Applying the cone differential twice gives first component
\[
\partial^P(\partial^Pp+F c)-F(\partial^C c)
=(\partial^P)^2p+(\partial^PF-F\partial^C)c=0,
\]
and second component \((\partial^C)^2c=0\). The cone sits in the degreewise split short exact sequence of complexes
\(0\to P_*\to\operatorname{Cone}(F)_*\to C_{*-1}\to0\).
Its homology long exact sequence is the displayed sequence. Exactness at \(H_n(P)\) and \(H_n(\operatorname{Cone}(F))\) gives the short exact sequence. The last equivalence follows immediately from the long exact sequence. \(\square\)

## 4. Theorem B — wall-period compatibility and the index-30 constraint

Let \(L\) be the T233 lattice, with primitive \(\alpha_W\in L^\vee\), primitive \(y\in L\), and \(\alpha_W(y)=-30\). Let \(M\) be a finite-rank free target homology lattice and let \(f:L\to M\) be the homomorphism induced by an admissible relative integral chain map. Suppose there exists \(\beta\in M^\vee\) such that
\[
f^\vee(\beta)=\beta\circ f=\alpha_W.
\]
Then:

1. \(\beta\) is primitive in \(M^\vee\).
2. \(f(y)\) has target wall period \(\beta(f(y))=-30\).
3. \(f(L_W)\subseteq\ker\beta\), and
\[
f(y)=-30f(b_0)+f(y_W),
\qquad y_W=y+30b_0\in L_W.
\]
4. If, in addition, \(f\) is injective on \(L\), then
\[
[f(L):\mathbb Z f(y)+f(L_W)]=30.
\]

**Proof.** If \(\beta=m\beta'\) for an integer \(|m|>1\), then \(\alpha_W=f^\vee\beta=m f^\vee\beta'\), contradicting primitivity of \(\alpha_W\). Thus \(\beta\) is primitive. The period identity follows by functoriality:
\(\beta(f(y))=\alpha_W(y)=-30\). For \(z\in L_W\), \(\beta(f(z))=\alpha_W(z)=0\), proving the inclusion. Since \(y=-30b_0+y_W\), the decomposition follows. Finally \(L_W\) is the kernel of a primitive functional and \(L=\mathbb Zb_0\oplus L_W\); T233 gives \([L:\mathbb Zy+L_W]=30\). An injective homomorphism preserves the index of a finite-index sublattice in its image, giving the last equality. \(\square\)

**Important:** without injectivity, the index-30 conclusion in the target image is not licensed. Without a target functional \(\beta\) satisfying the pullback identity, even the target period \(-30\) is not defined. The integer 30 is a necessary compatibility datum, not a proof that a PSU throat generator has been found.

## 5. Exact computation protocol once PSU data exist

Given explicit integer boundary matrices and \(F_n\), the next audit must:
1. verify \(\partial^2=0\) in source and target;
2. verify \(\partial^P F=F\partial^C\) and the subcomplex/pair condition;
3. compute integral homology, including torsion, using Smith normal form;
4. compute the induced \(F_*\) in integral homology bases;
5. compute Smith normal forms for \(F_*\), its kernel and cokernel presentations;
6. represent \(\alpha_W,\beta\) in the corresponding dual bases and verify \(F_*^\vee\beta=\alpha_W\) exactly;
7. test injectivity before asserting preservation of the index 30;
8. retain the 90-dimensional kernel \(L_W\) and the 49 mixed Q6 sector as distinct labelled data; no coordinate relabelling may silently collapse either.

The 90-dimensional \(L_W\) is the wall-functional kernel from T233. It is not, without the comparison map, the PSU relative throat lattice. Likewise, the 49 in the Q6 partition \(64=1+7+7+49\) is a combinatorial mixed sector and is not identified here with a homology rank.

## 6. What existing PSU/Q6 work supplies — and does not supply

- T224: an exact Q6 two-sheet relative target and a diagonal-preserving subdivision chain equivalence.
- T230: an exact integral relative chain map from the orientation cover to that Q6 target, with nonzero image class.
- T231–T233: integral coordinates, divisibility, primitive wall functional and explicit unimodular splitting.
- The RGS discrete-Cartan proposal: Lorentz links, edge coframes, face holonomy, transported closure/torsion, Anti-Twin involution and a finite affine tetrahedral boundary identity. These are geometric/algebraic data, not an integral PSU chain complex.
- The PSU two-field Q-ball BVP: a continuum variational field model and numerical stationary branch; it does not define the cellular boundary matrices required above.
- The Kathara–Q6 Gate C map: an integral chain map under a declared coordinate chart, but it collapses all source 2-cells (\(R_2=0\)); it is not a nondegenerate PSU throat comparison.

Thus the missing PSU target is still a genuine construction problem. T234 makes the future comparison falsifiable and gives its exact homological consequences without manufacturing target cells or map entries.

## 7. Classification

- **PROVED (conditional theorem):** mapping-cone differential, long exact sequence, short exact kernel/cokernel sequence and quasi-isomorphism criterion.
- **PROVED (conditional theorem):** pullback wall-functional compatibility forces the target period \(-30\); under injectivity it preserves the index 30 in the image.
- **Q6 lattice input:** the exact values and splitting are inherited from T233; T234 adds conditional consequences only.
- **OPEN:** finite-free integral PSU–Anti-Twin target pair, explicit chain-map matrices, target wall functional, induced map and Smith normal forms.
- **Not claimed:** a physical throat identification, a PSU generator, a continuum Lorentzian solution, or an isomorphism between the 90-dimensional Q6 kernel and a PSU lattice.
