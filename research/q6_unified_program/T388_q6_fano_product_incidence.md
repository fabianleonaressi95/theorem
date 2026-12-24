# T388 — Q6 as a Fano-decorated product incidence space

**Status:** `EXACT_CERTIFICATE` for the finite combinatorial and rational-linear construction. This does not yet define a Q6 edge connection or Cartan curvature.

## 1. Two Fano planes inside the Q6 state set

Write
\[
Q_6=\mathbb F_2^3\times\mathbb F_2^3.
\]
The seven nonzero vectors of \(\mathbb F_2^3\) are the Fano points, and the Fano lines are
\[
L(a,b)=\{a,b,a+b\},\qquad a,b\ne0,\ a\ne b.
\]
The 64 states split exactly as
\[
1+7+7+49:
\]
\[
\{(0,0)\}\sqcup(P\times\{0\})\sqcup(\{0\}\times P)\sqcup(P\times P),
\quad P=\mathbb F_2^3\setminus\{0\}.
\]
Thus the two axis sectors are two canonical Fano point sets, and the mixed sector is their Cartesian product.

## 2. A Fano-decorated triple system on all nonzero sectors

Decorate Q6 with these triples:
- left-axis triples \(L\times\{0\}\), one for each of the 7 Fano lines;
- right-axis triples \(\{0\}\times L\), one for each of the 7 Fano lines;
- mixed rows \(L\times\{b\}\), for every Fano line \(L\) and \(b\in P\);
- mixed columns \(\{a\}\times L\), for every \(a\in P\) and Fano line \(L\).

The counts are
\[
7+7+49+49=112\quad\text{triples},
\qquad 112\cdot3=336\quad\text{incidence flags}.
\]
Every left/right axis state belongs to 3 triples, every mixed state belongs to 6 triples (3 row and 3 column), and the origin belongs to none.

This is a precise product-incidence structure, not an assertion that the 49 mixed states are themselves one Fano plane.

## 3. Canonical 120-degree equilibrium plane

For any Fano line \(L=\{p_1,p_2,p_3\}\), take
\[
W_L=\{(x_1,x_2,x_3)\in\mathbb R^3:x_1+x_2+x_3=0\}.
\]
Its three canonical point vectors are
\[
u_i=e_i-\frac13(1,1,1).
\]
Exactly,
\[
u_1+u_2+u_3=0,\quad
\langle u_i,u_i\rangle=\frac23,\quad
\langle u_i,u_j\rangle=-\frac13\ (i\ne j).
\]
Therefore
\[
\cos\angle(u_i,u_j)=-\frac12,
\qquad \angle(u_i,u_j)=120^\circ.
\]
This realizes the same local balanced-triple geometry as vesica/trifase/equal-tension Plateau, but now intrinsically on every Fano line. It uses rational coordinates and does not require choosing an orientation or a cyclic phase ordering.

## 4. Equivariance

The 168 invertible linear maps of \(\mathbb F_2^3\), i.e. \(GL(3,2)\), preserve the Fano line set. They act on each \(W_L\) by the induced permutation of the three coordinates, preserving the inner product and sending \(u_p\) to \(u_{g(p)}\).

The product group
\[
GL(3,2)\times GL(3,2),\qquad |G|=168^2=28224,
\]
acts on \((a,b)\) factorwise and preserves the 1+7+7+49 sectors and all 112 decorated triples. This gives a genuinely equivariant Fano/120-degree structure on the Q6 state set.

## 5. Complement / Anti-Twin is a separate symmetry

Bitwise complement is
\[
C(a,b)=(a+\mathbf1,b+\mathbf1),\qquad \mathbf1=(1,1,1).
\]
It is an involution, but it does **not** preserve the four sectors. The exact transition counts are:
- origin \(\to\) mixed: 1;
- left \(\to\) mixed: 6, left \(\to\) right: 1;
- right \(\to\) mixed: 6, right \(\to\) left: 1;
- mixed \(\to\) mixed: 36, mixed \(\to\) left: 6, mixed \(\to\) right: 6, mixed \(\to\) origin: 1.

So complement duality must be represented as an additional involution intertwining these sectors, not silently included in \(GL(3,2)\times GL(3,2)\).

## 6. What this bridge achieves — and what remains open

**Achieved exactly:** two Fano copies in the 7+7 sectors; a Fano-product triple system on the 49 mixed states; 120-degree local balanced planes; \(GL(3,2)\times GL(3,2)\)-equivariance; exact complement sector-transition table.

**Not yet defined:** edge transports on the Q6 1-skeleton, square holonomies on its 240 faces, a covariant coboundary, Cartan solder form, torsion, or a developing map to \(D_{IV}\). The T387 line-channel holonomy model is a separate gauge choice and is not assumed to be fully \(GL(3,2)\)-equivariant.

## 7. Reproduction

Run:
```bash
python3 scripts/audits/q6_fano_product_incidence.py
```
The script uses only the Python standard library and exact rational arithmetic. It enumerates all 168 elements of \(GL(3,2)\), checks preservation of the Fano lines and local balanced vectors, checks the product action on all mixed row/column triples, and verifies the complement transition counts.

GitHub Actions workflow: `.github/workflows/t388-q6-fano-product-incidence.yml`.

**Epistemic label:** `EXACT_CERTIFICATE` for the finite incidence and local-equilibrium model; `OPEN` for connection/holonomy/Cartan and physical realizations.
