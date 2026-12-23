# T149 — Anti-Twin pairing of the original Q6 plaquette-curvature profile

**Classification:** EXACT_COMBINATORIAL face-pairing statement plus NUMERIC archive measurements.  
**Input:** the original SO(3)/SU(2) link matrices in `data/psu_fibre_connection_matrices.npz), measured by T148 workflow run [51362442420](https://github.com/fabianleonaressi95/theorem/actions/runs/51362442420).  
**Purpose:** isolate the geometric content of the T148 output without promoting floating-point observations to exact symbolic identities.

## 1. The face involution

Write a coordinate square of (Q_6=\{0,1\}^6) as the set obtained by allowing two coordinates to vary and fixing the remaining four. Define
[
p(g)=g\oplus7.
]
This maps coordinate squares to coordinate squares and is an involution.

It has no fixed coordinate square. Indeed, (7) flips coordinates (0,1,2), while a square has only two varying coordinates; at least one of those three coordinates is fixed, and its fixed value changes under (p). Consequently the 240 faces split into exactly
[
240/2=120
]
two-element Anti-Twin orbits.

This count is **EXACT_COMBINATORIAL** and independent of the numerical connection.

## 2. Curvature pairing measured by T148

For the archived holonomy matrices, T148 reports zero maximum Frobenius residual between (H_f) and (H_{p(f)}), separately in SO(3) and SU(2), and zero difference between their principal/lift angles at the precision of the stored arrays.

At tolerance (10^{-10}), the 240 faces divide into:
- 24 flat faces, forming 12 Anti-Twin pairs;
- 216 non-flat faces, forming 108 Anti-Twin pairs.

Thus the observed curvature profile is constant on the 120 Anti-Twin face orbits. This is a **NUMERIC archive result** supported by the T148 audit, not an exact theorem about unknown exact-valued link matrices.

## 3. SO(3)/SU(2) consistency

For each archived face, let (\theta_f\in[0,\pi]) be the SO(3) principal rotation angle and (\alpha_f\in[0,\pi]) the SU(2) lift angle retaining the central sign. The projective angle is
[
\bar\alpha_f=\min(\alpha_f,\pi-\alpha_f).
]
The double-cover relation is
[
\theta_f=2\bar\alpha_f.
]
T148 measures a maximum residual of (8.881784197001252\times10^{-16}).

The archive reports zero faces with SU(2) lift (-I) under the audit's central-element tolerance. This is a property of the measured archive, not a topological prohibition.

## 4. What T149 does and does not establish

**Established exactly**
1. (p) is an involution on the vertex set.
2. It induces a fixed-point-free involution on the 240 coordinate squares.
3. The face set therefore has 120 two-element Anti-Twin orbits.

**Established numerically for the tracked archive**
1. The measured curvature profile has 24 flat and 216 non-flat faces at tolerance (10^{-10}).
2. The measured face holonomies agree with their Anti-Twin partners to zero reported floating-point residual in SO(3) and SU(2).
3. The measured SO(3)/SU(2) angle relation has residual below (9\times10^{-16}).

**Still open**
1. An exact symbolic description of the archived link matrices and their plaquette holonomies.
2. A derivation of the Anti-Twin equivariance from a variational or geometric principle.
3. A proof that the measured connection is dynamically selected rather than supplied as input data.
4. Any continuum or experimentally testable physical consequence.

## 5. Relation to T146

T146 counts 129 independent graph-cycle degrees of freedom for a U(1) connection modulo vertex gauge and relates square boundaries to the cubical chain complex. T149 concerns a different, matrix-valued archived SO(3)/SU(2) connection and a specific involution (p(g)=g\oplus7). The two results are compatible as research directions, but the U(1) gauge count must not be silently transferred to the non-Abelian archive.

## 6. Reproducibility

The underlying measurements and exact JSON values are recorded in:
- [T148 theorem note](T148-original-q6-plaquette-curvature.md)
- [T148 JSON report](../audits/T148_ORIGINAL_Q6_PLAQUETTE_CURVATURE_2026-12-23.json)
- [T148 workflow run](https://github.com/fabianleonaressi95/theorem/actions/runs/51362442420)

T149 is a structured interpretation of the T148 output. Its combinatorial pairing argument is exact; its curvature claims inherit the numerical status and tolerance of T148.
