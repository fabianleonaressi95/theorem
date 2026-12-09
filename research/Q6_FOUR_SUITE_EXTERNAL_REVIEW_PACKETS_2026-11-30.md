# External independent review packets — Q6 four-suite mathematical audit

**Target dossier:** research/Q6_FOUR_SUITE_MATHEMATICAL_AUDIT_2026-11-30.md  
**Repository:** fabianleonaressi95/theorem  
**Baseline:** PR #631 and PR #633 merged; review the exact current main commit and the dossier blob SHA, not a remembered draft.

## Rules common to all reviewers

- Do not assume the tests are mathematically correct because CI is green.
- Do not infer a theorem from a unit test.
- For every objection, cite the exact equation, code path and test ID.
- Distinguish a mathematical error, an implementation bug, a missing assumption, an inadequate test and a merely stylistic concern.
- Give counterexamples, not only general warnings.
- Never upgrade a numerical or physical claim beyond the available evidence.
- Return a structured report with: claim; verdict (correct/conditional/incorrect/underspecified); hypotheses; derivation or counterexample; relevant primary source/DOI; proposed fix; new regression test.
- Record model name/version, date, exact prompt, reviewed commit SHA and response. No reviewer should be represented as having signed off until its report is actually received.

---

## 1. Gemini — independent proof referee: Q6 cubical topology and Hodge

Review only Part I of the dossier and the following source files:
- audits/q6_face_cochain_green_kubo.py
- scripts/q6_dynamical_monitor.py (q6_boundaries, hodge_features)
- tests/test_q6_hgk_monitoring_suite.py (Q6-01..10)

Tasks:
1. Re-derive N_k=binom(6,k)2^(6-k) and verify the 64/192/240/160 counts.
2. Prove the cubical boundary formula squares to zero, with all orientation signs explicit.
3. Independently derive ranks 63,129,111 from the tensor-product interval chain complex and the Künneth theorem. State coefficient ring/field assumptions and distinguish rational rank from integral homology/torsion.
4. Verify that β2=111 belongs to the 2-skeleton, while the full cube has β2=0 because rank B3=111.
5. Prove the orthogonal Hodge decomposition and PSD identity for Δ1.
6. Verify orientation reversal B1'=B1 S, B2'=S B2 and Δ1'=S Δ1 S.
7. Check whether the SVD tolerances and NumPy rank calls can ever contradict the exact certificate; propose a robust test contract.
8. Inspect the masked-face example and characterize which masks can create harmonic 1-cochains.

Deliver:
- A proof audit table, line-by-line corrections to Part I, and at least three adversarial test ideas.
- Any external theorem citation must include DOI and exact theorem/page/section if available.

---

## 2. Claude — code-to-mathematics audit: EDMD, normalizers and monitoring

Review Parts III and IV against:
- scripts/q6_dynamical_monitor.py
- scripts/q6_monitoring_validation.py
- tests/test_q6_dynamical_monitor.py
- tests/test_q6_monitoring_validation.py
- tests/test_q6_hgk_monitoring_suite.py

Tasks:
1. Derive the EDMD ridge normal equations from the stated objective. Check row/column conventions, transpose of K, left eigenvectors and controlled-input residual.
2. Verify chronological train/held-out slicing and identify all overlap/memory leakage routes. Determine the exact purge-gap rule required by the 500/504-dimensional feature pipeline.
3. Check robust MAD/IQR factors, floor semantics, pooled residual quantiles and load-bin shrinkage. Identify all edge cases (ties, constant channels, duplicate quantile edges, empty/sparse bins).
4. Prove the alarm latch recurrence is prefix-causal. Then inspect whether upstream feature extraction and normalization satisfy the same property.
5. Audit FPR/FAR/TTD/lead definitions, episode merging, event-name uniqueness, dt validation and same-length timestamp misalignment.
6. Determine whether empirical validation quantiles can guarantee the target FPR. If not, specify a conformal or block-conformal alternative with exact assumptions.
7. Check whether channel attribution shares can be misread as causal attribution and whether the bounded Koopman score can be mistaken for probability.
8. Return executable minimal counterexamples for every bug found.

Deliver:
- A prioritized bug list (critical/high/medium/low).
- Suggested patch diffs or pseudocode.
- Tests that fail on current main and pass after the patch.
- No changes to the repo unless explicitly asked in a separate implementation task.

---

## 3. Perplexity — literature and citation-context audit

Review Part VI and independently research the literature using publisher/DOI records and primary papers.

Required topics:
- Cellular Hodge decomposition on finite cell complexes; chain-complex Hilbert spaces; combinatorial vs geometric Hodge Laplacians.
- Green–Kubo shear viscosity, stress tensor conventions (intensive pressure vs extensive momentum flux), equilibrium/linear response, finite-time truncation and plateau estimation.
- Moving-block bootstrap, circular block bootstrap and stationary bootstrap; assumptions on stationarity, mixing and block-length asymptotics.
- EDMD as Galerkin approximation of Koopman; sampling/ergodicity and dictionary approximation assumptions; residual-based validation versus formal residual DMD.
- Time-series anomaly evaluation: window FPR versus event FAR, point adjustment pitfalls, event detection delay and threshold calibration under temporal dependence.

For each source:
- Full authors/title/venue/year/pages/DOI.
- Primary publisher or author-hosted paper link.
- Exact theorem/equation/page supporting the dossier claim.
- Hypotheses and scope limitations.
- Mark whether it supports, qualifies or contradicts the current wording.

Do not cite search snippets as the final evidence. Open the source and verify the actual paper. Flag any incorrect title, author, year or DOI in the draft.

Deliver a literature matrix and a corrected BibTeX list.

---

## 4. Grok — adversarial mathematical and statistical red team

Treat all four components as potentially wrong. Construct explicit counterexamples and stress cases.

Required attacks:
1. Q6: orientation sign mistakes, duplicate/missing cells, face masks that alter homology, near-singular weighted Hodge stars and rank-tolerance instability.
2. GK: linear drift, logarithmic/slow drift, oscillatory tails, negative long-time correlations, nonstationarity, insufficient burn-in, wrong intensive/extensive stress convention, tensor anisotropy hidden by averaging.
3. Bootstrap: dependence longer than block size, structural breaks, heavy tails, circular wrap artefacts, block length near n, false confidence from a stable cumulative curve.
4. EDMD: ill-conditioned Gram matrices, nonnormal K, nearly defective eigenvalues, dictionary misspecification, partial observability, forced dynamics with omitted input, overlapping windows across train/test.
5. MON: same-length channels with shifted timestamps, future leakage through smoothing/normalization, duplicate event names, zero/negative dt, thresholds NaN/Inf, false-alarm episode boundary edge cases, class imbalance and unseen distribution shift.
6. Semantics: any path that turns an anomaly score or channel share into a proof of attack, block invalidity or consensus failure.

Deliver:
- Minimal numeric counterexample for each failure.
- Whether it falsifies a theorem, a code claim, a test claim or only a deployment assumption.
- A severity-ranked red-team report and regression-test specifications.

---

## 5. Devin — implementation and integration reviewer

Review the dossier and current source, then implement only confirmed code defects in a separate branch/PR.

Priority sequence:
1. Add a regression for the late linear-drift false plateau and decide whether the plateau rule must reject it or explicitly downgrade its status.
2. Correct the plateau report naming/documentation so its bootstrap interval is not represented as a confidence interval for the asymptotic viscosity.
3. Add explicit timestamp/window-ID alignment to Hodge/GK/Koopman comparison.
4. Add end-to-end future-perturbation tests for the entire feature pipeline, not only the alarm latch.
5. Add a purged EDMD split or a documented pre-split transition API.
6. Add strict validation for event uniqueness, finite thresholds, positive dt and merge_gap.
7. Decide whether stress input needs a typed metadata object; preserve backward compatibility only if the physical limitations remain unmistakable.
8. Run the entire q6-dynamical-monitor workflow with the current NumPy version and record commit/run IDs.

Do not change the mathematical meaning of Q6 counts/ranks, conflate Hodge with cryptographic validity, or call ledger memory physical viscosity. Open a PR and leave it unmerged for independent review.

---

## Review reconciliation

The integrator must build a claim matrix with one row per theorem/implementation claim and columns:
- Dossier equation/section
- Source path and line range
- Test ID(s)
- Gemini verdict
- Claude verdict
- Perplexity source verdict
- Grok counterexample
- Devin patch/test status
- Final classification (proved / exact certificate / numerical regression / statistical diagnostic / physical validation / open)

Disagreements must remain visible until resolved. A majority vote among language models is not a mathematical proof. Final acceptance requires the derivation, exact/numerical reproducibility and source-level audit to agree.

---

## 6. Self-contained dispatch prompts (no repository access)

Claude, Perplexity and Grok cannot clone `fabianleonaressi95/theorem`.
For those reviewers, use the pre-built self-contained prompt files in this
same directory instead of the repo-relative instructions in sections
2–4. Each file embeds everything the reviewer needs (code bundle or
bibliography) so it can be pasted verbatim into the model's chat.

| Reviewer | Prompt file | Contents embedded |
|---|---|---|
| Claude | `research/Q6_REVIEW_PROMPT_CLAUDE_2026-11-30.md` | Full role brief + verbatim code bundle: `q6_dynamical_monitor.py`, `q6_monitoring_validation.py`, all three test files, `audits/q6_face_cochain_green_kubo.py` |
| Grok | `research/Q6_REVIEW_PROMPT_GROK_2026-11-30.md` | Red-team brief + same code bundle + full audit dossier |
| Perplexity | `research/Q6_REVIEW_PROMPT_PERPLEXITY_2026-11-30.md` | Literature-claim list + the dossier's DOI crosswalk section |

Dispatch instructions for the operator:

1. Open the prompt file, copy the ENTIRE contents, paste into the model.
2. Save the model's complete response verbatim (do not paraphrase) to
   `research/reviews/<model>_<YYYY-MM-DD>.md`.
3. Record in the reconciliation matrix: model name/version, response date,
   prompt file SHA-256 (`sha256sum research/Q6_REVIEW_PROMPT_*.md`), and
   the reviewed source commit (`git rev-parse HEAD` on `main` at dispatch
   time — note the embedded bundle corresponds to the commit recorded in
   the dossier header).
4. If `main` advances after dispatch, regenerate the bundle: the prompt
   files are snapshots, not living documents.

Gemini and Devin retain repo access and should follow sections 1 and 5
respectively; their prompts need no embedded bundle.
