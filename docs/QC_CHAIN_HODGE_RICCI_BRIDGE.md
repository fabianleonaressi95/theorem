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
```

The uniform flow is purely coexact on the **filled** square. If the face is removed, the same perimeter cycle becomes harmonic. The local/global cycle split therefore depends on the declared 2-cell set.

| Flow | 1/2 ||B1 f||² | 1/2 ||B2.T f||² | E_H(f) |
|---|---:|---:|---:|
| (1,1,1,1) | 0 | 8 | 8 |
| (2.5,0.2,1.5,0.1) | 7.35 | 9.245 | 16.595 |

The code tests the chain identity, exact matrix, spectrum, Betti numbers, two energy calculations and invariance under consistent edge-orientation reversal.

## 3. Coherence normalization

The unnormalized expression exp(-beta E_H(f)) depends quadratically on the arbitrary scale of f, and beta carries the inverse units of the quadratic energy. It is not a scale-independent block score.

For exploratory comparison only, the module includes the Rayleigh-normalized quantity

```
C_R(f) = exp(-beta * E_H(f)/(f.T f)), f != 0.
```

It is invariant under f→a f, a≠0. For this square the Rayleigh quotient of Delta1 lies in [2,4], so E_H(f)/(f.T f) lies in [1,2]. At beta=0.1, C_R lies in [exp(-0.2), exp(-0.1)]; a threshold of 0.40 can never reject any nonzero flow. It is **not** a replacement consensus threshold. A useful anomaly score must be calibrated against a declared null model, noise scale and application-specific flow units, and should preserve separate exact/coexact/harmonic residuals.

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
