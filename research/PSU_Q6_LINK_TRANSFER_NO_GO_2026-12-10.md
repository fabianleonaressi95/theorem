# PSU–Anti-Twin link dynamics: exact two-sheet theorem and Q6 no-go

**Date:** 10 December 2026  
**Classification:** exact finite-dimensional theorem for a unitary link; conditional physical interpretation.  
**Status:** the two-sheet transfer involution and its evolution are **PROVED**. A scalar \(U(1)\) link acting in one common charge sector cannot induce nontrivial permutations of the 64 Q6 labels; this is an **EXACT_NO_GO** under the stated representation hypothesis. Six physical Q6 involutions remain **OPEN**.

## 1. Why the link must be tested before assigning Q6 flips

A Josephson-type coupling gives a transfer channel between two sheets. It does not, by itself, give six independent transformations inside the 64-dimensional Q6 label space. The correct carrier is the doubled space
\[
\mathcal H_{\mathrm{dbl}}=\mathbb C^2_{\mathrm{sheet}}\otimes
\mathcal H_{Q6},\qquad \dim\mathcal H_{Q6}=64,\quad
\dim\mathcal H_{\mathrm{dbl}}=128.
\]
Let \(U:\mathcal H_{Q6}\to\mathcal H_{Q6}\) be the parallel-transport/link operator. The only analytic assumption in the finite-dimensional theorem is unitarity:
\[
U^\dagger U=UU^\dagger=I_{64}.
\]
In the sheet order \((-,+)\), define
\[
B_U=\begin{pmatrix}0&U^\dagger\\ U&0\end{pmatrix},
\qquad H_{\mathrm{link}}=\kappa B_U,\quad \kappa\in\mathbb R.
\tag{1}
\]
This is the finite-dimensional one-particle block already suggested by the polar-transfer construction, now treated as an operator on the full Q6 carrier rather than as an unspecified symbol.

## 2. Theorem: exact sheet-transfer involution

**Theorem 2.1.** If \(U\) is unitary, then
\[
B_U^\dagger=B_U,\qquad B_U^2=I_{128}.
\tag{2}
\]
Consequently,
\[
e^{-itH_{\mathrm{link}}}
=\cos(\kappa t)I_{128}-i\sin(\kappa t)B_U.
\tag{3}
\]
At the transfer time \(t_*=\pi/(2|\kappa|)\), for \(\kappa\ne0\),
\[
e^{-it_*H_{\mathrm{link}}}=-i\,\operatorname{sgn}(\kappa)B_U.
\tag{4}
\]
Thus a state initially on the minus sheet is transferred with unit probability to the plus sheet, with internal state transported by \(U\) (up to the global phase in (4)).

**Proof.** Hermiticity follows by block adjunction. Direct multiplication gives
\[
B_U^2=\begin{pmatrix}U^\dagger U&0\\0&UU^\dagger\end{pmatrix}
=I_{128}.
\]
The exponential series separates into even and odd powers, yielding (3); substituting \(t_*\) gives (4). QED.

The involution is \(B_U\), not the continuous-time evolution at an arbitrary time. At the transfer time the quantum evolution is \(-iB_U\); its square is \(-I\), a global phase, while its induced action on rays is the sheet-transfer involution.

## 3. Theorem: an Abelian scalar link does not flip Q6 labels

Assume all 64 Q6 basis states carry the same one-dimensional \(U(1)\) charge \(q\). A link holonomy \(e^{i\theta}\in U(1)\) is represented by
\[
U_\theta=\rho_q(e^{i\theta})I_{64}
=e^{iq\theta}I_{64}.
\tag{5}
\]

**Theorem 3.1 (scalar-link no-go).** Under (5), the induced action on the projective Q6 label space is the identity:
\[
[\,U_\theta|v\rangle\,]=[\,|v\rangle\,]
\quad\text{for every Q6 label }v.
\tag{6}
\]
The doubled involution \(B_{U_\theta}\) exchanges the sheet label and leaves the Q6 label unchanged. Hence this single Abelian link cannot induce even one nontrivial permutation of the 64 Q6 labels, and in particular cannot derive six independent, commuting, freely transitive Q6 involutions.

**Proof.** Equation (5) multiplies every Q6 basis vector by the same nonzero phase. It changes no projective ray and no basis label. In the doubled carrier,
\[
B_{U_\theta}|-,v\rangle=e^{iq\theta}|+,v\rangle,\qquad
B_{U_\theta}|+,v\rangle=e^{-iq\theta}|-,v\rangle.
\]
Only the sheet coordinate changes. QED.

The hypothesis “same one-dimensional charge on all labels” is explicit. If different labels carry different \(U(1)\) weights, the link is still diagonal in the charge basis and produces phases, not permutations. A non-Abelian internal representation, non-diagonal intertwiners, or additional dynamical degrees of freedom would be needed to mix labels; their presence must be derived from the PSU model, not assumed.

## 4. What this says about the \(1+7+7+49\) decomposition

Let
\[
\mathcal H_{Q6}=\mathcal H_0\oplus\mathcal H_L
\oplus\mathcal H_U\oplus\mathcal H_M,\qquad
(\dim\mathcal H_0,\dim\mathcal H_L,\dim\mathcal H_U,\dim\mathcal H_M)
=(1,7,7,49).
\tag{7}
\]
For the scalar link (5), each sector projector \(P_\alpha\) obeys
\[
[U_\theta,P_\alpha]=0.
\tag{8}
\]
No sector is deleted, identified, or mixed. In particular, the 49-dimensional mixed sector remains present in full. Equation (8) is a preservation statement, not a derivation of the four sectors from the link.

For a general unitary \(U\), sector preservation is equivalent to \([U,P_\alpha]=0\) for every \(\alpha\). If this fails, the link mixes the declared sectors and the physical origin of that mixing must be justified independently.

## 5. Necessary next theorem for six physical transformations

A genuine derivation of six Q6 transformations requires six source-derived link/holonomy maps \(U_1,\ldots,U_6\) whose induced maps on the 64 physical labels satisfy
\[
s_i^2=1,\qquad [s_i,s_j]=1,\qquad
|\langle s_1,\ldots,s_6\rangle v|=64.
\tag{9}
\]
The last condition is regularity/transitivity, not merely the existence of six matrices. For each pair one must calculate the commutator holonomy
\[
\mathcal K_{ij}=U_iU_jU_i^{-1}U_j^{-1}
\tag{10}
\]
in the relevant associated bundle and then prove that its induced label action is trivial if a flat \((\mathbb Z_2)^6\) action is claimed. Six independent coordinate flips cannot be substituted for this derivation.

A single \(U(1)\) link supplies one relative sheet-transfer channel. It does not supply the six maps in (9). This is a structural obstruction, not a numerical failure.

## 6. Status ledger

| Claim | Status |
|---|---|
| \(B_U\) is Hermitian and involutive for unitary \(U\) | **PROVED** |
| Exact exponential and perfect sheet transfer at \(t_*\) | **PROVED** |
| Common-charge scalar \(U(1)\) link acts trivially on Q6 projective labels | **PROVED** |
| Scalar link preserves all four declared sectors, including dimension 49 | **PROVED** |
| One scalar link derives six internal Q6 involutions | **FALSE under the stated hypothesis** |
| Non-Abelian or multi-channel PSU dynamics derives six regular involutions | **OPEN** |
| Physical identification of the 64 labels with PSU aggregate states | **OPEN** |

## 7. Executable certificate

Run:
\`\`\`bash
python -m pytest -q tests/test_psu_q6_link_transfer_no_go.py
python scripts/audit_psu_q6_link_transfer_no_go.py
\`\`\`
The finite audit checks the block involution, transfer-time evolution, scalar-link label invariance, and preservation of the \(1+7+7+49\) sector dimensions. It is an exact algebraic regression of the displayed finite-dimensional statements; it is not a numerical solution of the PSU field equations.

## References and scope

The two-sheet block is a standard finite-dimensional unitary-coupling construction. The hypercube/Q6 carrier is a Cartesian-product state space; its product structure does not turn a scalar phase into coordinate flips. The present theorem is deliberately narrower: it determines exactly what one Abelian link can and cannot do on the declared carrier. It does not claim that the PSU system is microscopically Abelian or that a non-Abelian completion exists.
