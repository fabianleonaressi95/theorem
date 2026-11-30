# Discrete coframe and transport audit: Q6 to the dodecahedral dual

Date: 2026-11-30

## 1. Edge coframe on the 64-vertex metric realization

Let X:Q6 -> R^55 be the non-radial A5-equivariant Euclidean realization.
For each canonically oriented cubical edge e=(u,v), define

```
theta(e) = X(v) - X(u).
```

This is an exact discrete 1-form: its integral along any edge path depends
only on the endpoints. Therefore its sum around each of the 240 square
boundaries is exactly zero. This is translational closure, not by itself a
nontrivial Cartan torsion calculation.

## 2. Compatibility with the polar-dual dodecahedron

The existing T146 lift maps the 20 dodecahedral vertices (icosahedral
triangular faces) to barycentres of the corresponding three Q6 codes.
Each of the 30 dodecahedral edges is lifted to an averaged shortest-path
1-chain in Q6. The audit compares the integral of theta along that Q6 chain
with the difference of the two barycentre positions.

It also integrates around all 12 pentagonal dodecahedral faces. The tests
are:

- edge-chain integral equals endpoint barycentre displacement;
- every pentagonal boundary closes;
- the antipodal edge-chain lift remains compatible.

Thus the coframe is compatible with the existing C0/C1 chain-level dual
bridge. It does not assert that the chain map is an isometry or chain
equivalence.

## 3. Reference transport and holonomy

Choose the globally trivial O(55) connection: every oriented edge transports
the ambient frame by the identity. Its holonomy around every Q6 square is
the identity. This is a valid flat reference connection, but it is a choice,
not a connection uniquely determined by the vertex metric.

The resulting reference curvature is zero. Since theta is an exact
difference, its translational closure is also zero. This establishes a
baseline against which a nontrivial connection must be measured; it does not
derive nonzero curvature or torsion.

## 4. Square geometry obstruction

For each square with corners x00,x10,x01,x11, compute the parallelogram
defect

```
Delta = x00 + x11 - x10 - x01.
```

Even though the oriented boundary coframe sums to zero, Delta need not
vanish. A nonzero defect means the four embedded vertices are not an affine
parallelogram in the ambient Euclidean space. Thus closed edge coframes do
not supply a canonical planar square filling.

## 5. Next open problem

A genuine discrete Cartan geometry needs additional data: a local frame at
each vertex or cell, edge transports in O(55) (or a physically justified
lower-dimensional subgroup), and a face prescription. Then compute

```
H_f = U_4 U_3 U_2 U_1
```

and compare its conjugacy class across A5-related faces. A nontrivial result
must be distinguished from the flat identity-transport baseline. A
four-dimensional Lorentzian model would require a separate construction of
a rank-four Lorentzian coframe and SO(1,3) transport; it is not supplied by
the present R^55 embedding.

## 6. Reproducibility results

The branch CI run reports:

- A5 group order: 60.
- Co-frame chain-map integral residual: 3.33e-16.
- Dodecahedral pentagon-loop closure residual: 4.44e-16.
- Q6 square-loop closure residual: 1.11e-16.
- Antipodal ambient orthogonality residual: 5.22e-15.
- Antipodal coframe covariance residual: 8.83e-15.
- Trivial-connection square holonomy residual: exactly 0 in the implementation.
- All 240 affine-parallelogram defects are nonzero; minimum 1.31656,
  maximum 3.16226.

The companion global metric audit on the same head reports A5 distance
invariance 1.24e-14, coordinate equivariance 8.46e-15, Gram rank 55, and
minimum Gram eigenvalue -2.36e-15 (floating-point roundoff around PSD).

The full workflow, including the 42-test unittest batch, completed
successfully. These are numerical residuals for floating-point coordinate
realizations; the source/target incidence and chain-boundary constructions
remain the exact algebraic objects established by their own rational audits.


## 7. A5-covariant nontrivial connection from local tangent planes

The next construction now supplies additional geometric data instead of
assigning identity transports. At each Q6 vertex (v), collect the six
incident edge vectors in the coordinate-axis order,

```
E_v = [X(v xor e_0)-X(v), ..., X(v xor e_5)-X(v)].
```

Provided (E_v) has rank six, define the orthonormal local frame

```
F_v = E_v (E_v^T E_v)^(-1/2).
```

For an oriented edge (u -> v), define the O(6) transport by the orthogonal
polar factor

```
U_uv = polar(F_v^T F_u).
```

This is the discrete Grassmann connection induced by the variation of the
six-dimensional tangent planes inside the 55-dimensional Euclidean
embedding. It is not the previous flat O(55) identity connection and it is
not an arbitrary fitted matrix. The reverse edge must satisfy
(U_{vu}=U_{uv}^T). The A5 action permutes the six local edge directions,
so the transport law is tested against the induced signed-axis action on all
192 edges and all 60 group elements.

For every one of the 240 square faces, compute the ordered product of its
four edge transports. Non-identity holonomy measures the extrinsic turning
of the local tangent planes. It is a discrete O(6) connection result; it
does not yet identify a physical SO(1,3) spin connection, a torsionful
Cartan theory, or a continuum curvature tensor.

The audit also reports the raw overlap singular values and counts rank-deficient\nedges, so the regularization is not hidden. The polar shift is an explicit\nmodel parameter; its sensitivity is still an open numerical study.\n\nThe audit and regression test are:
- `audits/dodeca_icosa_q6_grassmann_connection.py`
- `tests/test_dodeca_icosa_q6_grassmann_connection.py`

The CI workflow runs both the numerical audit and its unit test. Numerical
values and pass/fail status are recorded only after the corresponding
workflow run completes.


## 8. Numerical result and rank-deficiency boundary

The successful GitHub Actions run on the audited head reports:

- All 64 local frames have rank six; minimum local tangent Gram eigenvalue:
  `0.39978071862607684`.
- All 192 raw adjacent-frame overlaps are rank deficient; the smallest
  singular value observed is `3.4382796684032277e-34`.
- The fixed shift (2I_6) raises the minimum singular value of the
  regularized overlaps to `1.0016134837379032`.
- A5 covariance residual over 60 group elements and all 192 edges:
  `6.308321920389659e-15`.
- Reverse-edge transpose residual: `5.781616504996201e-15`.
- Edge orthogonality residual: `2.6645352591003757e-15`.
- All 240 square holonomies are non-identity, orthogonal to residual
  `4.884981308350689e-15`, and have determinant (+1).
- Their traces range from `5.970613150524923` to `5.994539687485818`.

**Critical interpretation:** the unregularized overlap does not determine an
invertible O(6) transport on any of the 192 edges. The (2I_6) shift is an
explicit equivariant completion convention, not a theorem forced by the
embedding. Consequently the nonzero holonomies are established for this
regularized connection, but are not yet unique intrinsic curvature data.
A parameter-sensitivity and alternative-completion audit is required before
using them as a physical Cartan curvature. The complete partition workflow
and all listed unit tests passed on commit
`396c2a88bdbc8bff823105048d3ba32b2bf816e9` (run
[46518566825](https://github.com/fabianleonaressi95/theorem/actions/runs/46518566825)).


## 9. Regularization-parameter sensitivity audit

The audit now sweeps the equivariant polar completion
(U_{uv}(\lambda)=\operatorname{polar}(F_v^T F_u+\lambda I_6))
at
\(\lambda\in\{1.01,1.05,1.1,1.25,1.5,2,3,5,10\}\).
Every value is strictly greater than one, which guarantees invertibility
because the overlap operator norm is at most one. For each value, the audit
records the minimum regularized singular value, the maximum A5 edge
covariance residual, the trace range of the 240 face holonomies, and the
largest Frobenius difference from the \(\lambda=2\) holonomies.

This is a sensitivity analysis of one equivariant completion family, not a
proof that the family exhausts all possible completions. A5 covariance is
tested independently at every parameter value. The regression test requires
all 240 face holonomies to remain nontrivial throughout the sweep and requires
a measurable change relative to \(\lambda=2\) somewhere in the sweep; it
does not assume that the curvature is parameter-independent.



## 10. Alternative A5-equivariant completions

The sensitivity sweep changes the scalar shift only. A second audit now tests
two genuinely anisotropic completions at fixed \(\lambda=2\). Let
\(P_0=\mathbf 1\mathbf 1^T/6\) be the rank-one projector onto the invariant
all-ones axis of the six-coordinate permutation representation. It commutes
with every induced A5 axis permutation. We test

\[
U_{uv}^{(\mu)}
=\operatorname{polar}\left(F_v^TF_u+2I_6+\mu P_0\right),
\qquad \mu\in\{-0.5,1.0\}.
\]

Both perturbations are symmetric and A5-equivariant. For these parameter
values, the positive shift remains large enough to keep all edge matrices
invertible. The audit checks edge covariance, minimum singular values,
nontriviality of all square holonomies, and their maximum Frobenius deviation
from the isotropic \(\lambda=2\) completion.

These are explicit alternative equivariant completions, not gauge
transformations assumed to be physically equivalent. If their face-holonomy
conjugacy invariants differ, the current data do not determine a unique
connection curvature. The test deliberately records this non-uniqueness
rather than selecting one completion as canonical.



## 11. Reproducible sensitivity and alternative-completion results

The completed CI run on commit `cf21b7a65f80048b1cf1d762319111c81e41129c`
([run 46520120931](https://github.com/fabianleonaressi95/theorem/actions/runs/46520120931))
passes the complete partition workflow and all listed unit tests.

For the scalar-shift sweep:
- All nine values preserve A5 covariance, with maximum residual below
  (1.5\times10^{-14}).
- All 240 square holonomies remain non-identity at every tested value.
- The largest face-holonomy Frobenius deviation from the \(\lambda=2\)
  baseline is approximately 0.2780 at \(\lambda=1.01\), 0.0826 at
  \(\lambda=1.5\), 0.0777 at \(\lambda=3\), 0.1387 at \(\lambda=5\),
  and 0.1848 at \(\lambda=10\).
- The trace range changes from approximately [5.87724, 5.96975] at
  \(\lambda=1.01\) to [5.99828, 5.99980] at \(\lambda=10\).

For the two anisotropic completions at fixed \(\lambda=2\):
- \(\mu=-0.5\): A5 covariance residual (4.79\times10^{-15}), minimum
  overlap singular value 0.65388, maximum holonomy Frobenius deviation
  0.02497 from the isotropic completion.
- \(\mu=1.0\): A5 covariance residual (6.91\times10^{-15}), minimum
  overlap singular value 1.38492, maximum holonomy Frobenius deviation
  0.03372.
- All 240 square holonomies remain nontrivial in both alternatives.

**Conclusion:** A5 covariance and nontriviality are robust across the tested
family, but the holonomy matrices are not fixed by the Q6 embedding alone.
The completion freedom changes the face transports even while preserving
A5 covariance. This is positive evidence for a non-uniqueness obstruction:
without an additional geometric or variational principle selecting a
completion, these holonomies cannot be promoted to unique intrinsic
curvature data.


## 12. Lexicographic variational selection of the edge transport

The scalar polar shift and the anisotropic completions above demonstrate
non-uniqueness. The next audit therefore replaces the finite Tikhonov shift
by an explicit two-level variational rule on each oriented edge. Write
\(A_{uv}=F_v^T F_u\) and seek \(U_{uv}\in O(6)\).

**Primary variational problem (best frame alignment):**
\[
\min_{U\in O(6)}\|U-A_{uv}\|_F^2
\quad\Longleftrightarrow\quad
\max_{U\in O(6)}\operatorname{tr}(U^T A_{uv}).
\]
This is the orthogonal Procrustes problem. If \(A=L\Sigma V^T\) has
rank \(r<6\), its complete set of minimizers is
\[
U=L\begin{pmatrix}I_r&0\\0&W\end{pmatrix}V^T,
\qquad W\in O(6-r).
\]
Thus the primary alignment criterion alone does not remove the nullspace
freedom.

**Secondary variational problem (minimum displacement):** among all primary
minimizers, minimize \(\|U-I\|_F^2\), equivalently maximize
\(\operatorname{tr}U\). With
\(C=(V^T L)_{[r+1:6,r+1:6]}\), this reduces to
\[
\max_{W\in O(6-r)}\operatorname{tr}(CW).
\]
The secondary minimizer is unique exactly when \(C\) is nonsingular; it is
then obtained by the orthogonal polar factor of \(C^T\). If \(C\) is
singular, the audit must report residual non-uniqueness rather than silently
choosing a basis-dependent completion.

This is a lexicographic variational selection principle. It removes the
arbitrary finite scalar shift and is covariant under simultaneous changes
\(A\mapsto PAP^T\), \(U\mapsto PUP^T\), because both Frobenius objectives
and the identity tie-break are conjugation invariant. It is also compatible
with reversing an edge: uniqueness implies
\(U_{vu}=U_{uv}^T\). The identity tie-break is an explicit modelling
postulate (minimum displacement in the shared axis-label frame); it is not
derived from the embedded metric alone and is not claimed to be a physical
Cartan action.

The updated audit computes the rank, nullity, secondary uniqueness margin,
reverse-edge residual, all 60 A5 covariance tests, and all 240 square
holonomies for this selected connection. It compares its face holonomies
with the earlier finite-shift completion. The accompanying regression test
requires a unique secondary minimizer on every edge, A5 covariance, reverse
consistency, and nontrivial face holonomy. Numerical claims are recorded
only after the corresponding GitHub Actions run completes.

**Epistemic boundary:** even if the secondary minimizer is unique on all
edges, uniqueness is conditional on the stated two-level objective. It does
not prove that this is the unique geometrically or physically correct
connection. It does, however, replace a tunable regularization parameter
with a transparent variational postulate whose nullspace uniqueness can be
audited directly.


### 12.1 Reproducible variational-selection result

The partition workflow completed successfully on code/test commit
`cb730582bc982ad2c6bed2aef010d320cafe6d28` (run
[46521067458](https://github.com/fabianleonaressi95/theorem/actions/runs/46521067458)).
The complete audit and 43-test batch passed. The two-level variational
selection produced:

- Unique secondary minimizer on all 192 of 192 oriented-edge pairs.
- Minimum secondary uniqueness margin: (0.8540379666901693).
- Maximum reverse-edge transpose residual:
  (3.899658373995862\times10^{-15}).
- A5 covariance residual over all 60 actions and all edges:
  (6.203371150093062\times10^{-15}).
- All 240 square holonomies are non-identity.
- Their traces range from (2.4873356100044166) to
  (3.258824855403029).
- Maximum Frobenius difference from the finite-shift
  (lambda=2) face holonomies: (2.685319901970834).

The last result is important: the variationally selected connection is
not a small perturbation of the regularized (lambda=2) connection.
The selection removes the per-edge nullspace ambiguity *conditional on
the secondary objective*, but it also changes the curvature substantially.
This confirms that the finite-shift curvature was completion-dependent.
The selected connection is now reproducible and A5-covariant, but the
minimum-displacement tie-break remains a modelling postulate. No claim of
intrinsic or physical Cartan curvature is made.


## 13. Independent coframe--connection action on the Q6 2-complex

The lexicographic Procrustes rule in §12 selects one edge transport by a
local alignment objective. It is not a field theory: it contains no
face-coupling term and does not vary a coframe. To separate those questions,
the new audit introduces a finite-dimensional first-order lattice action
with independent variables:

- one coframe vector e_uv in R^n per unoriented edge, stored in a canonical orientation and represented in the source-vertex frame;
- an orthogonal transport U_uv in O(n), mapping source-frame coordinates to target-frame coordinates, with U_vu=U_uv^T; the reverse coframe is constrained by e_vu=-U_uv e_uv;
- a reference coframe e0_uv, supplied by the embedded metric realization and transformed together with e under a change of local frame.

For an oriented face f=(v0,v1,...,v_{m-1}), define prefix transports
P0=I and P_{k+1}=U_{v_k v_{k+1}} P_k. The face torsion and holonomy
based at v0 are
\[
T_{f,c}=\sum_{k=0}^{m-1}P_k^T e_{v_kv_{k+1}},
\qquad
H_f=P_m,
\]
where c ranges over the 2m cyclic re-rootings of both orientations of the
same polygonal face. The torsion energy uses the dihedral average
\[
\overline{\|T_f\|^2}
=\frac{1}{2m}\sum_{c\in D(f)}\|T_{f,c}\|^2.
\]
The proposed action is
\[
S[e,U]=
\frac{\kappa_e}{2}\sum_{(u,v)}\|e_{uv}-e^0_{uv}\|^2
+\frac{\kappa_T}{2}\sum_f\overline{\|T_f\|^2}
+\kappa_R\sum_f\bigl(n-\operatorname{tr}H_f\bigr),
\qquad \kappa_e,\kappa_T,\kappa_R\geq0.
\]
The first term anchors the independent coframe to the measured metric
coframe; the second penalizes discrete Cartan torsion; the third is a
Wilson-type curvature energy. This is a declared lattice model, not a
claim that the Q6 embedding uniquely determines the couplings or the
action. It is not yet the continuum Einstein--Cartan/Palatini action.

### 13.1 Independent Euler--Lagrange variations

The coframe variation is explicit, but the reverse orientation is not a
second independent variable: for a stored canonical edge (u,v),
e_vu=-U_uv e_uv. The face torsion energy averages over all 2m cyclic
re-rootings of both orientations, removing dependence on an arbitrary
base vertex or face orientation. The canonical-edge equation is therefore
\[
0=\frac{\partial S}{\partial e_{uv}}
=\kappa_e(e_{uv}-e^0_{uv})
+\frac{\kappa_T}{2m_f}
\sum_{f\ni e}\sum_{c\in D(f)}\sigma_{f,c,e},
\]
where sigma is P_{f,k}T_{f,c} for a forward occurrence and
-U_{uv}^T P_{f,k}T_{f,c} for a reverse occurrence. This is the exact
Euclidean gradient implemented by the coframe-gradient routine and checked
against finite differences in both orientations.
For the connection, admissible variations are independent Lie-algebra
variations on each unoriented edge:
\[
U_{uv}(\epsilon)=\exp(\epsilon X)U_{uv},\quad
X\in\mathfrak{so}(n),\qquad U_{vu}(\epsilon)=U_{uv}(\epsilon)^T.
\]
The discrete connection equation is
\[
\left.\frac{d}{d\epsilon}
S[e,U(\epsilon)]\right|_{\epsilon=0}=0
\quad\text{for every }X\in\mathfrak{so}(n).
\]
Equivalently, for an ambient matrix gradient it is the vanishing of the
skew projection of (nabla_{U_uv} S) U_uv^T. The implementation
provides a central finite-difference directional derivative for coordinate
two-plane generators; it does not yet solve this coupled nonlinear system
or certify its Hessian.

### 13.2 Gauge covariance and epistemic limits

Under independent vertex-frame changes g_v in O(n),
\[
e_{uv}\mapsto g_u e_{uv},\qquad
U_{uv}\mapsto g_vU_{uv}g_u^T,\qquad
e^0_{uv}\mapsto g_u e^0_{uv}.
\]
Then T_f maps to g_{v0} T_f and
H_f maps to g_{v0} H_f g_{v0}^T, so all three terms of the action
are gauge invariant. Reversing a face sends its holonomy to the inverse;
the Wilson term is unchanged. The action is nonnegative for orthogonal
holonomies because tr(H_f) is at most n.

The executable audit is
audits/dodeca_icosa_q6_discrete_cartan_action.py; regression tests are in
tests/test_dodeca_icosa_q6_discrete_cartan_action.py, wired into the
Q6 partition workflow. In addition to the O(3) one-square variation tests,
the audit now instantiates the action on all 64 Q6 vertices, 192 edges and
240 square faces, using the lexicographically selected O(6) connection
from §12. It separately reports A5 covariance residuals for edge coframes,
transports, face torsion norms and holonomy traces over all 60 group
elements, and checks orthogonality of all face holonomies. The torsion
energy is averaged over face re-rootings and both orientations, so it does
not privilege the bit-code-dependent canonical corner. This is an
evaluation at the selected connection, not a stationary-point solve.

**What this does and does not establish:** this supplies an independent
finite-dimensional coframe/connection action and its first-variation
equations. It does not yet compute a stationary Q6 solution, establish
uniqueness, classify gauge zero modes, prove positivity of the Hessian, or
derive a continuum limit. The O(6) Euclidean model is not a Lorentzian
SO(1,3) theory. A genuine six-dimensional Palatini action would also
need a justified discrete dual-cell/volume prescription for pairing
bivector-valued curvature with the coframe; the present Wilson term is
explicitly a lattice curvature energy rather than that missing construction.


### 13.3 Q6-wide numerical evaluation and CI

The action was evaluated on the full Q6 2-skeleton at the §12
lexicographically selected O(6) connection, with the embedded coframe as
the reference coframe and unit couplings
\\(\\kappa_e=\\kappa_T=\\kappa_R=1\\). The result is:

- 64 vertices, 192 unoriented edges and 240 square faces.
- Coframe-anchor contribution: 0 (the evaluation uses e=e0).
- Dihedral-averaged torsion contribution: 211.8489090165018.
- Wilson curvature contribution: 721.9167931658022.
- Total action: 933.765702182304.
- Maximum face-holonomy orthogonality residual:
  \\(6.217248937900877\\times10^{-15}\\).

The A5 covariance audit, over all 60 actions, reports:

- Edge-coframe covariance residual:
  \\(6.439293542825908\\times10^{-15}\\).
- Edge-transport covariance residual:
  \\(6.203371150093062\\times10^{-15}\\).
- Face torsion-norm covariance residual:
  \\(4.440892098500626\\times10^{-15}\\).
- Face holonomy-trace covariance residual:
  \\(1.1102230246251565\\times10^{-14}\\).

On commit 70769f42cfd13667490a36647d9076b5bf2faea7, the Q6 partition
workflow passed (run
[46529603918](https://github.com/fabianleonaressi95/theorem/actions/runs/46529603918));
the five dedicated discrete-action tests passed, followed by the 43-test
partition regression batch. The companion flag-graph Poisson workflow also
passed (run
[46529603883](https://github.com/fabianleonaressi95/theorem/actions/runs/46529603883)).

**Interpretation boundary:** these are reproducibility numbers for the
declared lattice action at one selected connection and one unit-coupling
normalization. They are not a minimized action, a coupling-independent
invariant, an Einstein--Hilbert value, or a continuum observable. The
connection Euler--Lagrange equations have not yet been solved on Q6.
