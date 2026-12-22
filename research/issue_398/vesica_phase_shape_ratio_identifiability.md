# Vesica phase invariants and the golden/Jessen shape-ratio coordinate

**Purpose.** Determine what can and cannot be inferred about the Coxeter–Stott shape ratio
\[
\rho=\frac{\max(t,1-t)}{\min(t,1-t)}\in[1,\infty)
\]
from the current T142/T101 phase information, without inserting the golden ratio by hand.

## 1. Data actually available

T142 supplies a cyclic six-state label set
\[
1,-\omega^2,\omega,-1,\omega^2,-\omega,
\qquad \omega=e^{2\pi i/3},
\]
with trigram labels \((1,3,2,6,4,5)\). This is an exact regular hexagon in the complex unit circle. T101 supplies eight panel labels/sign triples, and its six-state restriction is an induced \(C_6\) in the panel-contact graph \(Q_3\), omitting the antipodal pair \(000,111\).

The phase-to-frame note also records two measured phase families \(\theta_t^+,\theta_t^-\) and a circle-registration model
\[
\theta^-_{t\oplus7}=\sigma\theta_t^++\chi\pmod{2\pi},
\qquad \sigma\in\{+1,-1\}.
\]
At present these are phase observables and labels; no measured multi-configuration map from them to Stachel's \(t\), \(\tau\), or Gray pseudo-arclength is supplied.

## 2. What is exactly phase-invariant

For a cyclically ordered phase list \(\theta_0,\ldots,\theta_{n-1}\), define wrapped increments
\[
\delta_i=\operatorname{wrap}_{[0,2\pi)}(\theta_{i+1}-\theta_i),
\quad \theta_n=\theta_0.
\]
The multiset of increments is invariant under a common angular offset. Reversing the orientation reverses their cyclic order (and changes each increment to the corresponding reversed gap). Thus gap data remove the arbitrary angular origin, while retaining shape information about the phase configuration.

For the ideal T142 six roots, all six gaps equal \(\pi/3\), the first complex moment vanishes,
\[
\sum_{k=0}^5 e^{2\pi i k/6}=0,
\]
and the sixth moment equals six,
\[
\sum_{k=0}^5 e^{6(2\pi i k/6)}=6.
\]
These are exact properties of the six-state label cycle. They do **not** establish that the measured phases on the two physical circles are equally spaced.

## 3. Identifiability obstruction

No function \(F\) from the current static phase labels to \(\rho\) is determined by the documented structure alone. The same six-state labels, same eight panel labels, and same circle-registration relation can be paired with any admissible shape-ratio value \(\rho\), unless a further equation links the measured phases to the mechanical configuration.

This is not a claim that a physical calibration cannot exist. It says the calibration is additional data/model, not a consequence of the discrete incidence map.

Even synchronized finite observations \((s_i,\theta_i)\) do not identify an unrestricted smooth calibration uniquely. If \(f\) interpolates them, then
\[
f_c(s)=f(s)+c\prod_i(s-s_i)^2
\]
interpolates the same observations for every \(c\); for sufficiently small \(c\), regularity/monotonicity can also be retained where \(f'\) is bounded away from zero.

## 4. A defensible calibration strategy

The next experiment must record, for each mechanically tracked configuration \(k\):

1. branch identifier and Gray pseudo-arclength \(s_k\);
2. the full joint coordinates (or an independently reconstructed rigid configuration);
3. all required \(\theta^+_{t,k},\theta^-_{t,k}\), their uncertainties, and the registration \((\sigma,\chi)\);
4. panel orientation and the T101/T142 label correspondence;
5. held-out configurations not used for fitting.

Then construct rotation-invariant circular-gap or Fourier descriptors from the measured phase arrays. Fit a low-dimensional, mechanically motivated model
\[
(\text{phase descriptors})\longmapsto t
\longmapsto (\rho,\tau_-,\tau_+),
\]
with \(\rho=\max(t,1-t)/\min(t,1-t)\) and the exact two-branch Stachel formulas from `jessen_golden_cosine_audit.md`. Validate on held-out configurations and report uncertainty. Do not equate pseudo-arclength with physical time.

The golden landmark is a **test point**, not a fitted prior: the calibration should recover \(\rho=\Phi\) only if the independent geometry/joint data indicate the regular-icosahedral configuration. The Jessen landmark similarly tests \(\rho=2\).

## 5. Evidence ledger

| Claim | Status |
|---|---|
| T142 six labels form the regular complex sixth roots | **EXACT_COMBINATORIAL / ALGEBRAIC** |
| T101 six-state restriction is an induced \(C_6\) in panel-contact \(Q_3\) | **EXACT_COMBINATORIAL** |
| Circular gaps are invariant under global phase-origin shift | **EXACT** |
| Static labels plus registration determine \(\rho\) | **NOT IDENTIFIABLE from current data** |
| A low-dimensional physical phase-to-\(t\) calibration exists | **OPEN** |
| Calibration recovers golden/Jessen landmarks on measured configurations | **OPEN / TESTABLE** |

## 6. Reproduction

\`\`\`bash
python -m unittest tests.test_issue398_phase_shape_ratio -v
\`\`\`

This test checks the exact regular-sixth-root identities and the invariance of circular gaps. It is a regression test for the mathematical bookkeeping, not a physical calibration or formal proof-assistant certificate.
