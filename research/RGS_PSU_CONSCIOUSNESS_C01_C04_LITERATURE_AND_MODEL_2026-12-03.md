# RGS–PSU Consciousness: C01–C04 literature-grounded baseline

**Date:** 3 December 2026  
**Status:** research proposal + executable classical reference model; all consciousness-specific claims remain hypotheses.  
**Scope:** literature map, graph/dynamical baseline, two-sheet symmetry, recursive internal-state variable, and perturbation diagnostics. This document does not claim to solve the hard problem or establish that Q6/PSU/Anti-Twin is instantiated in a brain.

## Executive decision

The literature does not support treating integration, recurrence, self-modelling, or quantum coherence as individually sufficient for phenomenal consciousness. The most defensible first contribution is a comparative dynamical model whose variables are independently operationalized and whose predictions can be compared with existing theories and perturbational measures.

The repository implementation is intentionally classical. Quantum dynamics, Cartan torsion, SUSY/supertraces, and Sakharov induced gravity are deferred until the classical model yields a nontrivial, independently testable prediction. They are not explanatory decorations.

## 1. Literature map and what each source actually supports

### 1.1 Theory landscape

Seth & Bayne (2022), *Theories of consciousness*, Nature Reviews Neuroscience 23, 439–452, DOI: [10.1038/s41583-022-00587-4](https://doi.org/10.1038/s41583-022-00587-4). This review compares higher-order, global-workspace, re-entry/predictive-processing, and integrated-information approaches. It emphasizes that theories differ in explananda, neurobiological commitments, and empirical discriminability. It supports a comparative research design, not a consensus theory.

### 1.2 Integrated Information Theory

Albantakis et al. (2023), *Integrated information theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms*, PLoS Computational Biology 19(10), e1011465, DOI: [10.1371/journal.pcbi.1011465](https://doi.org/10.1371/journal.pcbi.1011465). IIT 4.0 explicitly attempts to formulate properties of phenomenal existence in physical/operational terms through intrinsic cause–effect structure. This is the closest formal competitor to any RGS proposal based on intrinsic causal integration. A generic graph connectivity score or covariance participation ratio is **not** IIT's Phi and must not be labelled as such.

### 1.3 Global Neuronal Workspace and adversarial testing

Cogitate Consortium et al. (2025), *Adversarial testing of global neuronal workspace and integrated information theories of consciousness*, Nature 642, 133–142, DOI: [10.1038/s41586-025-08888-1](https://doi.org/10.1038/s41586-025-08888-1). The preregistered adversarial study included 256 participants and combined fMRI, MEG, and intracranial EEG. It found conscious-content information in visual, ventrotemporal, and inferior frontal regions, sustained responses in occipital/lateral temporal cortex tracking stimulus duration, and content-specific synchronization between frontal and early visual areas. The outcome is mixed and constrains specific predictions of both theories; it does not establish that either IIT or GNWT is wholly false. RGS–PSU must make similarly discriminating, preregistered predictions rather than claim victory from broad correlations.

### 1.4 Perturbational Complexity Index

Casali et al. (2013), *A theoretically based index of consciousness independent of sensory processing and behavior*, Science Translational Medicine 5(198), 198ra105, DOI: [10.1126/scitranslmed.3006294](https://doi.org/10.1126/scitranslmed.3006294). PCI quantifies the spatiotemporal complexity of cortical responses to TMS perturbation, using a defined signal-processing procedure. The impulse-spread fraction implemented in this repository is **not PCI**; it is a transparent toy diagnostic for checking propagation on the model graph. A future PCI comparison requires actual perturbational recordings and the published algorithm/protocol.

### 1.5 Recurrent processing

Lamme (2006), *Towards a true neural stance on consciousness*, Trends in Cognitive Sciences 10(11), 494–501, DOI: [10.1016/j.tics.2006.09.001](https://doi.org/10.1016/j.tics.2006.09.001). This is a foundational statement of a recurrent-processing approach to visual consciousness and motivates separating local recurrent processing from global broadcasting and report. It does not show that recurrence alone explains all phenomenal consciousness.

### 1.6 Self-model and predictive processing

Metzinger (2003), *Being No One: The Self-Model Theory of Subjectivity*, MIT Press. This is a philosophical/cognitive theory of the phenomenal self-model, not an experimentally established neural mechanism. It motivates operational questions about body/world/self representation but does not imply that any self-referential controller is conscious.

Friston's free-energy / active-inference framework provides a formal account of perception and action as inference under a generative model. It is relevant to modelling organism–environment coupling and self-maintenance; it should not be equated with a proof of phenomenal experience.

### 1.7 Quantum proposals

Hagan, Hameroff & Tuszyński (2002), *Quantum computation in brain microtubules: Decoherence and biological feasibility*, Physical Review E 65, 061901, DOI: [10.1103/PhysRevE.65.061901](https://doi.org/10.1103/PhysRevE.65.061901). This is a response within the Orch-OR literature to decoherence objections. It is not independent experimental confirmation that microtubule quantum coherence causes consciousness. Any RGS quantum extension must specify a physical degree of freedom, coherence times, coupling to neural observables, and a prediction unavailable to a classical model.

## 2. C01 — finite Q6 substrate

Define the vertices as six-bit strings V={0,1}^6, with adjacency iff Hamming distance is one. Exact combinatorial invariants:

- |V|=64;
- every vertex has degree 6;
- |E|=64·6/2=192;
- adjacency matrix A is symmetric and has zero diagonal.

The graph is a mathematical test substrate only. There is no evidence that cortical tissue is a Q6 graph. A biological mapping would need a declared encoding, a mapping from measured nodes/edges, robustness under alternative encodings, and out-of-sample predictive benefit over data-derived connectomes and suitable null graphs.

The code uses symmetric degree normalization D^(-1/2) A D^(-1/2) (zero rows remain zero). This is a conventional numerical choice, not a unique physical law.

## 3. C02 — two-sheet exchange-symmetric operator

For a within-sheet symmetric operator W and scalar inter-sheet coupling kappa, define

    W_k = [[W, kappa I], [kappa I, W]],
    S   = [[0, I], [I, 0]].

Then [W_k,S]=0. Under the unitary change of variables
x_even=(x_+ + x_-)/sqrt(2), x_odd=(x_+ - x_-)/sqrt(2), the operator decomposes exactly as

    W_even = W + kappa I,
    W_odd  = W - kappa I.

This is an algebraic decomposition. It does not establish two anatomical hemispheres, two universes, or two quantum sectors in a biological brain. If the sheets have different within-sheet operators or asymmetric cross-couplings, the exact decomposition generally fails; that is a useful ablation rather than a defect to conceal.

## 4. C03 — recursive internal-state variable

The executable baseline integrates

    dx/dt = -x + tanh(g W_k x + lambda m + u(t)),
    dm/dt = (x - m)/tau_m.

Here x is network activity, m is a leaky internal state trace, u is external drive, and g, lambda, tau_m are explicit parameters. The nonlinearity bounds activity; the memory equation is a minimal low-pass state variable.

Important limitation: m is **not** a demonstrated self-model. It contains a temporal trace of the network state but no explicit generative model of body, environment, agency, or counterfactual self-state. The next extension must compare this baseline against (i) no-memory controls, (ii) shuffled/lag-mismatched memory, and (iii) a learned predictive model of latent system state. If the memory variable adds no held-out predictive or causal value, the self-model interpretation is rejected.

## 5. C04 — diagnostics, not a consciousness score

The implementation reports three transparent diagnostics:

1. **Participation ratio** of the sample covariance spectrum: an effective-rank/differentiation proxy. It depends on sampling, scaling, and chosen variables; it is not IIT Phi.
2. **Lagged recurrence**: average node-wise lag correlation, omitting constant channels. It is not a direct measure of recurrent causal influence.
3. **Perturbational spread**: fraction of nodes whose linearized impulse response exceeds a declared threshold within a finite horizon. It is not PCI, does not include PCI's Lempel–Ziv procedure, and is not a validated consciousness measure.

These are deliberately non-composite. No arbitrary exponents or product score are fitted. A future composite is permitted only after preregistered model comparison and independent calibration.

## 6. Required ablations and falsification gates

| Gate | Comparison | Falsification / failure condition |
|---|---|---|
| G1 | Q6 vs degree-matched random regular graphs and empirical connectomes | Q6 offers no robust out-of-sample predictive advantage |
| G2 | kappa=0 vs kappa>0; exchange-symmetric vs asymmetric sheets | two-sheet terms add no explanatory/predictive value |
| G3 | lambda=0 vs lambda>0; true vs shuffled memory | internal trace adds no held-out predictive or causal value |
| G4 | impulse response vs full nonlinear perturbation response | linear spread is unstable or unrelated to nonlinear response |
| G5 | classical model vs any future quantum extension | quantum terms do not improve preregistered predictions after complexity penalty |
| G6 | reportable vs no-report paradigms and state transitions | model only predicts report/attention, not independently assessed experience |

The first computational tests verify graph counts, exchange symmetry, even/odd decomposition, finite integration, uncoupled-sheet independence, and metric edge cases. They do not test consciousness.

## 7. What would count as progress toward the phenomenal bridge?

A model of access, report, memory, or self-monitoring is not yet a solution to why experience exists. The phenomenal bridge remains open. To make progress, RGS–PSU must:

- state whether it is a reductive identity theory, a psychophysical law, or a structural explanation;
- identify a physical property not already built into the definition of consciousness;
- derive a nontrivial mapping from that property to independently characterized phenomenology;
- produce risky predictions distinguishing it from IIT, GNWT, recurrent processing, higher-order, and predictive-processing accounts;
- avoid inferring experience in artificial systems solely from passing the model's own metrics.

## 8. Repository implementation and epistemic status

- src/rgs_consciousness.py: finite classical reference model and diagnostics.
- tests/test_rgs_consciousness.py: deterministic unit tests.
- This document: literature map, definitions, limitations, and falsification gates.

Epistemic classification:
- Q6 incidence counts and exchange-sector decomposition: **PROVED** by elementary finite-dimensional algebra/combinatorics (unit tests are numerical checks, not the proof).
- Euler simulation and diagnostic functions: **IMPLEMENTED / NUMERICALLY TESTED** when CI passes.
- Interpretation as neural substrate or consciousness model: **CANDIDATE**.
- Quantum, Cartan, SUSY, supertrace, and Sakharov links to phenomenology: **OPEN**.
- Phenomenal bridge: **OPEN**.

## References

1. Seth, A. K. & Bayne, T. (2022). Theories of consciousness. *Nature Reviews Neuroscience*, 23, 439–452. https://doi.org/10.1038/s41583-022-00587-4
2. Albantakis, L. et al. (2023). Integrated information theory (IIT) 4.0: Formulating the properties of phenomenal existence in physical terms. *PLoS Computational Biology*, 19(10), e1011465. https://doi.org/10.1371/journal.pcbi.1011465
3. Cogitate Consortium et al. (2025). Adversarial testing of global neuronal workspace and integrated information theories of consciousness. *Nature*, 642, 133–142. https://doi.org/10.1038/s41586-025-08888-1
4. Casali, A. G. et al. (2013). A theoretically based index of consciousness independent of sensory processing and behavior. *Science Translational Medicine*, 5(198), 198ra105. https://doi.org/10.1126/scitranslmed.3006294
5. Lamme, V. A. F. (2006). Towards a true neural stance on consciousness. *Trends in Cognitive Sciences*, 10(11), 494–501. https://doi.org/10.1016/j.tics.2006.09.001
6. Metzinger, T. (2003). *Being No One: The Self-Model Theory of Subjectivity*. MIT Press.
7. Hagan, S., Hameroff, S. R. & Tuszyński, J. A. (2002). Quantum computation in brain microtubules: Decoherence and biological feasibility. *Physical Review E*, 65, 061901. https://doi.org/10.1103/PhysRevE.65.061901


## 9. C05–C08 — multidimensional extension (proposal, executable classical model)

The follow-on implementation is in `src/rgs_consciousness_multidimensional.py`. It keeps seven **operational** channels separate: sensorimotor, affective/homeostatic, semantic, social, temporal-memory, metacognitive-monitor, and executive-control. These are engineering coordinates for model comparison, not a canonical taxonomy of consciousness and not the eight Leary/Wilson circuits. The channel list is a working design choice; empirical work must validate or replace it.

### C05 — multidimensional state

For sheet \(s\in\{+,-\}\), node \(i\), and operational channel \(a\), the state is \(x_{sia}\). A channel-coupling matrix \(K_{ab}\) is explicit and independently ablatable. No scalar “consciousness score” is formed. A useful next test is whether the multidimensional model predicts held-out neural/behavioral variables better than (i) a single-channel model and (ii) a channel-shuffled control, with complexity penalties and preregistered outcomes.

### C06 — recursive monitoring, carefully bounded

The model adds a leaky trace \(m\) and a monitor \(q\) of the absolute prediction residual \(|x-m|\). This is a minimal second-order monitoring mechanism, **not yet metacognition in the full psychological sense**: it has no explicit confidence calibration, report, counterfactual reasoning, or learned model of its own inference. C06 therefore remains a candidate mechanism. It must be compared with no-monitor, shuffled-monitor, and calibrated confidence/report baselines. If \(q\) adds no out-of-sample predictive or causal value, the recursive-monitor hypothesis fails.

### C07 — PSU two-sheet / cross-dimensional coupling

The state has two sheets with symmetric coupling \(\kappa\), plus an explicit cross-channel matrix \(K\). The implementation makes sheet exchange symmetry testable and allows \(\kappa=0\) ablation. This is a mathematical two-sheet architecture, not evidence for anatomical hemispheres or a physical PSU substrate. The exchange-symmetry test is exact only for exchange-symmetric initial conditions and drives; asymmetric conditions are expected to break trajectory-level equality even when the equations remain equivariant.

### C08 — phenomenal bridge

There is deliberately **no phenomenal coordinate in the simulated state**. Adding an unobservable variable and fitting it to the same operational metrics would be circular. The code exposes an explicit status returning OPEN. A bridge requires a separately specified psychophysical identity/law, independently characterized phenomenology, and risky predictions that distinguish the proposal from IIT, GNWT, recurrent-processing, higher-order, and predictive-processing accounts. Access, report, attention, memory, or monitoring cannot be relabelled as phenomenal experience.

### C05–C08 acceptance gates

- M1: preregister channel definitions and show measurement reliability; test single-channel, full-channel, and channel-shuffled models on held-out data.
- M2: establish whether the monitor tracks calibrated metacognitive accuracy rather than generic prediction error.
- M3: compare symmetric two-sheet, uncoupled, asymmetric, and degree-/capacity-matched null architectures.
- M4: leave phenomenal status OPEN until an independently testable psychophysical bridge is derived; do not infer it from model outputs.

The new unit tests verify dimensions, finite trajectories, exchange-symmetric trajectories under symmetric initial conditions, uncoupled-sheet independence, cross-channel influence, and input validation. They do not test awareness or phenomenal consciousness.
