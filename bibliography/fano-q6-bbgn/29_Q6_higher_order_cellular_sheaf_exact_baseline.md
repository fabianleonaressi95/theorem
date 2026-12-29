# Q6 higher-order cellular sheaf — exact baseline audit

**Status:** EXACT_CERTIFICATE for the flat constant cellular sheaf. This is a new, deliberately narrow audit; it is not yet the anisotropic BBGN sheaf proposed for a neural architecture.

## 1. Carrier and cells

We use the 2-skeleton of the six-dimensional cube, not the full 6-cube:
\[
|Q_6^{(0)}|=64,\qquad |Q_6^{(1)}|=192,\qquad |Q_6^{(2)}|=240.
\]
Vertices are bit strings \(u\in\{0,1\}^6\). An oriented edge \((u,k)\) has bit \(k\) of \(u\) equal to zero and runs from \(u\) to \(u+e_k\). A square \((u;i,j)\), \(i<j\), has both base bits zero and the positive coordinate orientation \((i,j)\).

## 2. A genuine cellular sheaf on the face poset

For a fixed stalk rank \(d\), assign
\[
\mathcal F(\sigma)=\mathbb Q^d
\]
to every vertex, edge and square, and assign the identity map to every inclusion of cells. These assignments satisfy the face-poset composition laws, so this is a genuine cellular sheaf (the constant sheaf with fibre \(\mathbb Q^d\)).

In the scalar case, the two coboundaries are explicitly
\[
(\delta_0 f)(u,k)=f(u+e_k)-f(u),
\]
and
\[
(\delta_1 a)(u;i,j)=a_i(u)+a_j(u+e_i)-a_i(u+e_j)-a_j(u).
\]
For stalk rank \(d\), the maps are \(\delta_0\otimes I_d\) and \(\delta_1\otimes I_d\).

The script builds the integer matrices, not floating-point approximations, and verifies
\[
\boxed{\delta_1\delta_0=0\quad\text{over }\mathbb Z.}
\]

## 3. Exact ranks and cohomology

Connectedness gives \(\operatorname{rank}\delta_0=63\). The 2-skeleton of the 6-cube is simply connected: attaching cells of dimension at least three to this 2-skeleton produces the contractible cube and does not change its fundamental group. Hence \(H^1(Q_6^{(2)};\mathbb Q)=0\), so \(\ker\delta_1=\operatorname{im}\delta_0\) and
\[
\operatorname{rank}\delta_1=192-63=129.
\]
Consequently the scalar Betti numbers are
\[
(b_0,b_1,b_2)=(1,0,111).
\]

For constant stalk rank \(d\), all dimensions and ranks multiply by \(d\):
\[
\dim(C^0,C^1,C^2)=(64d,192d,240d),
\]
\[
(\operatorname{rank}\delta_0,\operatorname{rank}\delta_1)=(63d,129d),
\qquad (b_0,b_1,b_2)=(d,0,111d).
\]
The Euler characteristic is \(112d\).

The executable audit additionally checks the ranks modulo three primes (101, 103, 107). These modular checks are reproducibility checks; the rational-rank conclusion is justified by the exact topological argument above, not inferred from modular arithmetic alone.

## 4. Important obstruction: flat and curved transports are different objects

A cellular sheaf is a functor on the face poset. Therefore, for every vertex \(v\), square \(f\), and either edge \(e,e'\) of \(f\) incident to \(v\), the restriction maps must satisfy
\[
\rho_{v f}=\rho_{e f}\rho_{v e}
             =\rho_{e'f}\rho_{v e'}.
\]
If all restriction maps are invertible, these equalities force the transport around every square to be trivial. On this contractible cubical carrier, an invertible flat local system is gauge-equivalent to the constant one.

Thus a model with nontrivial square holonomy cannot simultaneously be described as an ordinary flat cellular sheaf with invertible restrictions. It must instead be treated as a curved discrete connection/covariant coboundary (where \(\delta_1\delta_0\) records curvature), or the stalk/restriction data must be changed so that a genuine cellular sheaf with non-invertible maps is obtained.

This distinction is central. It prevents us from silently using a curved connection as if it were a sheaf differential.

## 5. What this audit does and does not establish

**Established — EXACT_CERTIFICATE**
- Full cell indexing for the 2-skeleton: 64 / 192 / 240.
- Integer identity \(\delta_1\delta_0=0\).
- Exact ranks 63 and 129, with a topological justification and modular reproducibility checks.
- Cohomology for the constant sheaf of stalk ranks 1, 2, 3 and 4.

**Not established — OPEN**
- A canonical pair of distinct anisotropic sheaves A and B on Q6.
- A Fano-compatible family of non-invertible restriction maps.
- A curvature-sensitive invariant separating A/B after gauge normalization.
- A neural-network advantage over GNN, Hodge-GNN or Neural Sheaf Diffusion.

The next mathematically meaningful construction is therefore not to insert arbitrary rotations into the constant sheaf. It is to define explicit A/B stalks and all incidence restriction maps on vertices, edges and squares, then test every face-poset composition identity. Only after that should we build the corresponding sheaf Laplacians and neural layers.

## 6. Reproduction

Run:
```bash
python scripts/audits/q6_higher_order_cellular_sheaf_audit.py
```
The script writes `audits/Q6_HIGHER_ORDER_CELLULAR_SHEAF.json`. GitHub Actions runs the same script and checks that the committed JSON certificate is reproducible.
