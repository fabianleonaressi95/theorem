# C60 Stone–Wales curvature-decorated dual spectrum: executed result

**Run:** GitHub Actions run [46764318851](https://github.com/fabianleonaressi95/theorem/actions/runs/46764318851), commit `7ee68107fa681522c38386873dcf09745737e837`. The spectral script completed successfully and emitted `curvature_dual_spectrum.json` in the workflow artifact.

## Exact combinatorial checks

For pristine C60 and every retained pyracylene Stone–Wales product:
\[
(V,E,F;p,h)=(60,90,32;12,20),\qquad \deg(v)=3,\qquad \chi=2.
\]
The face curvature \(\kappa(f)=6-|f|\) has census 12 values equal to 1 (pentagons) and 20 values equal to 0 (hexagons), hence
\[
\sum_f\kappa(f)=12.
\]
The 30 labelled admissible dual flips were all enumerated. They have identical curvature-decorated dual spectra to tolerance \(10^{-9}\), consistent with the previously verified single symmetry orbit. They are not 30 non-isomorphic isomers.

## New finite-graph observation: pentagon adjacency

The number
\[
A_{55}=\frac12 p^T A^*p
\]
counts shared edges between pentagonal faces.

| Configuration | \(A_{55}\) |
|---|---:|
| Pristine C60 | 0 |
| Pyracylene SW product | **2** |

Thus the audited SW product violates the isolated-pentagon condition at exactly two pentagon-pentagon shared edges. This is a local curvature-redistribution signature; the total curvature and face-size census remain unchanged.

## Curvature-decorated dual operator

For \(H_\alpha=L^*+\alpha\operatorname{diag}(\kappa)\), the spectra of pristine C60 and the selected SW product differ at all tested \(\alpha\) values. The table gives the maximum absolute difference between the ordered eigenvalue lists and their Euclidean difference.

| \(\alpha\) | Same spectrum? | Max absolute eigenvalue difference | L2 eigenvalue difference |
|---:|:---:|---:|---:|
| 0 | No | 0.5837980570 | 1.0293296359 |
| 0.5 | No | 0.4214224822 | 0.7914656118 |
| 1 | No | 0.3344893085 | 0.6393415534 |
| 2 | No | 0.2811171365 | 0.5306593306 |

At \(\alpha=0\), this is already the ordinary dual-graph Laplacian spectrum. The curvature potential changes the spectral signature but does not improve the raw maximum eigenvalue separation for these four sampled values. No optimization of \(\alpha\) has been performed.

For \(\alpha=1\), the pristine eigenvalue list is:
\[
\begin{aligned}
&0.3466880685,\ 1.6074987332^{(3)},\ 3.6972243623^{(5)},\\
&5.7846683056^{(3)},\ 6^{(4)},\ 7.3027756377^{(5)},\\
&8^{(4)},\ 8.1564332893^{(3)},\ 8.4513996719^{(3)},\\
&8.6533119315.
\end{aligned}
\]
Here superscripts denote multiplicities. The SW spectrum is stored in the JSON artifact and in the machine-readable output; do not infer equality from a matching trace. Both traces equal 192 at \(\alpha=1\), despite different spectra.

## Interpretation and limits

1. **Exact theorem:** the curvature sum 12 follows from cubicity and Euler's formula.
2. **Exact finite combinatorics:** the face census and pentagon adjacency count are computed from the reconstructed embeddings.
3. **Numerical spectral result:** the 32 eigenvalues are computed in double precision; all 30 labelled SW products agree within \(10^{-9}\), and pristine C60 is spectrally separated at the tested parameters.
4. **Not a complete invariant:** cospectral non-isomorphic decorated dual graphs may exist. This calculation classifies only this finite set.
5. **Not a physical law:** the graph operator is not an electronic Hamiltonian, and its eigenvalues are not molecular energies or activation barriers.
6. **Novelty is not established:** the computation is reproducible and potentially useful, but a literature comparison is required before claiming that this descriptor or the two-edge pentagon adjacency observation is new.

## Reproduction

```bash
python scripts/audit_c60_curvature_dual_spectrum.py --out-dir c60_curvature_spectrum_audit
pytest -q tests/test_c60_curvature_dual_spectrum.py
```

The CI workflow installs NumPy, SciPy, NetworkX and RDKit, runs the existing C60 graph and pi-population audits, then runs this spectral audit and its regression test. The complete JSON is uploaded as a workflow artifact.
