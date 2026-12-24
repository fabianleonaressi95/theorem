# T389 — Balanced-triple sheaf and exact spectrum on Q6

**Status:** `EXACT_CERTIFICATE` for the incidence-poset sheaf compatibility problem and its rational Gram operator. This is not the ordinary cubical DEC Laplacian and is not Cartan curvature.

## 1. Sheaf on the Fano-decorated Q6 incidence poset

Use the 64 states \(v=(a,b)\in\mathbb F_2^3\times\mathbb F_2^3\) and the 112 decorated Fano triples from T388. The incidence poset has:
- one object for each Q6 state \(v\);
- one object for each decorated triple \(H\);
- an order relation \(v\le H\) exactly when \(v\in H\).

Define stalks
\[
\mathcal F(v)=\mathbb R,\qquad
\mathcal F(H)=W_H=\{(x_v)_{v\in H}\in\mathbb R^3:
\sum_{v\in H}x_v=0\}.
\]
For each incidence \(v\in H\), define the restriction
\[
r_{H,v}:W_H\to\mathbb R,\qquad
r_{H,v}((x_w)_{w\in H})=x_v.
\]
There are 64 vertex stalks of rank 1, 112 triple stalks of rank 2, and 336 incidence restrictions. Since the poset has no nontrivial chains of length two, these data define a sheaf on the incidence poset.

A global section consists of scalars \(x_v\) and local balanced triples \(x|_H\in W_H\) whose coordinates agree with the vertex stalks. Therefore its compatibility equations are exactly
\[
Bx=0,\qquad
(Bx)_H=\sum_{v\in H}x_v,
\]
where \(B\in\mathbb Z^{112\times64}\) is the decorated triple-incidence matrix.

## 2. Exact global-section calculation

For a Fano copy, its 7-by-7 incidence matrix \(M\) satisfies
\[
MM^T=M^TM=2I_7+J_7.
\]
The eigenvalues of \(2I_7+J_7\) are 9 (once) and 2 (six times), so \(M\) is invertible over \(\mathbb R\).

The left and right axis constraints each contain one such invertible block. For each fixed nonzero second coordinate \(b\), the mixed-row constraints contain the same Fano block acting on \(x_{(a,b)}\) as \(a\) varies. Hence all 7+7+49 non-origin coordinates vanish. The origin belongs to no decorated triple and remains free:
\[
\ker B=\mathbb R\,\delta_{(0,0)},\qquad
\dim H^0(\mathcal F)=1.
\]
If the origin stalk is rooted to zero, the global-section space is zero. This is a statement about global sections only; it does not assert vanishing of higher sheaf cohomology.

## 3. Equilibrium-defect Gram operator

Define
\[
L_{\mathrm{bal}}=B^TB\in\mathbb Z^{64\times64},\qquad
\mathcal E(x)=\frac12x^TL_{\mathrm{bal}}x
=\frac12\sum_H\left(\sum_{v\in H}x_v\right)^2.
\]
This is a positive-semidefinite compatibility/defect operator. It is not being identified with the cubical Q6 DEC Laplacian.

Let \(A=2I_7+J_7\). The exact block decomposition is:
- origin: zero;
- left axis: \(A\);
- right axis: \(A\);
- mixed sector: \(A\otimes I_7+I_7\otimes A\).

Since \(\operatorname{spec}(A)=\{2^{(6)},9^{(1)}\}\), the mixed block has eigenvalues \(4^{(36)},11^{(12)},18^{(1)}\). Thus
\[
\boxed{
\operatorname{spec}(L_{\mathrm{bal}})
=\{0^{(1)},2^{(12)},4^{(36)},9^{(2)},11^{(12)},18^{(1)}\}.
}
\]
Consequently \(\operatorname{rank}B=63\), the kernel is the origin coordinate, and the positive spectral gap on the rooted 63-state sector is exactly 2.

## 4. Why this is a useful bridge

This construction unifies:
- Fano incidence: each local triple is a projective line;
- vesica/trifase/Plateau: each local stalk \(W_H\) has the canonical balanced 120-degree triple;
- Q6: the 1+7+7+49 state decomposition and the 112 decorated triples;
- sheaf theory: global sections are compatibility solutions;
- spectral theory: the Gram operator has an exact positive gap off the origin.

The operator measures the failure of a single scalar assignment on Q6 states to realize all local triple equilibria simultaneously. It does **not** measure physical surface tension, Cartan torsion, or rotational curvature without an additional geometric realization.

## 5. Reproduction

Run:
```bash
python3 scripts/audits/q6_balanced_triple_sheaf.py
```
The script constructs \(B\) and \(B^TB\) with integer arithmetic, verifies the exact block decomposition, checks annihilating polynomials and trace moments for the spectral multiplicities, and emits the full exact certificate as JSON.

Workflow: `.github/workflows/t389-q6-balanced-triple-sheaf.yml`.

**Epistemic label:** `EXACT_CERTIFICATE` for the finite sheaf/global-section and Gram-spectrum model; `OPEN` for higher sheaf cohomology, Q6 cubical DEC coupling, Cartan connection, torsion and physical foam.
