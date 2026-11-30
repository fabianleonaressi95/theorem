# A5-invariant metric lift of the psi-deformed icosahedral Q6 orbit

Date: 2026-11-30

## Result

The twelve Q6 codes from `audits/dodeca_icosa_q6_a5_vertex_lift.py` give an exact A5-equivariant bijection with the twelve icosahedral vertices. Their Hamming-distance-two graph is exactly the 30-edge icosahedral graph.

There is, however, a genuine metric obstruction in the original three-dimensional `PSI_SG` coordinates. At
`t = 1.465571231876768`, the 30 icosahedral graph edges have two Euclidean lengths:
`1.8342997594875377` and `2.0`. The maximum distance distortion under the induced signed A5 action is approximately `0.16570024051246235`. Thus the original psi-deformed embedding is not A5-isometric. The previous combinatorial equivariance must not be misreported as metric equivariance in that same R3 metric.

## Construction that resolves the lift-level obstruction

Let (V) be the twelve vertices, let (A_5) act by the exact signed-axis permutations, and let (x:V\to\mathbb R^3) be the psi-deformed coordinate map. Define the Reynolds-averaged squared-distance kernel

[
\bar d^2(i,j)=\frac1{60}\sum_{g\in A_5}
\left\|x(g i)-x(g j)\right\|^2.
]

It is A5-invariant by reindexing the group sum. It is also squared-Euclidean, not merely a formal invariant kernel: the orbit-stacked map

[
\Phi(i)=\frac1{\sqrt{60}}\bigoplus_{g\in A_5}x(g i)
\in\mathbb R^{180}
]

satisfies (\|\Phi(i)-\Phi(j)\|^2=\bar d^2(i,j)). The centered Gram matrix has rank exactly six (numerically certified in the audit), so the same metric admits a realization by twelve points in (\mathbb R^6). Its induced A5 action is orthogonal; the code checks the coordinate intertwining and (R_g^T R_g=I_6) for all 60 elements.

Writing (t=\texttt{PSI\_SG}), the three pair-orbit classes have the closed-form squared distances

[
\begin{aligned}
\bar d_E^2&=\frac{12+8t^2-8t}{5}
&&\text{(30 Q6/Hamming-2 edges)},\\
\bar d_N^2&=\frac{8+12t^2+8t}{5}
&&\text{(30 non-antipodal nonedges)},\\
\bar d_A^2&=4(1+t^2)
&&\text{(6 antipodal pairs)}.
\end{aligned}
]

These are constant on the three A5 pair orbits. In particular, the icosahedral graph is an A5-invariant metric graph in the six-dimensional realization, with its edges exactly the Hamming-2 pairs of the Q6 code orbit.

## What is and is not solved

- **Solved:** exact A5-equivariant vertex correspondence; exact Hamming-2 edge identification; a positive-semidefinite squared-Euclidean Reynolds metric; a six-dimensional realization; an orthogonal A5 action on that realization.
- **Not claimed:** an A5-isometry of the original anisotropically deformed three-dimensional psi coordinates. That is false for the measured edge-length split above.
- **Not claimed:** that the Reynolds metric is the unique physically preferred metric, that the 6D realization is a canonical embedding into the original Q6 cube with its unit-edge metric, or that it preserves the original 3D lengths. It is the canonical group-average of the supplied squared-distance data.
- **Unchanged:** the historical T146 code tuple remains the default in the old audit. The A5 orbit is an explicit alternate lift.

## Reproducibility

Run:

```bash
python audits/dodeca_icosa_q6_psi_metric_lift.py
python -m unittest tests.test_dodeca_icosa_q6_psi_metric_lift
```

The audit checks all 60 group elements, pair-orbit distance formulas, positive semidefiniteness, centered Gram rank six, triangle inequality, and the induced orthogonal representation. This is a finite-dimensional numerical metric certificate on top of the exact signed A5 action; the exact combinatorial group and vertex lift remain independently audited.
