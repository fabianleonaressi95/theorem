# Quantum morphodynamics on Q6: literature audit and finite feedback pilot

**Date:** 2026-12-17  
**Repository:** `fabianleonaressi95/theorem`  
**Status:** exploratory research dossier; no new theorem is claimed.

## Executive result

This dossier separates three things that must not be conflated:

1. **Quantum morphogenesis** is an established phrase and research topic. Aerts et al. (2003) study nonlinear density-matrix evolution associated with feedback and morphogenesis.
2. **Geometric quantum/hydrodynamic correspondence** is established in a different mathematical setting. Khesin, Misiołek and Modin prove geometric properties of the Madelung transform, including its relation to Fisher–Rao and Fubini–Study geometry.
3. **Quantum morphodynamics on Q6** is the research programme proposed here. Its coupled state/edge-geometry law is a stipulated finite-dimensional toy model, not a consequence of either cited literature.

The exact phrase *quantum morphodynamics* / *morfodinamica quantistica* was not verified as the name of an established theory in the scoped searches performed for this dossier. This is **not** a proof that no occurrence exists. Scopus, Web of Science, subscription full-text corpora, and exhaustive multilingual citation searches were not available. An earlier attribution of the exact phrase to Royal & Royal (1991) remains unverified and is deliberately excluded from the confirmed bibliography.

## 1. Literature map and terminology

### 1.1 Quantum morphogenesis — established, not identical

Diederik Aerts, Marek Czachor, Liane Gabora, Maciej Kuna, Andrzej Posiewnik, Jarosław Pykacz and Monika Syty, “Quantum morphogenesis: A variation on Thom's catastrophe theory,” *Physical Review E* **67**, 051926 (2003), DOI: [10.1103/PhysRevE.67.051926](https://doi.org/10.1103/PhysRevE.67.051926).

The publisher abstract states that states are represented by density matrices and that feedback with an environment can make the dynamics nonlinear; nonlinear density-matrix evolutions can lead to morphogenesis in noncommutative systems. The paper presents exactly solvable examples. This is a genuine antecedent for state-feedback/morphogenesis, but its title says **morphogenesis**, not **morphodynamics**. The APS record also lists a 2004 publisher's note/erratum; consult the corrected publisher record when reproducing details.

### 1.2 Geometric hydrodynamics via Madelung transform

Boris Khesin, Gerard Misiołek and Klas Modin, “Geometric hydrodynamics via Madelung transform,” *PNAS* **115**(24), 6165–6170 (2018), DOI: [10.1073/pnas.1719346115](https://doi.org/10.1073/pnas.1719346115).

The authors establish that the Madelung transform relates Schrödinger dynamics to Newton-type dynamics on spaces of probability densities; they identify symplectic/Kähler and Fisher–Rao/Fubini–Study structures. This is a rigorous geometric bridge, but it does not by itself define a discrete Q6 geometry that evolves in response to a density matrix.

### 1.3 Geometry of the Madelung transform

Boris Khesin, Gerard Misiołek and Klas Modin, “Geometry of the Madelung transform,” *Archive for Rational Mechanics and Analysis* **234** (2019), 549–573, DOI: [10.1007/s00205-019-01397-2](https://doi.org/10.1007/s00205-019-01397-2).

This gives the more detailed geometric treatment. A discrete Q6 analogue, including domains, phases, zeros and a precise metric correspondence, remains to be constructed rather than presumed.

### 1.4 Exact-phrase search record

Search expressions used in the scoped web audit:

- `"quantum morphodynamics"`
- `"morfodinamica quantistica"`
- `"quantum morphogenesis" density matrix`
- `Madelung transform geometric hydrodynamics Fisher-Rao`

The first two searches did not yield an independently verified, authoritative scholarly record establishing *quantum morphodynamics* as a named discipline. This is a bounded search result, not a global negative claim. The Royal & Royal (1991) attribution mentioned in prior discussion is **UNVERIFIED** until the original article text or a reliable full-text index is inspected.

## 2. Finite Q6 model

Let (V=(\mathbb Z_2)^6), with (|V|=64), and let (E) be the 192 edges of the six-cube. Choose an orientation for each edge and let

[
D_0\in\mathbb R^{192\times64}
]

be the vertex-to-edge incidence matrix. The unweighted graph Hodge Laplacian is

[
L_0=D_0^\top D_0.
]

Its exact spectrum is

[
\operatorname{spec}(L_0)=
\{(2k)^{\binom 6k}:k=0,\ldots,6\},
]

so its rank is 63. The 2-face count is (\binom 62 2^4=240). These are finite combinatorial facts about the Q6 1-skeleton/cubical 2-faces; they do not imply that empirical binocular observations populate all 64 vertices.

The quantum state is a density matrix

[
\rho(t)\in\mathbb C^{64\times64},\qquad
\rho=\rho^\dagger,\quad \rho\succeq0,\quad
\operatorname{Tr}\rho=1.
]

For positive edge weights (w_e=e^{x_e}), define

[
L(w)=D_0^\top\operatorname{diag}(w)D_0,
\qquad H(w)=\frac16L(w).
]

The factor (1/6) is a dimensionless normalization choice for this pilot, not a derived physical energy scale.

## 3. Quantum step and geometry-feedback closure

For a fixed (w), use the Hamiltonian step

[
\rho\mapsto U(w)\rho U(w)^\dagger,
\qquad U(w)=e^{-iH(w)\Delta t},
]

followed by vertex-basis pure dephasing

[
\mathcal D_p(\rho)=(1-p)\rho+p\operatorname{diag}(\rho),
\qquad p=1-e^{-\gamma\Delta t}.
]

The dephasing map is a convex mixture of the identity channel and complete vertex-basis dephasing, hence is completely positive and trace preserving. The unitary step is also CPTP. For each fixed geometry, the quantum substep therefore preserves density-matrix admissibility.

The exploratory geometry closure is

[
\dot x_e=
\eta\left(
|\rho_{u_ev_e}|^2-
\frac1{|E|}\sum_{f\in E}|\rho_{u_fv_f}|^2
\right),
\qquad w_e=e^{x_e}.
]

It is intentionally transparent and falsifiable, but **stipulated**: it is not derived from an action, a microscopic interaction, a conservation law, a measured optical quantity, or a PSU field equation. The coupled map is nonlinear because the geometry used in the next Hamiltonian depends on the evolving state. It is not a single linear CPTP semigroup on density matrices. Positivity is preserved in the implemented split scheme because each quantum substep is unitary-plus-dephasing for the current positive weights; positive weights follow from the exponential parametrization.

The implementation uses a spectral unitary step, exact dephasing step, and explicit Euler update of (x_e). Reported outputs are numerical diagnostics for this finite split scheme only.

## 4. Reproducible pilot and tests

Run:

```bash
python3 -m pip install numpy pytest
python3 -m pytest -q tests/test_quantum_morphodynamics_q6.py
python3 scripts/audits/audit_quantum_morphodynamics_q6.py
```

The audit writes `audits/quantum_morphodynamics_q6.json`. It checks:

- Q6 counts (64,192,240);
- incidence/Laplacian dimensions and rank 63;
- the exact cubical graph-Laplacian spectrum, to numerical tolerance;
- trace, Hermiticity and minimum density eigenvalue for static and coupled runs;
- strict positivity of all edge weights;
- nonzero edge-weight response when (eta>0), and no response when (eta=0).

The JSON report labels the experiment **NUMERIC**. A successful test run certifies only the implemented finite calculations and regression properties.

## 5. Weitzenböck and sheaf-theoretic interface: OPEN

No discrete Weitzenböck identity is asserted here. To obtain one, the project must first specify:

1. a sheaf and its stalk inner products;
2. a compatible discrete connection/parallel transport;
3. a covariant derivative and its adjoint;
4. the precise Hodge Laplacian and curvature endomorphism;
5. boundary/domain conventions and a proof that the operator identity holds.

Only then can one test an identity of the schematic form

[
\Delta_{\mathcal F}=\nabla_{\mathcal F}^*\nabla_{\mathcal F}
+\mathcal W_{\mathcal F}.
]

This schematic expression is a target, not a result of the present audit. In particular, the scalar graph Laplacian (D_0^\top D_0) is not automatically the sheaf Laplacian for a nontrivial connection.

## 6. Epistemic register

| Claim | Status | Reason |
|---|---|---|
| Q6 has 64 vertices, 192 edges and 240 square faces | **PROVED** | Direct combinatorial counting |
| Spectrum of the unweighted Q6 graph Laplacian | **PROVED** | Cubical Fourier characters; numerical regression included |
| Fixed-geometry unitary/dephasing step preserves density matrices | **PROVED** | Unitary channel and convex dephasing channel |
| Implemented finite pilot diagnostics | **NUMERIC** | Computed by script; not a physical measurement |
| Edge-coherence feedback law | **CONDITIONAL / MODEL** | Explicitly stipulated closure |
| Geometric response is physically meaningful | **OPEN** | No derivation or empirical calibration |
| Discrete Madelung transform on Q6 | **OPEN** | No map/metric theorem supplied |
| Q6 sheaf Weitzenböck identity | **OPEN** | Connection and curvature term not derived |
| Continuum limit / PSU identification / binocular prediction | **OPEN** | No convergence or observational map established |
| Global uniqueness of the phrase “quantum morphodynamics” in literature | **OPEN** | Search was not exhaustive |

## 7. Immediate next research gates

1. **Derive or reject the closure:** compare candidate variational, gradient-flow and transport-derived edge laws; do not select one by numerical fit alone.
2. **Null controls:** (eta=0), (gamma=0), uniform state, and graph automorphism transforms.
3. **Discretization audit:** timestep refinement, split-order comparison and stability bounds.
4. **Connection/sheaf lift:** replace scalar edge weights with a connection-valued transport only after specifying stalks and adjoints.
5. **Madelung bridge:** define the discrete phase/current variables and prove a correspondence under explicit hypotheses.
6. **Observation gate:** only after a mathematical observation map exists, compare with binocular data; never infer full Q6 occupancy from the 64-state model.

**Bottom line:** this PR creates a reproducible finite test bed for a possible quantum state/geometry feedback programme. It does not establish a new physical theory or claim priority for the term *quantum morphodynamics*.
