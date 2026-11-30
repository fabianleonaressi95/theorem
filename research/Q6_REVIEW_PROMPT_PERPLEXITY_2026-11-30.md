# SELF-CONTAINED LITERATURE AUDIT PROMPT — paste this entire file into Perplexity

You are a citation auditor. You do NOT have repository access. Verify every
bibliographic claim below against publisher records and primary papers —
open the actual papers, do not rely on search snippets.

## Claims made by the audit dossier (verify each)

The dossier `research/Q6_FOUR_SUITE_MATHEMATICAL_AUDIT_2026-11-30.md`
(asserted in the repo, not embedded here) relies on these literature
positions. For EACH, find the correct primary source with full bibliographic
data and DOI, and state whether the source supports, qualifies, or
contradicts the claim:

1. Cellular Hodge decomposition / Hodge Laplacian on finite cell
   complexes and cubical complexes — who first defined it, what are the
   standard references (e.g., Dodziuk; Horak–Jost; Lim; Jiang–Lim–Yao–Ye
   HodgeRank)? Distinguish combinatorial vs geometric Hodge Laplacian.
2. Green–Kubo formula for shear viscosity: original Green (1954) and
   Kubo (1957) papers; correct stress-tensor convention (irving-kirkwood
   vs pressure tensor); conditions (equilibrium, thermodynamic limit,
   infinite-time limit, plateau requirement); finite-time truncation bias.
3. Moving-block bootstrap and circular block bootstrap for dependent
   data: original references (Kunsch 1989; Liu–Singh 1992; Politis–Romano
   stationary bootstrap); stationarity/mixing assumptions; block-length
   selection theory.
4. EDMD / Koopman operator approximation: Williams–Kevrekidis–Rowley
   2015 (DOI?), Mezic 2005/2013, the fact that EDMD is a Galerkin
   projection and its convergence requires dictionary density/ergodicity;
   residual DMD (ResDMD) literature if relevant.
5. Time-series anomaly detection metrics: point-adjustment problem in
   TSB-AD / related benchmarks; event-based FPR vs FAR vs TTD definitions
   in the literature; threshold calibration under temporal dependence
   (e.g., conformal inference for time series — Tibshirani et al.?).
6. Any claim in the dossier citing "De Aquino" variable
   xi_DA = Δp/(m_i0 c), F_DA(xi) = 3 - 2 sqrt(1+xi^2): verify the primary
   source (De Aquino, arXiv physics/0212033 and related) and whether the
   zero at xi = sqrt(5)/2 is correct as stated.

## Also embedded below for context
`audits/q6_face_cochain_green_kubo.py` is NOT needed — this is a pure
literature task; ignore any code.

## Output format (mandatory)

- Literature matrix: claim | verdict (supported/qualified/contradicted/
  source-not-found) | full citation (authors, title, venue, year, pages,
  DOI) | publisher/primary link | exact theorem/equation/page | scope limits.
- Flag every WRONG or unverifiable citation in the dossier draft.
- Corrected BibTeX list.
- State model name/version and date.

## Bibliography already claimed by the dossier (verify each DOI)

8. **Event schema:** validate unique event names, bounds, positive dt_seconds, nonnegative merge gap and finite thresholds. Define whether false-alarm episodes are attributed by their onset regime or by any overlap with normal windows; test an alarm episode that crosses a perturbation/normal boundary.
9. **Exact ranks:** keep the Fraction-based exact audit as the certificate; do not elevate NumPy rank output to an exact theorem.
10. **Downstream semantics:** maintain the invariant anomaly detection ≠ attack attribution ≠ proof of violation ≠ ledger validity.

---

# VI. Literature crosswalk (DOI-first)

1. **Cellular Hodge decomposition:** Hansen & Ghrist, *Toward a spectral theory of cellular sheaves*, Journal of Applied and Computational Topology (2019), DOI https://doi.org/10.1007/s41468-019-00038-7. Supports the finite-dimensional Hilbert chain-complex decomposition and harmonic representatives. The Q6 proof above specializes the theorem to the ordinary cellular complex with Euclidean inner products.
2. **Hodge/combinatorial Laplacians:** Ribando-Gros et al., *Combinatorial and Hodge Laplacians: Similarities and Differences*, SIAM Review 66 (2024), DOI https://doi.org/10.1137/22M1482299. Important distinction: a purely combinatorial Laplacian uses incidence data; geometric Hodge stars/weights encode metric information. The present Q6 matrices use the standard unweighted Euclidean cell basis.
3. **Linear response:** R. Kubo, *Statistical-Mechanical Theory of Irreversible Processes. I*, Journal of the Physical Society of Japan 12 (1957), DOI https://doi.org/10.1143/JPSJ.12.570. Foundational response/correlation framework.
4. **Viscosity Green–Kubo:** Ryckaert, Bellemans, Ciccotti & Paolini, *Evaluation of transport coefficients of simple fluids by molecular dynamics: Comparison of Green–Kubo and nonequilibrium approaches for shear viscosity*, Physical Review A 39(1) (1989), 259–267, DOI https://doi.org/10.1103/PhysRevA.39.259. Provides an independent NEMD comparison under a sufficiently small velocity gradient/linear-response regime.
5. **Cumulative viscosity plateaus:** *Sampling the Bulk Viscosity of Water with Molecular Dynamics Simulation in the Canonical Ensemble*, Journal of Physical Chemistry B (2023), DOI https://doi.org/10.1021/acs.jpcb.2c06035. Explicitly describes stress-tensor autocorrelation, cumulative integrals and finite-time plateau selection; useful for checking the physical observable and plateau interpretation.
6. **Moving-block bootstrap:** H. R. Künsch, *The Jackknife and the Bootstrap for General Stationary Observations*, Annals of Statistics 17 (1989), 1217–1241, DOI https://doi.org/10.1214/aos/1176347265. Consistency requires assumptions and a block-length regime; fixed finite block sizes alone are not a theorem.
7. **Stationary bootstrap alternative:** Politis & Romano, *The Stationary Bootstrap*, JASA 89 (1994), 1303–1313, DOI https://doi.org/10.1080/01621459.1994.10476870. Useful alternative when random block lengths and conditional stationarity are desired.
8. **EDMD:** Williams, Kevrekidis & Rowley, *A Data–Driven Approximation of the Koopman Operator: Extending Dynamic Mode Decomposition*, Journal of Nonlinear Science 25 (2015), 1307–1346, DOI https://doi.org/10.1007/s00332-015-9258-5. Establishes the Galerkin/sampling interpretation and highlights limitations from incomplete observables.
9. **EDMD convergence:** Korda & Mezić, *On Convergence of Extended Dynamic Mode Decomposition to the Koopman Operator*, Journal of Nonlinear Science 28(2) (2018), 687–710, DOI https://doi.org/10.1007/s00332-017-9423-0. Convergence statements depend on sampling and approximation hypotheses; they are not automatic for a fixed arbitrary dictionary.
10. **Anomaly metric selection:** Sørbø & Ruocco, *Navigating the metric maze: a taxonomy of evaluation metrics for time series anomaly detection*, Data Mining and Knowledge Discovery 38 (2024), 1027–1068 (published online 18 November 2023), DOI https://doi.org/10.1007/s10618-023-00988-8. Supports the need to distinguish event/window metrics and to choose metrics according to task semantics.

**Bibliographic verification status:** DOI and publisher/index records were located for the sources above. This is not yet a full text-by-text citation-context audit. The external literature reviewer must check theorem statements, assumptions and page/equation numbers against the full papers before publication.

---

# VII. Reproducibility and source mapping

Primary implementation:
- scripts/q6_dynamical_monitor.py
- scripts/q6_monitoring_validation.py
- audits/q6_face_cochain_green_kubo.py
- models/qc_chain_hodge.py

Regression suites:
- tests/test_q6_dynamical_monitor.py
- tests/test_q6_monitoring_validation.py
- tests/test_q6_hgk_monitoring_suite.py

CI:
- .github/workflows/q6-dynamical-monitor.yml

PR #633 is merged (merge commit eb4f4136bf403bee6acb6ac525bd32c0307b3d3b). Its head commit f9435b6627bebc30e4b33f88fb548ba71b4f329c has a successful q6-dynamical-monitor check (Actions run 46446186144). GitHub Actions run 46446186144 was inspected directly: NumPy 2.5.5 / Python 3.12.16; 51 passed in 2.59 s.
