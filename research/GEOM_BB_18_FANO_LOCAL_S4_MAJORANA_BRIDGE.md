# GEOM-BB-18 — Fano local S4 cocycle and the Q6 Majorana bundle

## 1. Purpose

GEOM-BB-17 ruled out a global GL(3,2)-equivariant 3+3 splitting of the Fano augmentation module. T306 supplies the correct alternative: a state-dependent SO(3)-valued cocycle induced from a point stabilizer S4. This dossier computes the stabilizer restriction and couples the two T306 channels to the six Q6 Majoranas without claiming a global Fano action on a fixed three-dimensional subspace.

## 2. Restriction to the point stabilizer

Let G=GL(3,2), and fix p0=e1. Its stabilizer H=Stab_G(p0) is AGL(2,2) ≅ S4, of order 24. The six other Fano points form the six-edge permutation action of S4 on a tetrahedron. Its character on classes (1),(2),(2,2),(3),(4) is (6,2,2,0,0), and decomposes as 1+2+3_std.

The seven-point permutation module has one additional fixed point. Removing the global trivial summand gives
\[
\boxed{V_6|_H \cong \mathbf1\oplus\mathbf2\oplus\mathbf3_{\rm std}.}
\]
This is a 1+2+3 restriction, not a 3+3 splitting. It is local to H and does not contradict the global irreducibility of V6.

## 3. Orientation twist

The natural tetrahedral standard representation U3 has determinant sgn(σ). T306 constructs
\[
\rho(\sigma)=\varepsilon(\sigma)U_3(\sigma),\qquad
\varepsilon(\sigma)=\operatorname{sgn}(\sigma),
\]
so det ρ=+1 and ρ:S4→SO(3) is faithful. In representation notation, ρ=ε⊗3_std.

Thus the local proper-rotation triplet is the orientation-twisted standard triplet, not the 3_std summand itself. The sign line ε is extra orientation data. A chosen oriented binocular/Vesica frame may supply it, but it is not canonically contained in unoriented Fano incidence. This is a twisted local-bundle identification, not an equality of submodules of V6.

## 4. Two induced channels over Q6

T306 chooses a section s(u) with s(u)e1=u and defines
\[
h(g,u)=s(gu)^{-1}g\,s(u)\in H,\qquad c(g,u)=\rho(h(g,u))\in SO(3).
\]
Then
\[
c(g_1g_2,u)=c(g_1,g_2u)c(g_2,u).
\]
The construction extends by c(g,0)=I and is applied independently to Q6=F2^3×F2^3. The two local frames transform as
\[
R_L'=c(g_L,u)R_L,\qquad R_R'=c(g_R,v)R_R.
\]
Independent channels generally have R_L'≠R_R'. Therefore the fixed diagonal complex structure from the earlier SO(3) dossier is not invariant under the full G×G action. The correct object is a family of complex structures transported covariantly by the relative frame.

## 5. Q6 Majorana complex-structure bundle

Write Γ=(γ_L,γ_R), with γ_L=(γ1,γ2,γ3)^T and γ_R=(γ4,γ5,γ6)^T. For Q∈SO(3), define
\[
J_Q=\begin{pmatrix}0&-Q^T\\Q&0\end{pmatrix},\qquad J_Q^2=-I_6,
\quad
a_Q=\frac12(\gamma_L+iQ^T\gamma_R).
\]
For D=diag(R_L,R_R), the relative frame must transform as
\[
Q'=R_R Q R_L^{-1}.
\]
The exact covariance law is
\[
\boxed{D J_QD^{-1}=J_{Q'},\qquad a_{Q'}'=R_La_Q.}
\]
Thus the two local T306 cocycles act on the two Majorana triples while transporting, rather than freezing, the complex structure. When R_L=R_R and Q=I, this reduces to the diagonal SO(3) action already certified in Dossier 23 / PR #2017.

The T306 base/frame channel exchange is an involution. At the oriented Majorana-module level, S(γ_L,γ_R)=(γ_R,-γ_L) satisfies S J_Q S^{-1}=J_{Q^{-1}} and S²=-I. The unsigned swap (γ_L,γ_R)↦(γ_R,γ_L) instead sends J_Q to -J_{Q^{-1}} and reverses the chosen complex orientation. The geometric eye exchange and its oriented Majorana lift must therefore be distinguished.

## 6. Exact audit and epistemic status

The companion audit imports the existing T306 implementation and checks exactly:
- all 24 elements and five conjugacy classes of H≅S4;
- χ(V6|H)=1+χ2+χ(3_std);
- χ(ρ)=sgn·χ(3_std);
- 24 distinct proper rotations;
- J_Q²=-I and D J_QD^{-1}=J_(R_R Q R_L^{-1}) for all 24³ triples;
- preservation of fixed J_I by the common subgroup;
- oriented and unsigned channel-swap identities.

The existing T306 workflow separately checks its cocycle identity on 168²·8=225,792 triples and the two-channel exchange law on 168²·8²=1,806,336 cases.

**PROVED / EXACT_CERTIFICATE:** V6|S4=1+2+3_std; the T306 proper-rotation representation is ε⊗3_std; the relative Majorana complex-structure family is covariant under independent local rotations.

**OPEN:** a canonical geometric map from the restricted Fano module to the two Majorana triples; deriving the orientation line from Vesica/Vieth–Müller geometry; full Lorentz boosts; CSS zero-syndrome preservation; continuum Fano/Singer transport; compatibility with BBGN torsion.

No global GL(3,2)→SO(3) homomorphism, no global 3+3 Fano splitting, and no biological identification of Majorana modes with anatomical eyes is claimed.

## References
- T306, Fano point-stabilizer cocycle and local SO(3) frames, research/T306_FANO_STABILIZER_FRAME_COCYCLE.md.
- J.-P. Serre, Linear Representations of Finite Groups, Springer GTM 42.
- Barbara Ilse Mahler, Bismash Products and Group Algebras, Oxford MSc dissertation (2013), Chapter 9.
- Q6 observer/Majorana bridge, research/Q6_OBSERVER_SO3_MAJORANA_CSS_BRIDGE.md.
