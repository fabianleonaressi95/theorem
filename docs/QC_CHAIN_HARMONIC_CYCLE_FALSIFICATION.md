# QC-Chain: harmonic-cycle falsification and XRP Hodge comparison

**Status:** implementation-level falsification protocol and finite square fixture. This document does not claim anomaly-detection efficacy or ledger security.

## 1. What the XRP Ledger precedent does — and does not — establish

Ikeda and Chakraborty (2023), *Hodge Decomposition of the Remittance Network on the XRP Ledger in the Price Hike of January 2018*, study weighted directed remittance flows on an empirical account/gateway network. Their graph-level decomposition separates potential flow from cyclic/loop flow and examines the latter in a market episode.

That is a useful empirical precedent for analysing flow circulation in a cryptoasset remittance network. It is not the same construction as QC-Chain:

- **XRP graph projection:** the primary object is an observed weighted directed graph. In a purely one-dimensional graph complex there are no 2-cell boundaries; divergence-free cycle flows therefore occupy the graph-harmonic sector, subject to the chosen inner product and directed-flow convention.
- **QC-Chain cell complex:** the primary object is a declared state-transition complex. A 2-cell is admitted only when its boundary cycle has a domain-level commuting/coherence justification. Once admitted, its boundary contributes to im(B2) and a formerly harmonic cycle can become coexact.
- **Interpretive consequence:** XRP loop flow must not be identified wholesale with QC-Chain's harmonic component after semantic 2-cell filling. The comparison is valid only after fixing the same graph projection, orientation convention, weights, and cell set.

A second nearby precedent is Islambekov et al. (2024), *A topological approach for capturing high-order interactions in graph data with applications to anomaly detection in time-varying cryptocurrency transaction graphs*, *Foundations of Data Science* 6(4), 492–513, DOI [10.3934/fods.2024024](https://doi.org/10.3934/fods.2024024). Their method extends time-varying graphs with higher-order simplicial structures (including triangles and tetrahedra), applies a lower-star filtration induced by quantitative node attributes, and vectorizes Betti-function summaries. Their Ethereum application reports improved anomalous-price prediction relative to a baseline. This is stronger precedent for persistent higher-order topology on crypto transaction graphs than a generic graph-TDA citation, but it is still not the QC-Chain construction: its cells are simplices induced by graph interactions and attributes, not cubical faces admitted by explicit commuting-transition witnesses.

The literature boundary must also account for the DAO/crypto-asset anomaly framework cited in the companion Q6–Betti bridge: the combination of Hodge loop features, Betti/TDA descriptors and optimal-transport curvature is therefore not a defensible novelty claim by itself. The narrower research question is whether *semantic admission of cubical 2-cells* yields a reproducible and empirically useful separation between local relations and persistent global circulation, beyond graph-Hodge and simplicial-persistence baselines.

The distinction is the testable point: QC-Chain asks which observed cycles remain globally unfilled after explicitly justified local relations have been declared. It does not assume that every short cycle is trivial.

Reference: Ikeda & Chakraborty (2023), DOI [10.7566/JPSCP.40.011004](https://doi.org/10.7566/JPSCP.40.011004), preprint [arXiv:2212.02048](https://arxiv.org/abs/2212.02048).

## 2. Algebraic object and falsifiable identities

Use the column-chain convention adopted in models/qc_chain_hodge.py: B1 is vertices × edges; B2 is edges × faces; B1 @ B2 = 0; Delta1 = B1.T @ B1 + B2 @ B2.T.

For an edge cochain f,

    f = f_grad + f_coexact + f_harm,
    f_harm is in ker(B1) intersect ker(B2.T).

The decomposition must be checked by more than reconstruction. The falsification certificate includes reconstruction residual, ||B1 f_harm||, ||B2.T f_harm||, pairwise inner products of the three components, and the chain defect ||B1 B2||.

A corrupted incidence matrix can still produce a zero reconstruction residual if the harmonic term is defined by subtraction. Therefore reconstruction alone is not evidence of harmonicity.

## 3. Minimal cycle-filling experiment

Take the oriented perimeter of one square, with B1 1 = 0.

### Unfilled perimeter

Set B2 in R^(4×0). Then h=(1,1,1,1)^T, B1 h=0, and B2.T h=0. Thus h is harmonic and b1=1. Under the pure Hodge quadratic, E_H(h)=1/2 h.T Delta1 h=0.

### Filled square

Admit the face with boundary column B2=(1,1,1,1)^T. Then B2.T h=4, so the same cochain is coexact rather than harmonic, b1=0, and E_H(h)=1/2 ||B2.T h||^2=8.

This is an exact finite-dimensional control. It does not justify filling an empirical transaction cycle: the face must first pass the semantic admission rule.

## 4. Energy blind spot and threshold consequence

For the unweighted Hodge energy E_H(f)=1/2 ||B1 f||^2 + 1/2 ||B2.T f||^2, the harmonic component contributes exactly zero. Hence a nonzero global circulation can be invisible to an acceptance score based only on E_H. If C=exp[-beta(E_H+E_other)], a harmonic-only flow with E_other=0 gives C=1, regardless of its amplitude.

This is not a numerical defect. It follows from the definition of the Hodge Laplacian. A protocol that intends to monitor global circulation must report a separate harmonic statistic, for example H_n=||f_n,harm||_(W1)^2 with a declared edge inner product W1 positive definite, and calibrate it against a domain-specific null model. Do not silently add H_n to consensus energy: that would be a separate modelling decision requiring units, scaling, and validation.

For C=exp(-beta E), beta has inverse-energy units. With C >= C_min, the equivalent energy threshold is E <= -log(C_min)/beta. Since E_H(a f)=a^2 E_H(f), the unnormalised score is scale-sensitive. Any comparison across blocks must declare flow units, exposure/window normalization, beta, and calibration protocol.

## 5. Falsification matrix

| Control | Construction | Required outcome | What failure falsifies |
|---|---|---|---|
| F1: unfilled cycle | square perimeter, zero face columns | nonzero harmonic norm; both harmonic boundary residuals near zero | harmonic projector / kernel calculation |
| F2: justified fill | same perimeter, one valid face | harmonic norm vanishes; coexact component carries the cycle | face-boundary convention |
| F3: invalid fill | flip one boundary sign only | reject because B1 B2 is nonzero | chain-complex validation |
| F4: orientation | reverse an edge and transform the cochain | Betti data, norms and energy invariant | orientation covariance |
| F5: decomposition | random finite flows on filled/unfilled fixtures | reconstruction, independent kernel and orthogonality checks pass | Hodge decomposition |
| F6: energy blind spot | harmonic-only unfilled flow | Hodge energy zero while harmonic norm is nonzero | any claim that Hodge energy alone controls global cycles |
| F7: scale | compare f and a f | E_H(a f)=a^2 E_H(f); record score dependence | scale/units implementation |
| F8: semantic gate | cycle without commuting/domain witness | face not admitted by default | transaction-to-cell adapter |
| F9: null comparison | degree/weight/time-window matched shuffled flows | report distributions, not a single anecdotal example | empirical discrimination claim |
| F10: temporal stability | repeat on adjacent windows and reasonable perturbations | report persistence/lifetime and sensitivity | robustness claim |

## 6. Empirical protocol before any anomaly claim

1. Reproduce the XRP-style graph projection first, without higher cells, and compare potential/loop-flow summaries.
2. Build the QC-Chain complex from the same observation window and identical edge-flow data.
3. Publish the exact semantic witnesses for every admitted square; retain an unfilled baseline.
4. Compare harmonic, coexact and gradient norms, Betti numbers and persistence separately.
5. Use temporal holdouts, degree/weight-matched nulls, randomised labels, and sensitivity to face selection.
6. Report false-positive rate, precision/recall only when independent labels exist, confidence intervals, and baseline comparisons. No security, fraud, BFT or Sybil conclusion follows from the topology or Hodge identities alone.

## 7. Implementation boundary

The current change strengthens the existing square-fixture implementation only. It does not implement the Q6 cubical constructors, sparse backend, persistence algorithm, Forman/Ollivier curvature, or an empirical XRP dataset reproduction. Those remain separate tasks. T137 remains the canonical source for weighted Q6 Hodge/Green/resolvent theory; this module is a finite test fixture and adapter-facing diagnostic.