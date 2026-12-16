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


## First completed run (GitHub Actions)

Run `49800931280` completed successfully: compile passed, all six unit tests passed, the full 4-domain × 3-seed × 100-trajectory audit completed, and the JSON artifact was uploaded. The recorded head for this run predates the later CI matrix refactor; the scientific audit code and all three partition definitions were already present, including the full XOR displacement-state correction.

| Joint interval factor | Canonical mono-eye rate | 95% trajectory-bootstrap CI | Boundary-union residence | 95% CI |
|---:|---:|---:|---:|---:|
| 1.00 | 1.0262% | 0.9923–1.0609% | 12.5008% | 11.3840–13.6969% |
| 1.25 | 1.0623% | 1.0222–1.1030% | 14.9460% | 13.3642–16.6628% |
| 1.50 | 1.0612% | 1.0179–1.1087% | 16.6986% | 15.0187–18.5539% |
| 2.00 | 1.0817% | 1.0293–1.1351% | 15.5086% | 14.2682–16.8523% |

The canonical mono-eye rate changes only modestly across the tested joint expansions; the intervals overlap. Boundary residence rises through factor 1.5 and then falls at factor 2.0, so it is **not monotone in domain width**.

### Residence-path diagnostic

At factor 1.0, the standardized indirect product (a b=-0.00366), with 95% bootstrap CI ([-0.01920,0.00690]); both component paths include zero, and direct-coefficient attenuation is about 0.6% (CI also includes zero). At factors 1.25 and 2.0 the indirect-product intervals exclude zero, with estimated attenuation about 3.3% and 6.4%; at factor 1.5 the interval again includes zero. The direct (v_{z0}) coefficient remains large in magnitude throughout.

**Conclusion:** boundary residence is a plausible partial pathway in some expanded boxes, but the pattern is not consistent enough to establish mediation. The (v_{z0}) association is not explained away by the measured dwell fraction.

### Partition comparison

Across all four domains, the three encodings yield similar (V_0,V_L,V_R,V_M) energy profiles (approximately 1.59%, 11.02–11.04%, 11.02–11.04%, and 76.32–76.38%). The mono-eye rate is more encoding-sensitive: polar-octant values are lower than canonical values, especially at factor 2.0 (0.8583% vs 1.0817%); the axis-swapped control is also generally lower.

A crucial algebraic limitation: **the dimensions (1+7+7+49) are forced by any eight-state-per-eye product**,
`\(\mathbb R^8=\mathbf 1\oplus\mathbf 1^\perp\)` and
`\(\mathbb R^8\otimes\mathbb R^8=(1\otimes1)\oplus(7\otimes1)\oplus(1\otimes7)\oplus(7\otimes7)\)`.
Therefore equal-cardinality partition controls cannot establish that this dimension split is uniquely Q6-specific. What they test is whether the *measured transition statistics and projection energies* are sensitive to the chosen encoding.

**Overall status:** NUMERIC synthetic-model robustness within the tested parameter domains. The data support a stable broad ANOVA profile, modest partition dependence of mono-eye event rates, and only conditional evidence for a boundary-residence pathway. They do not prove a universal or physiological (1+7+7+49) law.
