# RGS–IDEAL: exact antipodal involution audit on Q6

**Status:** exact finite combinatorial result. Physical PSU–Anti-Twin interpretation remains conditional.

## 1. Canonical involution

Use the six-bit complement
\[
J(v_1,\ldots,v_6)=(1-v_1,\ldots,1-v_6),
\qquad J(v)=v\oplus 63.
\]
This is not an inferred fit: it is the antipodal map of the binary 6-cube.

For every vertex,
\[
J^2(v)=v,\qquad J(v)\ne v.
\]
Therefore the 64 vertices split into exactly 32 two-element orbits
\[
[v]=\{v,J(v)\}.
\]

## 2. Graph automorphism and edge-ideal invariance

Hamming distance is invariant under simultaneous bit complementation:
\[
d_H(J(u),J(v))=d_H(u,v).
\]
Consequently
\[
\{u,v\}\in E(Q_6)\iff\{J(u),J(v)\}\in E(Q_6).
\]
The induced polynomial-ring automorphism
\[
\alpha_J(x_v)=x_{J(v)}
\]
therefore preserves the edge ideal:
\[
\alpha_J(I_{Q_6})=I_{Q_6}.
\]
This is an exact algebraic symmetry of the canonical Stanley–Reisner presentation.

## 3. Exact relation to the selected six-state D6 orbit

For the ordered orbit
\[
\mathcal O=(000111,001110,011100,111000,110001,100011),
\]
direct bit complementation gives
\[
J(v_k)=v_{k+3\pmod 6}.
\]
Thus on this six-dimensional permutation representation, the antipodal involution is exactly the half-turn \(r^3\). Under the established two-sheet/three-mode intertwiner it is
\[
J|_{\mathcal O}\cong \sigma_x\otimes I_3.
\]
This statement is exact on the specified six-state orbit. It does **not** imply that this six-state span is invariant under the full Q6 hypercube adjacency or Laplacian.

## 4. Important algebraic distinction: quotient versus sector decomposition

The orbit-identification ideal
\[
J_J=(x_v-x_{J(v)}:v\in V)
\]
is a valid ideal, but the quotient by it identifies antipodal variables. It therefore **collapses** the two labels rather than retaining two independent sectors.

To retain the distinction, use the involution as an operator on a module/algebra and form its eigenspace projectors:
\[
P_\pm=\frac12(1\pm\alpha_J).
\]
For a characteristic-zero coefficient field (or, more generally, characteristic not equal to 2), these are complementary idempotents:
\[
P_\pm^2=P_\pm,\quad P_+P_-=0,\quad P_++P_-=1.
\]
They split the underlying vector space into even and odd eigenspaces. In general these eigenspaces are **not ideals** of the polynomial ring: the product of two odd elements is even. They are naturally modules/subspaces, and the even part is a subalgebra.

This corrects a tempting but incorrect shortcut: the physical two-sheet decomposition should not be identified with the quotient \(R/J_J\) without explaining the information loss.

## 5. Reproducible audit

Run:
\[
\texttt{python -m pytest tests/test\_rgs\_ideal\_q6\_antipodal.py -q}
\]
or:
\[
\texttt{python audits/rgs\_ideal\_q6\_antipodal.py}
\]

The audit checks:
- 64 vertices, 192 edges, degree six;
- involution, absence of fixed points and 32 antipodal pairs;
- preservation of the edge set, hence of all edge-ideal generators;
- equality of the antipodal map with the half-turn on the declared six-state orbit.

## 6. What this proves and what remains open

**Proved by the finite construction:** the complement map is a fixed-point-free graph automorphism of Q6; it preserves \(I_{Q_6}\); its restriction to the specified D6 orbit is the sheet-exchange half-turn; the associated even/odd projectors are well-defined over characteristic not two.

**Not proved:** that this involution is the unique or dynamically selected PSU–Anti-Twin map; that the two eigenspaces are physical sheets; that it intertwines the full cochain/Hodge–Dirac system; or that a continuum gauge or Lorentzian interpretation follows.

The next operator-level gate is to construct the induced action on vertices, edges and square faces with orientation signs, then test
\[
J_k B_k = B_k J_{k+1}
\]
for the chosen chain convention and verify commutation with the resulting Hodge Laplacians. Only after this exact finite test should a physical interpretation be considered.
