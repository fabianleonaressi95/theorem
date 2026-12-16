# Q6 coupling: expanded-domain, boundary-residence and partition audit

**Status:** NUMERIC — synthetic point-mass/pinhole model only. No physiological or clinical validation.

**Parent:** PR #1404, `devin/q6-coupling-seed-ablation`.

## Questions

This follow-up separates three possible sources of the observed (1+7+7+49) organization:

1. **Parameter-box dependence:** does the mono-eye event rate and the ANOVA profile persist when all ten parameter intervals are expanded jointly?
2. **Boundary residence:** does the fraction of flight samples near canonical angular boundaries statistically account for some of the association between initial vertical velocity (v_{z0}) and mono-eye events?
3. **Partition dependence:** do the results persist under equal-cardinality alternatives to the canonical per-eye partition?

The parent model functions (`simulate`, `observables`, `lhs`, `boot`, and the certified angular edges) are imported unchanged. No redefinition of the physical model or parent metrics is made.

## Design

- Three seeds: 20261215, 20261216, 20261217.
- 100 trajectories per seed and domain.
- Joint interval expansion factors: 1.0, 1.25, 1.5, 2.0, centered on each original parameter interval.
- At factor 1.0, the LHS seed is exactly the parent seed, allowing a matched-design baseline.
- Uncertainty unit: trajectory; 3,000 bootstrap replicates using the parent's `boot`.
- Boundary residence: fraction of sampled flight time within 0.01 rad of either an absolute-horizontal certified cut or the vertical-sign boundary (v=0). The union across eyes is measured per sample, not by averaging eye-level fractions.

### Three equal-cardinality partitions

Each eye has exactly eight labels, so each binocular product has 64 states:

1. **Canonical:** four absolute-horizontal bands crossed with vertical sign.
2. **Axis-swapped:** four absolute-vertical bands crossed with horizontal sign.
3. **Polar octants:** eight equal angular sectors in the tangent ((h,v))-plane.

For each partition, the audit records left-only, right-only, both-eye and single-eye transition rates, transition counts, and the same four-way (V_0,V_L,V_R,V_M) ANOVA projection energies on the 64-state product.

Equal cardinality does not imply equal area under the empirical observation distribution. Therefore the alternatives are sensitivity controls, not interchangeable geometric constructions.

## Boundary-residence path diagnostic

For each domain, standardized linear path coefficients are reported for:

- (v_{z0}ightarrow) boundary residence;
- boundary residence (ightarrow) canonical mono-eye event rate, adjusted for (v_{z0});
- total and direct (v_{z0}) coefficients;
- product (a b) and direct-coefficient attenuation.

Trajectory bootstrap intervals quantify sampling variability. This is a **descriptive mediation diagnostic**, not causal mediation: the design is observational over jointly sampled parameters, residence is measured from the same simulated trajectory, and unmeasured model dependencies remain.

## Interpretation rules

- A stable profile across these four joint domains supports robustness only over the tested domains, not universality.
- A strong residence association and attenuation of the (v_{z0}) coefficient are consistent with the proposed boundary-dwell mechanism, but do not prove it.
- A partition-sensitive profile means the numerical rates depend on the encoding; it does not invalidate the abstract 8×8 product state space.
- No outcome from this synthetic model is evidence about human fusion, Panum's area, clinical stereopsis, or actual ocular physiology.

## Reproduction

```bash
python3 -m pip install numpy pytest
python3 -m pytest -q tests/test_q6_coupling_domain_residence.py
python3 scripts/audit_q6_coupling_domain_residence.py
```

The full deterministic run writes `audits/Q6_COUPLING_DOMAIN_RESIDENCE.json`.
