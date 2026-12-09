# Q6 Fabric benchmark: AIC/BIC and Monte Carlo audit

**Date:** 2026-12-06  
**Input:** \`q6-fabric-benchmark-results.zip\` on \`main\`  
**Payload:** \`q6_fabric_results.csv\` (25 topology/workload cells; 512 flows per cell)

## Scope and evidence status

This is an analysis of the benchmark's **reported aggregate cell summaries**. It is not a re-simulation of the network and does not have the 512 individual flow latencies. Therefore:
- AIC/BIC compare descriptive regression models over 25 aggregate observations; they do not establish causal effects or flow-level statistical significance.
- Monte Carlo varies the unknown mixture of the five workload classes. It quantifies sensitivity to workload composition, **not** sampling error in the underlying flow latencies.
- The workload named \`gather-broadcast-proxy\` is retained under that name; it must not be silently relabelled as a full all-reduce/gather-broadcast implementation.

## 1. AIC/BIC model comparison

Primary response: \(y=\log(\text{mean latency in cycles})\). Gaussian OLS models:

| Model | Formula | Parameters incl. variance |
|---|---|---:|
| Null | intercept | 2 |
| Topology | topology factor | 6 |
| Workload | workload-pattern factor | 6 |
| Additive | topology + workload-pattern | 10 |

The saturated topology-by-pattern interaction has 25 fitted mean parameters for 25 observations (zero residual degrees of freedom). Its near-zero residual sum of squares makes AIC/BIC degenerate; it is deliberately excluded from model selection.

### Mean latency

| Model | AIC | BIC | \(R^2\) |
|---|---:|---:|---:|
| Null | 104.442 | 106.880 | 0.0000 |
| Topology only | 104.988 | 112.301 | 0.2578 |
| Workload only | 91.369 | 98.682 | 0.5695 |
| **Additive** | **76.527** | **88.716** | **0.8274** |

Akaike weights among these four candidate models: null <0.0001, topology <0.0001, workload 0.0006, additive 0.9994. BIC weights: null 0.0001, topology <0.0001, workload 0.0068, additive 0.9931.

### Throughput cross-check

Using \(y=\log(\text{throughput})\) as response:

| Model | AIC | BIC | \(R^2\) |
|---|---:|---:|---:|
| Null | 108.739 | 111.177 | 0.0000 |
| Topology only | 110.445 | 117.758 | 0.2226 |
| Workload only | 93.228 | 100.542 | 0.6095 |
| **Additive** | **80.127** | **92.316** | **0.8321** |

**Interpretation:** workload class explains more of the observed variation than topology alone. The additive model is strongly preferred among the non-saturated candidates. This is descriptive model selection on a small, balanced table, not a population-level inferential result.

## 2. Per-workload latency winners

| Workload | Lowest mean latency | Q6-K64-direct mean latency |
|---|---|---:|
| uniform | FatTree-1to1 | 7.4238 |
| hotspot | Q6-K64-direct | 29.6289 |
| all-to-all-permutation | FatTree-1to1 | 8.2969 |
| nearest-neighbour | Torus-16x16x16 | 1.8750 |
| gather-broadcast-proxy | Q6-C8-direct | 37.5117 |

Q6-K64-direct is not the best in every workload. Relative to the best competitor, it is 18.8% slower in uniform traffic, 22.2% slower in all-to-all permutation and 87.5% slower in nearest-neighbour traffic. It is the winner for hotspot traffic and is close to Q6-C8-direct for gather-broadcast-proxy (37.5117 vs 36.8887 cycles).

## 3. Monte Carlo workload-mixture sensitivity

For each topology \(t\), define its mixture-weighted score
\[
L_t(w)=\sum_{j=1}^{5}w_j\,\bar L_{tj},
\]
where \(\bar L_{tj}\) is the reported mean latency for workload \(j\). Draw 200,000 independent weight vectors from symmetric Dirichlet distributions with concentration \(\alpha\), using seed **20261206**. The winner is the topology with the lowest \(L_t(w)\).

| Dirichlet concentration | Q6-K64-direct wins | Q6-C8-direct | Torus | FatTree | Q6-C8-Valiant |
|---:|---:|---:|---:|---:|---:|
| 0.25 (mixtures often concentrated) | **90.69%** | 0.91% | 2.10% | 6.30% | 0.00% |
| 1 (uniform prior over simplex) | **99.94%** | 0.00% | 0.00% | 0.06% | 0.00% |
| 4 (mixtures near balanced) | **100.00%** | 0.00% | 0.00% | 0.00% | 0.00% |

For \(\alpha=1\), the 5th/50th/95th percentiles of the ratio \(L_{Q6-K64}/L_{\mathrm{competitor}}\) were:
- Q6-C8-direct: 0.161 / 0.292 / 0.565
- Q6-C8-Valiant: 0.025 / 0.050 / 0.091
- Torus: 0.585 / 0.629 / 0.696
- FatTree: 0.304 / 0.394 / 0.593

These probabilities are **conditional on the selected Dirichlet prior and the five measured workload rows**. They are not probabilities that Q6 is universally faster, nor confidence levels for hardware performance. In particular, concentrated workload mixtures can favour FatTree or Torus when the mass falls on their strong workload classes.

## 4. Conclusions and limitations

1. The current benchmark supports a workload-dependent performance claim, not universal Q6 superiority.
2. Q6-K64-direct is particularly competitive for hotspot and gather-broadcast-proxy in this benchmark; FatTree wins uniform and all-to-all-permutation, while the Torus wins nearest-neighbour.
3. AIC/BIC favour including both topology and workload pattern, with workload pattern the stronger single factor.
4. The Monte Carlo result says Q6-K64-direct wins for most random mixtures under the specified priors. The prior is a sensitivity assumption, not an empirically measured workload distribution.
5. The benchmark package does not include per-flow latency samples, independent repeated seeds, confidence intervals, routing details or hardware calibration. A genuine flow-level bootstrap / permutation test and inferential AIC/BIC require those raw repeated observations.
6. Before claiming that this benchmark evaluates the CSV-defined Q6 incidence complex, document and test the mapping from the 64 vertices / 192 edges / 240 square faces to routers, links, routing rules and traffic generation. The combinatorial incidence certificate and the network performance benchmark are separate evidence layers until this mapping is explicit.

## 5. Reproduction recipe

Input columns: \`topology, pattern, flows, mean_hops, mean_latency_cycles, p95_latency_cycles, p99_latency_cycles, max_latency_cycles, throughput_flows_per_cycle\`.

- Fit Gaussian OLS to log mean latency and log throughput.
- Use \(\mathrm{AIC}=2k-2\ell_{\max}\) and \(\mathrm{BIC}=k\log n-2\ell_{\max}\), with \(n=25\) and \(k\) including the residual-variance parameter.
- Exclude the saturated interaction model from AIC/BIC interpretation.
- Monte Carlo: 200,000 Dirichlet draws per \(\alpha\in\{0.25,1,4\}\), NumPy-compatible PCG64 seed 20261206, score by the arithmetic workload-weighted mean latency.
