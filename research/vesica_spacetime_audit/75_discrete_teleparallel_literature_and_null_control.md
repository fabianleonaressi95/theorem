# Discrete teleparallelism: literature audit and a necessary null control

## Purpose and status

This dossier separates established discrete teleparallel gravity from the
specific soccer-ball/Q6 construction. The present implementation is a
**null control**: it constructs a flat pure-gauge SO(3) connection on the
face-dual graph and shows that the naive centroid-difference coframe has
zero Burgers closure. It does **not** claim to have reconstructed nonzero
teleparallel torsion from the soccer-ball's Regge defects.

## Literature map

1. **J. G. Pereira and T. Vargas, “Regge Calculus in Teleparallel Gravity,”
   Classical and Quantum Gravity 19 (2002), 4807–4816.**
   [DOI: 10.1088/0264-9381/19/19/301](https://doi.org/10.1088/0264-9381/19/19/301),
   [arXiv:gr-qc/0208036](https://arxiv.org/abs/gr-qc/0208036).
   The closest direct precedent for a simplicial teleparallel formulation.
   Its use of translational closure/Burgers data is the key comparison point.
   Our implementation must be checked against its precise conventions before
   claiming an adaptation.

2. **M. O. Katanaev and I. V. Volovich, “Theory of Defects in Solids and
   Three-Dimensional Gravity,” Annals of Physics 216 (1992), 1–28.**
   [DOI: 10.1016/0003-4916(92)90040-7](https://doi.org/10.1016/0003-4916(92)90040-7).
   Geometric framework relating disclinations to curvature and dislocations
   to torsion. The soccer-ball's 12-degree vertex defect is a disclination
   datum; it is not already a Burgers vector.

3. **M. O. Katanaev, “Geometric Theory of Defects,” Physics-Uspekhi 48
   (2005), 675–701.**
   [DOI: 10.1070/PU2005v048n07ABEH002025](https://doi.org/10.1070/PU2005v048n07ABEH002025).
   Further review of the Riemann-Cartan description of defects.

4. **J. W. Maluf, “The Teleparallel Equivalent of General Relativity,”
   Annalen der Physik 525 (2013), 339–357.**
   [DOI: 10.1002/andp.201200272](https://doi.org/10.1002/andp.201200272).
   Useful reference for tetrads, the Weitzenboeck connection and the
   teleparallel equivalent formulation.

5. **S. Bahamonde et al., “Teleparallel gravity: from theory to cosmology,”
   Reports on Progress in Physics 86 (2023), 026901.**
   [DOI: 10.1088/1361-6633/ac9cef](https://doi.org/10.1088/1361-6633/ac9cef).
   Modern review of covariant teleparallel formulations, including the role
   of the tetrad and inertial spin connection.

6. **R. Yan, Y. Ding, Y. Ma and C. Zhang, “Dynamics of Regge Calculus with
   Torsion” (2026 preprint).**
   [arXiv:2610.00593](https://arxiv.org/abs/2610.00593).
   Recent discrete Regge-with-torsion construction. Treat as a preprint,
   not as an established peer-reviewed result.

7. **S. Kobayashi, K. Takemasa and R. Tarumi, “Revisiting Volterra defects:
   geometrical relation between edge dislocations and wedge disclinations”
   (2025).**
   [DOI: 10.1098/rsos.242213](https://doi.org/10.1098/rsos.242213).
   Relevant to the distinction and geometric relation between rotational
   and translational defects.

## Mathematical separation

For the Regge/Levi-Civita description, curvature is nonzero at the
polyhedral vertices and torsion is zero. In a teleparallel description,
one seeks a metric-compatible flat connection and a coframe whose torsion
carries the geometric information. Schematically,

\[
R(\omega_{\rm LC})\ne0,\quad T(\omega_{\rm LC})=0;
\qquad
R(\omega_{\rm TP})=0,\quad T(\omega_{\rm TP})\ne0.
\]

The two connections are not related by a gauge transformation that removes
curvature. If a contortion is introduced, its convention and placement must
be stated, and the curvature/contortion identity must be verified.

## Implemented null control

For each polygonal face f, construct an oriented orthonormal ambient frame
\(Q_f\in SO(3)\). For a dual link f to g, use the frame-transition matrix

\[
U_{g\leftarrow f}=Q_g^{T}Q_f.
\]

For every closed dual loop, the product telescopes to the identity. Thus
this is a flat pure-gauge connection.

Use the face-centroid positional difference as a candidate edge coframe,

\[
e_{fg}=Q_f^T(c_g-c_f).
\]

After transporting each edge vector back to a fixed base frame, the loop
sum is

\[
B_\gamma=Q_{f_0}^T\sum_{(f,g)\in\gamma}(c_g-c_f)=0.
\]

This is an exact telescoping identity, with floating-point residuals in the
implementation. It proves that this naive coframe does not produce the
nonzero Regge defect as a Burgers vector. It is an essential negative
control against manufacturing torsion by relabelling a flat connection.

## What remains open

1. Specify the discrete affine/Cartan coframe and development rule used by
   Pereira–Vargas, including the location of translational defects.
2. Decide whether the construction is intrinsic to the surface, ambient in
   R^3, or patchwise on the tangent bundle. The tangent bundle of S^2 is
   nontrivial; no global smooth tangent frame exists.
3. Define a metric-compatible flat connection and a nontrivial coframe
   without confusing a pure-gauge frame transition with physical torsion.
4. Compute Burgers data independently of the 12-degree Regge angle, then
   test whether a discrete Cartan identity relates them.
5. Only after a validated surface construction, pull it through the common
   simplicial refinement of K1. Do not claim an embedding into the original
   Q6 graph or cubical 2-skeleton.
6. Compare the resulting operator with the existing Q6 weighted Hodge/
   Weitzenboeck audit. This is a separate numerical/exactness question.

## Epistemic status

- SO(3) frame-transition connection is pure gauge and flat: **EXACT identity**.
- Soccer-ball combinatorics (60 vertices, 90 edges, 32 faces): inherited
  from the existing construction; numerical geometry audit.
- Orthogonality, determinant, loop holonomy and zero Burgers residuals:
  **NUMERIC checks** of the exact telescoping construction.
- Nonzero teleparallel torsion representing the Regge defects: **OPEN**.
- Extension to Q6 and comparison with its Weitzenboeck operator: **OPEN**.
