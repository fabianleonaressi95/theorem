# GEOM-NARESSI-06 — Canonical Singer sector from the conic tangent representation

## 1. Question

GEOM-NARESSI-05 found three real two-dimensional irreducible sectors \(W_1,W_2,W_3\) after restricting the seven-point Fano permutation module to the chosen Singer generator. Which one is geometrically selected by the conic action?

With the Singer generator fixed as
\[
M_7=\operatorname{diag}(\zeta,\zeta^2,1),\qquad
\zeta=e^{2\pi i/7},
\]
the tangent representation at the fixed point \(P(0)=[0:0:1]\) selects \(W_1\).

## 2. Tangent action on the conic

The conic is
\[
\mathcal C: X^2+YZ=0,\qquad P(t)=[t:-t^2:1].
\]
The projectivity satisfies
\[
M_7P(t)=P(\zeta t).
\]
In the local coordinate \(t\) at \(P(0)\), its derivative is exactly
\[
dM_7|_{P(0)}:t\longmapsto \zeta t.
\]
As a real two-dimensional representation, multiplication by \(\zeta\) is
\[
R(\theta)=
\begin{pmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{pmatrix},
\qquad \theta=2\pi/7.
\]
At the other fixed point \(P(\infty)\), the local coordinate \(u=1/t\) transforms as \(u\mapsto\zeta^{-1}u\). This is the dual complex character, which is isomorphic to the same real representation.

## 3. Identification with the first Fourier sector

Order the seven Fano points by the Singer orbit \(p_j=S^j e_1\), with indices \(j\in\mathbb Z/7\). The real permutation module has Fourier planes
\[
W_m=\operatorname{span}_{\mathbb R}
\{c_m,s_m\},\quad
(c_m)_j=\cos(m\theta j),\quad
(s_m)_j=\sin(m\theta j).
\]
For the cyclic shift operator \((\sigma f)_j=f_{j-1}\), direct trigonometric identities give
\[
\sigma c_1=\cos\theta\,c_1+\sin\theta\,s_1,
\qquad
\sigma s_1=-\sin\theta\,c_1+\cos\theta\,s_1.
\]
Thus the matrix of the Singer generator on \(W_1\), in the ordered basis \((c_1,s_1)\), is exactly \(R(\theta)\), the tangent matrix at \(P(0)\).

The traces on the three real sectors are
\[
\chi_m(S)=2\cos(2\pi m/7),\quad m=1,2,3.
\]
They are pairwise distinct. Therefore, for the fixed generator and the fixed conic action above, the tangent character selects \(W_1\), not \(W_2\) or \(W_3\). Replacing the generator by its inverse exchanges the complex character \(\zeta\) with \(\zeta^{-1}\), but does not change the underlying real plane.

## 4. What this does and does not identify on B7

The B7 audits establish a numerical gauge equivalence between:
- a C7-orbit-constant rank-two \(SO(2)\) connection on the 14-vertex/21-edge dual graph; and
- the BGTD rank-two connection on that graph.

This is an edgewise graph-connection statement. Since \(SO(2)\) is abelian, the fact that the fitted edge angles are constant on C7 edge orbits does not distinguish the characters \(W_1,W_2,W_3\): any constant fibre rotation commutes with those transports.

GEOM-NARESSI-06 therefore supplies a canonical **candidate representation** for the Cartan stalk: the real tangent representation of the fixed conic point, which is \(W_1\). It does not prove that the BGTD rank-two stalk is the tangent bundle of \(\mathcal C\), nor that its numerical gauge intertwiner preserves this chosen Singer action as a geometric differential.

To prove that stronger claim, one must construct a fibre map
\[
J:W_1\longrightarrow \mathbb R^2_{\mathrm{BGTD}}
\]
and verify both:
1. the group-action identity \(J\rho_{W_1}(S)=\rho_{\mathrm{BGTD}}(S)J\);
2. edgewise transport naturality \(J_{h(e)}U_{W_1}(e)=U_{\mathrm{BGTD}}(e)J_{t(e)}\), with the actual B7 gauge and stalk frames fixed.

The first identity is not implied by the second, and neither follows merely from matching face holonomies.

## 5. Epistemic status

- **PROVED:** the derivative of the conic Singer action at \(P(0)\) is multiplication by \(\zeta\).
- **EXACT_CERTIFICATE:** the real tangent representation is equivalent to \(W_1\); the three sector characters are distinct for the fixed generator.
- **NUMERIC (prior B7 audits):** C7-invariant SO(2) fit and edgewise graph-connection gauge equivalence with BGTD.
- **OPEN:** an actual tangent-to-BGTD stalk map, equivariance of that map, weighted sheaf naturality, and compatibility with the BBGN Majorana/torsion operators.

## 6. Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_06_conic_tangent_sector.py
\`\`\`
The audit verifies the exact conic action, its derivative character, the Fourier-plane shift identities, and pairwise distinct sector traces using symbolic cyclotomic simplification.
