# Q6 binocular coupling stability — 100-trajectory Latin-hypercube audit

**Script:** `scripts/audit_q6_coupling_stability.py`  
**Output:** `audits/Q6_COUPLING_STABILITY.json`  
**Design seed:** `20261215`  
**Status:** **NUMERIC — synthetic model only; not physiological validation**

## 1. Question

The previous #1398 ensemble showed nonzero mono-eye events and ANOVA components, but contained only a handful of hand-designed trajectories. This audit asks whether those findings persist across a larger, systematically sampled parameter ensemble.

The unit of replication is the **trajectory**, not an individual time step. Confidence intervals are bootstrap intervals over 100 trajectories; time samples are not pooled as if independent.

## 2. Design

A deterministic NumPy Latin hypercube samples 100 trajectories over ten independent parameter dimensions. Every one of the 100 strata is occupied exactly once in each dimension.

| Parameter | Range |
|---|---:|
| Initial lateral offset y0 | [-1.5, 1.5] m |
| Initial height z0 | [0.8, 1.8] m |
| Initial forward velocity vx0 | [14, 20] m/s |
| Initial lateral velocity vy0 | [-3, 3] m/s |
| Initial vertical velocity vz0 | [5, 11] m/s |
| Vertical spin omega_z | [-25, 25] rad/s |
| Eye separation | [0.055, 0.075] m |
| Eye height | [1.50, 1.70] m |
| Right-eye lateral offset | [-0.010, 0.010] m |
| Right-eye vertical offset | [-0.030, 0.030] m |

The point-mass model retains the drag and Magnus terms used in #1398, with spin decay 0.4/s. Pinhole observations are sampled at dt=0.002 s until ground intersection (z≤R) or 2.5 s, whichever occurs first.

The certified quantization retains the three original angular cuts. L4 splits all four bands, including the outer band, giving 8 bands, 16 zones per eye and 256 binocular pair states.

## 3. Results

### L1 — continuous binocular correlations

| Observable | Mean correlation | Median | 10th–90th percentile | 95% bootstrap CI for mean |
|---|---:|---:|---:|---:|
| Horizontal increments Δh | 0.9541 | 0.9990 | 0.9731–0.9997 | 0.8986–0.9935 |
| Vertical increments Δv | 0.9977 | 0.9996 | 0.9931–1.0000 | 0.9968–0.9986 |

The median correlations are high, but horizontal correlation is not universal: 2/100 trajectories have negative horizontal correlation, and the minimum is -0.866. Therefore the correct statement is strong typical correlation within this parameter box, not a universal identity of binocular motion.

### L2 — certified 8-zone event partition

| Quantity | Mean rate | 95% bootstrap CI |
|---|---:|---:|
| Single-eye events (7L+7R) | 1.029% | 0.969–1.090% |
| 7L | 0.513% | 0.483–0.542% |
| 7R | 0.516% | 0.487–0.544% |
| Both-eye events (49) | 0.0638% | 0.0459–0.0814% |

All 100 trajectories contain at least one L2 single-eye event. The paired difference 7L−7R has mean -0.00369 percentage points and a 95% bootstrap interval spanning zero (approximately -0.0128 to +0.00536 percentage points). The marginal rates are therefore balanced at ensemble level, but this does not establish temporal pairing or a dynamical law.

Each trajectory contains 5–10 nonzero L2 change steps. The sample is larger than #1398, but individual trajectories still have sparse transitions.

### L3 — true ANOVA projections on R⁶⁴

The full d-histogram includes the large persistence atom d=0.

| Component | Mean energy, full histogram | 95% bootstrap CI |
|---|---:|---:|
| V0 | 1.597% | 1.596–1.599% |
| VL | 11.034% | 11.028–11.040% |
| VR | 11.033% | 11.027–11.039% |
| VM | 76.336% | 76.323–76.350% |

Conditioning on d≠0 changes the distribution:

| Component | Mean energy, d≠0 | 95% bootstrap CI |
|---|---:|---:|
| V0 | 8.524% | 8.351–8.684% |
| VL | 13.743% | 13.250–14.215% |
| VR | 13.567% | 13.079–14.004% |
| VM | 64.167% | 63.199–65.235% |

The full-histogram values are remarkably stable inside this particular model and parameter box. The conditional values are less concentrated, as expected from sparse nonzero transitions. The paired VL−VR bootstrap interval includes zero; no statistically resolved left/right energy asymmetry is established.

### L4 — refined 16-zone resolution

| Quantity | Mean rate | 95% bootstrap CI |
|---|---:|---:|
| Single-eye events | 1.856% | 1.763–1.946% |
| Both-eye events | 0.1068% | 0.0829–0.1320% |

All 100 trajectories contain at least one L4 single-eye event. The mean L4 single-eye rate is about 1.80 times the L2 rate in this ensemble. This is a model- and resolution-specific effect, not a physiological correction factor.

## 4. Exploratory parameter sensitivity

Descriptive Pearson correlations with the single-eye event rate suggest the strongest association in this one LHS design is with initial vertical velocity (L2: -0.639; L4: -0.640), followed by the right-eye lateral offset (L2: +0.223; L4: +0.179). These are unadjusted exploratory associations, not causal effects or partial regression coefficients. They motivate controlled one-factor and factorial follow-ups.

## 5. Interpretation

1. **The nonzero mono-eye sectors are not a peculiarity of the seven hand-picked trajectories in #1398.** They occur in all 100 trajectories under the sampled parameter box.
2. **The approximate 11/11/76 full-histogram ANOVA pattern is stable within this design.** However, its stability is partly tied to the persistence mass and the fixed encoding/model.
3. **Conditioned on nonzero changes, VL and VR are each around 13–14%, with VM around 64%.** These are empirical summaries, not invariant constants.
4. **Finer quantization increases the observed single-eye event rate.** The average increase is about 1.80× here, with no claim of universality.
5. **Continuous horizontal binocular correlation is usually high but not universal.** Two trajectories reverse its sign.

## 6. Limitations and next test

- This is a synthetic point-mass/pinhole model, not an anatomical or physiological eye model.
- Only one deterministic LHS seed is used. Repeat-seed stability remains OPEN.
- Bootstrap intervals quantify trajectory-sampling uncertainty conditional on the chosen parameter ranges; they do not capture model uncertainty.
- The nonzero transition count remains 5–10 per trajectory; conditional ANOVA energies are still based on sparse event histograms.
- Parameter-response correlations are descriptive and unadjusted.

**Next discriminating experiment:** repeat the design with at least two additional independent LHS seeds, then run targeted factorial sweeps around the strongest exploratory associations (vz0 and right-eye lateral offset), keeping the certified encoding fixed. Compare L2/L4 event rates and conditional ANOVA energies before changing the physical model.

## 7. Reproduction

```bash
python3 scripts/audit_q6_coupling_stability.py
```

The script uses only NumPy and the Python standard library. The JSON records the seed, parameter ranges, LHS stratum checks, bootstrap settings, aggregate summaries, paired differences, and descriptive sensitivity diagnostics.
