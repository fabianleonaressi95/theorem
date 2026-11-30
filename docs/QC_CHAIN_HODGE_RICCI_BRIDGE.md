# QC-Chain Hodge–Ricci bridge: verified square fixture and curvature interfaces

**Classification:** exact finite-dimensional Hodge audit plus a research-interface specification.  
**Status:** the square-complex identities below are proved by direct linear algebra and covered by regression tests. No Ricci tensor is inferred from the square incidence matrices. The Ricci reconstruction referenced here is the separate T136 geometric measurement programme.

## 1. Scope and epistemic separation

This note joins three distinct strands without identifying their mathematical objects:

- **Hodge flow audit:** a 1-cochain on a finite cellular complex is decomposed into exact, coexact and harmonic components.
- **Riemannian Ricci reconstruction:** T136 estimates a 3D Ricci tensor from small geodesic tetrahedral volumes and their second-moment tensors.
- **Connection/holonomy curvature:** T157–T158 construct a finite curved discrete connection on the 32–90–60 centroid-fan complex and verify its holonomy and covariant Hodge identities.

The Hodge Laplacian is not a Ricci tensor. A graph or cell complex without metric/transport data does not determine Riemannian Ricci curvature. These channels may be combined as block-level audit metadata only after an explicit geometric map and compatible normalization are supplied.

## 2. Filled-square fixture

Use vertices v0,...,v3, oriented edges e0:v0→v1, e1:v1→v2, e2:v2→v3, e3:v3→v0, and one oriented face p0=e0+e1+e2+e3. With rows indexed by vertices and columns by edges,

```
B1 = [[-1, 0, 0, 1],
      [ 1,-1, 0, 0],
      [ 0, 1,-1, 0],
      [ 0, 0, 1,-1]]
B2 = [[1],[1],[1],[1]]
```

The chain identity is B1 B2 = 0. The degree-one Hodge Laplacian is

```
Delta1 = B1.T B1 + B2 B2.T
       = [[3,0,1,0],
          [0,3,0,1],
          [1,0,3,0],
          [0,1,0,3]]
       = 3 I + P,
```

where P swaps opposite edges and P²=I. Hence the spectrum is {2,2,4,4}, the trace is 12, the determinant is 64, and the Betti numbers of the filled square are (b0,b1,b2)=(1,0,0).

For every f in R⁴, put m=(f0+f1+f2+f3)/4. Then f_coexact=m(1,1,1,1), f_exact=f-f_coexact and f_harmonic=0. The quadratic-form identity and the conventional half-energy are

```
f.T Delta1 f = ||B1 f||² + ||B2.T f||²
E_H(f) = 1/2 f.T Delta1 f.
where P swaps opposite edges and P²=I. Hence

- spectrum: {2,2,4,4};
- trace: 12;
- determinant: 64;
- Betti numbers of the filled square: (b0,b1,b2)=(1,0,0).

For every f in R⁴, put m=(f0+f1+f2+f3)/4. Then

```
f_coexact = m (1,1,1,1)
f_exact   = f - f_coexact
f_harmonic = 0
```

and

```
f.T Delta1 f = ||B1 f||² + ||B2.T f||².
```

The uniform flow is purely coexact on the **filled** square. If the face is removed, the same perimeter cycle becomes harmonic. The local/global cycle split therefore depends on the declared 2-cell set.

| Flow | 1/2 ||B1 f||² | 1/2 ||B2.T f||² | E_H(f) |
|---|---:|---:|---:|
| (1,1,1,1) | 0 | 8 | 8 |
| (2.5,0.2,1.5,0.1) | 7.35 | 9.245 | 16.595 |
| Flow | ||B1 f||² | ||B2.T f||² | f.T Delta1 f |
|---|---:|---:|---:|
| (1,1,1,1) | 0 | 16 | 16 |
| (2.5,0.2,1.5,0.1) | 14.70 | 18.49 | 33.19 |

The code tests the chain identity, exact matrix, spectrum, Betti numbers, two energy calculations and invariance under consistent edge-orientation reversal.

## 3. Coherence normalization

The unnormalized expression exp(-beta E_H(f)) depends quadratically on the arbitrary scale of f, and beta carries the inverse units of the quadratic energy. It is not a scale-independent block score.
The unnormalized expression exp(-beta f.T Delta1 f) depends quadratically on the arbitrary scale of f, and beta carries the inverse units of the quadratic energy. It is not a scale-independent block score.

For exploratory comparison only, the module includes the Rayleigh-normalized quantity

```
C_R(f) = exp(-beta * E_H(f)/(f.T f)), f != 0.
```

It is invariant under f→a f, a≠0. For this square the Rayleigh quotient of Delta1 lies in [2,4], so E_H(f)/(f.T f) lies in [1,2]. At beta=0.1, C_R lies in [exp(-0.2), exp(-0.1)]; a threshold of 0.40 can never reject any nonzero flow. It is **not** a replacement consensus threshold. A useful anomaly score must be calibrated against a declared null model, noise scale and application-specific flow units, and should preserve separate exact/coexact/harmonic residuals.
C_R(f) = exp(-beta * (f.T Delta1 f)/(f.T f)), f != 0.
```

It is invariant under f→a f, a≠0, but has a critical limitation: for this square its Rayleigh quotient lies in [2,4], so at beta=0.1, C_R lies in [exp(-0.4), exp(-0.2)]. A threshold of 0.40 can never reject any nonzero flow. It is **not** a replacement consensus threshold. A useful anomaly score must be calibrated against a declared null model, noise scale and application-specific flow units, and should preserve separate exact/coexact/harmonic residuals.

## 4. Where Ricci curvature enters — and where it does not

### 4.1 T136: metric Ricci from tetrahedral volume moments

T136 formulates the local 3D expansion

```
V_g(T_r) = r³ |T| - (r⁵/6) Ric_ij(p) M^ij(T) + O(r⁶),
M^ij(T) = integral_T y^i y^j d³y.
```

A single tetrahedron gives one linear functional of Ricci. Six independent normalized moment tensors are necessary for leading-order identifiability of a general symmetric 3D Ricci tensor; full rank is also required. The existing T136 record reports manufactured constant-curvature, anisotropic and smooth non-quadratic metric audits, a 12-probe D-optimal design, and a model-specific covariance/scale-selection analysis. These are finite manufactured numerical checks, not a general stability theorem or Q6 continuum limit.

### 4.2 T157–T158: connection curvature from holonomy

T157–T158 define a link connection and triangle holonomy on a 32–90–60 complex. The nonzero composition D1^A D0^A is the curvature defect. This is a connection-curvature object. It is not automatically the Riemannian Ricci contraction: that would require a geometric tangent-space interpretation, a specified representation and a controlled limiting procedure.

### 4.3 The square fixture

The four incidence vertices and one face carry no edge lengths, angle data, tetrahedral volumes or parallel-transport representation. Consequently:

- Delta1 and its spectrum are determined combinatorially;
- a Euclidean square realization is intrinsically flat in its 2D interior;
- corner turning at the boundary is boundary/geodesic-curvature data, not an interior Ricci tensor;
- Ollivier–Ricci or Forman curvature could be added as separately defined graph/cell-complex diagnostics, but neither should be labelled the T136 Riemannian Ricci tensor.

No numerical Ricci value is assigned to this square.

## 5. Proposed QC-Chain block metadata

Keep the channels separate:

```
A_n = (
  E_exact, E_coexact, E_harmonic;
  Ric_hat, rank(A), cond(A), probe_scale, noise_covariance;
  holonomy_residuals
)
```

Ricci fields are present only when a metric probe family and a full-rank moment matrix have actually been supplied. Hodge fields are computed from the transaction 1-cochain and declared cellular faces. Holonomy fields require an explicit connection. Missing channels must be marked unavailable, not filled with zero.

Recommended policy: cryptographic validity and quorum remain hard protocol conditions; Hodge residuals are soft flow-consistency/anomaly indicators; Ricci estimates are geometric measurements with probe-design, scale and covariance provenance; holonomy/Regge curvature is reported as its own geometric channel. No weighted scalar blend or hard geometric rejection rule is introduced until a benchmark demonstrates calibration, false-positive control and robustness to face/weight choices.
Recommended policy:

1. cryptographic validity and quorum remain hard protocol conditions;
2. Hodge residuals are soft flow-consistency/anomaly indicators;
3. Ricci estimates are geometric measurements with probe-design, scale and covariance provenance;
4. holonomy/Regge curvature is reported as its own geometric channel;
5. no weighted scalar blend or hard geometric rejection rule is introduced until a benchmark demonstrates calibration, false-positive control and robustness to face/weight choices.

## 6. Falsifiable next steps

1. Run the included square Hodge unit tests and compare filled versus unfilled cycles.
2. Choose one graph curvature (Ollivier or Forman) and one metric curvature (T136 Ricci or Regge deficit); report them as different quantities.
3. Specify a map from QC-Chain cells to a metric triangulation or tetrahedral volume probes. Prove orientation and scale consistency.
4. Inject pure-gradient, local-cycle and global-cycle flows while independently varying metric curvature. Test whether Hodge indicators and Ricci estimates carry complementary information.
5. Generate a finite Penrose cell patch, declare boundary conditions and cell weights, then compute sparse Hodge spectra. Ricci requires a separate metric/connection construction on that patch.
6. Only after calibrated experiments, test whether soft Hodge/Ricci alerts improve anomaly triage alongside Q-PROOF attestations. No BFT or Sybil claim follows from these scores.

## 7. Evidence classification

| Claim | Status |
|---|---|
| Filled-square incidence identity, Laplacian, spectrum and Betti numbers | Exact finite-dimensional result |
| Hodge decomposition and energy split for the square | Exact finite-dimensional result |
| Orientation-reversal invariance under consistent cochain transformation | Exact algebraic identity; regression tested |
| T136 tetrahedral Ricci expansion and conditional identifiability | Established expansion / conditional linear inverse problem (see T136) |
| T136 manufactured-metric reconstruction behaviour | Finite numerical verification reported in T136 |
| T157–T158 connection/holonomy construction | Finite construction and numerical audits reported in those records |
| Canonical map from QC-Chain square/Penrose cells to T136 probes | OPEN |
| Equivalence between Hodge Laplacian and Ricci curvature | Not claimed; generally false |
| Ricci/Hodge score improves ledger anomaly detection | HYPOTHESIS; requires labelled experiments |
| Security, BFT or Sybil guarantee from geometric scores | Not claimed |

## References within this repository

- [T136 — Tetrahedral volume moments and local Ricci reconstruction](../theorems/T136-tetrahedral-volume-moment-reconstruction-ricci-q6.md)
- [T157 — Full covariant Whitney model with curvature defect](../theorems/T157-full-covariant-whitney-curvature.md)
- [T158 — Interior pullback Levi-Civita connection](../theorems/T158-interior-pullback-covariant-whitney.md)
- [T137 — Real weighted Hodge decomposition on Q6](../theorems/T137-q6-real-weighted-hodge-green-resolvent.md)

## Reproduction

```bash
python -m unittest tests.test_qc_chain_square_hodge
```


## 8. Q6 hexagram–Betti bridge

The 64 six-bit configurations are the vertices of the canonical hypercube graph (Q_6). With one-bit flips as edges, the graph has 64 vertices, 192 edges and cycle-space dimension 129. Adding all 240 elementary coordinate squares gives the cubical 2-skeleton with
[
(b_0,b_1,b_2)=(1,0,111).
]
The 160 elementary 3-cubes have boundary rank 111 and kill these degree-two classes; the full cubical 6-cube is contractible. The exact theorem and proof are recorded in [Q6 — Hexagram states and cubical Betti bridge](../theorems/Q6-hexagram-cubical-betti-bridge.md). This extends, but does not replace, T137's real weighted Hodge framework.

**Interpretive safeguard:** the graph's 129 independent cycles are not the same as harmonic 1-cochains after all square faces are filled. In the cubical 2-skeleton those 129 graph cycles are boundaries of square 2-cells, so (b_1=0); the 111 remaining classes are in degree two and require 3-cells to be filled.

For QC-Chain, Q6 is a possible state-space scaffold, not an automatic encoding of ledger transactions. A concrete encoder, one-bit transition semantics, and a defensible admission predicate for each square face are required. Automatically filling every canonical Q6 square in a transaction graph could erase genuine global loop-flow signals. Report the admitted-cell set and its provenance with every Betti/Hodge result.

## 9. Literature review and corrections

The bibliography supports the mathematical tools, but several novelty statements need a narrower formulation:

| Source | Mathematical object / contribution | QC-Chain relevance |
|---|---|---|
| Dodziuk (1976), DOI [10.2307/2373615](https://doi.org/10.2307/2373615) | Finite-difference approximation of Hodge theory for harmonic forms | Background for discrete Hodge operators |
| Jiang–Lim–Yao–Ye (2011), DOI [10.1007/s10107-010-0419-x](https://doi.org/10.1007/s10107-010-0419-x) | Hodge decomposition of edge flows and ranking inconsistency | Prior art for exact/coexact/harmonic flow decomposition |
| Lim (2020), DOI [10.1137/18M1223101](https://doi.org/10.1137/18M1223101) | Hodge Laplacians, cohomology and matrix identity (AB=0) | Algebraic foundation |
| Forman (2003), DOI [10.1007/s00454-002-0743-x](https://doi.org/10.1007/s00454-002-0743-x) | Combinatorial curvature assigned to cells of a cell complex | Candidate cell-local curvature, but use the paper's exact weighted formula; do not substitute a guessed face-count formula |
| Ollivier (2007), DOI [10.1016/j.crma.2007.10.041](https://doi.org/10.1016/j.crma.2007.10.041) | Transport contraction of probability measures on metric spaces | Graph curvature on a metric 1-skeleton; independent of 2-cell filling |
| Ikeda–Chakraborty (2023), DOI [10.7566/jpscp.40.011004](https://doi.org/10.7566/jpscp.40.011004) | Hodge loop-flow analysis of XRP Ledger remittances | Prior art for Hodge-based transaction-loop features |
| Islambekov et al. (2024), DOI [10.3934/fods.2024024](https://doi.org/10.3934/fods.2024024) | Persistent-homology summaries of higher-order interactions in time-varying cryptocurrency graphs | Prior art for TDA/persistent-homology anomaly features |
| DAO anomaly paper (2024), DOI [10.1007/s00146-024-02166-w](https://doi.org/10.1007/s00146-024-02166-w) | Feature inventory includes Hodge loop components, Betti/TDA and optimal-transport Ricci curvature | Explicitly rules out a broad claim that these feature families have not been proposed together |

**Corrections to earlier draft claims.**
1. The XRP Ledger Hodge paper is a 2023 conference-proceedings publication (not 2025).
2. The DAO anomaly paper explicitly lists Hodge loop components, Betti/TDA features, and optimal-transport Ricci curvature. Therefore it is not correct to say that no crypto anomaly paper combines Hodge and Ollivier-type Ricci features.
3. The FODS 2024 paper explicitly studies persistent homology and anomaly/change-point detection in time-varying cryptocurrency transaction graphs. Do not claim novelty for persistent homology on crypto graphs.
4. The possible novelty to investigate is narrower: semantically justified, oriented CW/cubical face admission on transaction data, and a controlled study of how filling selected 2-cells changes harmonic loop-flow diagnostics. This is a research gap hypothesis, not a priority claim.
5. The elementary square's (Delta_1), spectrum and Betti numbers do not define a Ricci tensor. Forman, Ollivier, Regge, T136 metric Ricci and T157–T158 connection curvature must remain separately specified.

### References and verification links
- Dodziuk: https://doi.org/10.2307/2373615
- Jiang et al.: https://doi.org/10.1007/s10107-010-0419-x
- Lim: https://doi.org/10.1137/18M1223101
- Forman: https://doi.org/10.1007/s00454-002-0743-x
- Ollivier: https://doi.org/10.1016/j.crma.2007.10.041
- Regge: https://doi.org/10.1007/BF02733251
- Ikeda & Chakraborty: https://doi.org/10.7566/jpscp.40.011004
- Islambekov et al.: https://doi.org/10.3934/fods.2024024
- DAO anomaly paper: https://doi.org/10.1007/s00146-024-02166-w
