# C60 Stone–Wales: graph spectrum versus pi-electron response

## Scope

This report pairs two independently defined finite models on pristine C60 and the pyracylene Stone–Wales postgraph:

1. the face-dual curvature operator
   \\[H_\\alpha=L^*+\\alpha\\,\\operatorname{diag}(6-|f|),\\]
2. the one-orbital nearest-neighbour Hückel Hamiltonian
   \\[H_{\\pi}=-A(G),\\qquad t=1,\\]
   with 60 pi electrons and spin-summed density matrix
   \\[P=2U\\,\\operatorname{diag}(n_i)U^T.\\]

These operators act on different spaces. The face-dual spectrum is a combinatorial descriptor; the Hückel spectrum and site populations are a simplified pi-electron model. They must not be identified with one another.

## Computed paired result

| Observable | Pristine C60 | Pyracylene SW |
|---|---:|---:|
| Hückel HOMO/LUMO gap divided by t | 0.7565982539 | 0.3184344809 |
| Hückel gap reduction | — | **57.91%** |
| Site-population anisotropy | 3.66e-16 | 0.0016099344 |
| Site-population standard deviation | 4.39e-16 | 0.0134917469 |
| Pentagon-pentagon shared edges | 0 | **2** |

The 30 labelled switches have one unlabelled postgraph isomorphism class. Their Hückel gap spread is approximately 2.16e-15 and their population-anisotropy spread approximately 4.26e-16. They are symmetry-equivalent labelings, not 30 independent observations.

The dual curvature-decorated spectrum distinguishes pristine C60 from the Stone–Wales postgraph at all sampled parameters alpha = 0, 0.5, 1, 2. The maximum absolute differences between the ordered eigenvalue lists are 0.5837980570, 0.4214224822, 0.3344893085, and 0.2811171365, respectively.

## What this establishes

- The graph-topological descriptor and the one-orbital pi model both detect the selected Stone–Wales change.
- The electronic response is not reducible to the graph-curvature spectrum: the operators, state spaces and physical assumptions differ.
- The Hückel gap reduction is specific to uniform nearest-neighbour hopping on the unrelaxed ideal graph with t=1.
- The site-population covariance is computed from P_ii on fixed ideal nuclear coordinates. It is not a continuous three-dimensional electron-density tensor.
- Since all 30 labelled flips represent one unlabelled isomer, a correlation/regression across those 30 rows would be statistically meaningless.

## DFT follow-up: prepared, not executed

An optional PySCF driver is included:

```bash
python -m pip install pyscf
python scripts/run_c60_sw_pyscf_dft.py --out-dir c60_pyscf_dft --xc pbe0 --basis sto-3g --density-grid 100
# higher-quality follow-up after the pilot: --basis def2-svp
```

It separately relaxes pristine and Stone–Wales connectivity models with RDKit MMFF94s, then performs neutral-singlet PBE0 DFT single points. It evaluates both all-electron densities directly on one common Cartesian grid after rigid Kabsch alignment, exports the two densities and their difference as cube files, and reports integrated density-difference norms. It also compares per-atom Mulliken charge changes with the graph-derived change in vertex curvature load. Mulliken analysis is basis-dependent and exploratory.

The GitHub Actions workflow includes a separate PBE0/STO-3G pilot. This is a minimal-basis feasibility run, not a basis-converged production result. The DFT single points use MMFF94s-relaxed geometries, not DFT-optimized geometries. The density difference includes both electronic redistribution and the effect of nuclear displacements. Mulliken charges are basis-dependent. Do not treat pilot outputs as robust molecular predictions until grid convergence, basis/functional sensitivity and DFT geometry optimization have been checked. For pointwise density subtraction, the two cube grids must first be aligned/interpolated onto the same spatial grid. The report includes the Kabsch-fit RMSD, integrated electron counts on the common grid, signed and absolute density-difference integrals, and exploratory Pearson/Spearman correlations between Mulliken charge changes and changes in vertex curvature load. A later validation should include a functional/basis sensitivity check and DFT geometry optimization.

## Reproduction

```bash
python scripts/audit_c60_graph_huckel_bridge.py --out c60_stone_wales_audit/graph_huckel_bridge.json
pytest -q tests/test_c60_graph_huckel_bridge.py
```
