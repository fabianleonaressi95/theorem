# Q6 technical brief for discussion with Alessio Borgi

**Version:** 2026-12-23  
**Scope:** finite Q6 cellular geometry, cellular-sheaf operators, gauge covariance, and a minimal nonlinear diffusion prototype.  
**Purpose:** identify a concrete, technically bounded research interface with Sheaf-MPNN and PolyNSD. This is a research brief, not a claim of a completed benchmark or collaboration.

## 1. Main point

Q6 is the 6-dimensional cubical complex with 64 vertices, 192 edges, 240 square faces and 160 3-cells. The repository already contains covariant edge transports and face holonomy operators.

The strongest direct connection to the Borgi framework is the exact degree-zero graph-sheaf identification.

For each canonical edge e=(u,v), u<v, use vertex and edge stalks R^r and endpoint restrictions
[
F_{u\le e}=T_{u\to v},\qquad F_{v\le e}=I.
]
Then
[
(\delta_Fx)_e=x_v-T_{u\to v}x_u,\qquad
L_F=\delta_F^*\delta_F=D_0^*D_0.
]
This is the graph-level sheaf Laplacian already implemented by the Q6 covariant connection operator. The local incidence-wise message formula is the edgewise block expansion of this same operator.

This identity concerns degree zero on the 1-skeleton. It does not by itself construct a higher-order neural sheaf on the filled cubical 2-skeleton.

## 2. Q6 higher-order geometry

The existing Q6 code also has a face coboundary D1 and square holonomies. For a curved connection, D1 D0 is generally nonzero; the composition is the square-holonomy defect. In the flat case it vanishes. Any higher-order model must preserve this distinction rather than imposing the ordinary cochain-complex identity on curved data.

The current implementation uses:
- vertex stalks in vertex frames;
- canonical edge stalks in the target-vertex frame;
- square stalks in the first-vertex/base frame.

These conventions are now explicitly tested under gauge transformations.

## 3. Verified computational chain

| Work | Result | Status |
|---|---|---|
| T345–T347 | Integral D12-equivariant l.s.o.p., Artin pairing, integral module actions; rational Reynolds section | Exact audits passed; integral section question remained open |
| T349 | Generator reduction of the full D12 integer feasibility system | PASS |
| T351 | Classification of 34 subgroups in 16 conjugacy classes; unique nontrivial feasible class represented by s(k)=-k+1 mod 12 | EXACT_CERTIFICATE; CI PASS |
| T352 | Explicit integral 15x9 section for that reflection; Smith rank 26; PR=I9 and intertwining equations checked | CI PASS |
| T353 | Frozen matrix and kernel coordinates stored in research/t353_frozen_integral_section/certificate.json; fresh reconstruction checks R=R0+KC, PR=I9, and M vec(C)=b | CI PASS |
| Q6/Borgi #1881 | Exact identification of Q6 degree-zero connection Laplacian with graph cellular-sheaf Laplacian | Merged into main |
| T354 | Orthogonal vertex-gauge covariance of degree-zero operator; edge-orientation reversal preserves D0*D0 | CI PASS |
| T355 | Gauge covariance of D0, D1, D1D0, square-holonomy conjugation and curvature energy | CI PASS |
| T356 | Minimal nonlinear O(r)-gauge-equivariant Q6 diffusion layer with invariant norm gate | CI PASS |

The T351–T353 integral-section problem is a parallel arithmetic representation-theoretic audit. It demonstrates a concrete symmetry-loss phenomenon in the Artinian pairing model; it is **not** yet a theorem about the cellular sheaf operators. The two strands must remain logically separate until an explicit functorial or representation-theoretic bridge is proved.

## 4. T351–T353: the integral symmetry result

In the fixed integral Artin-pairing model, the D12-equivariant section problem has an exact classification:
- the trivial subgroup admits a section;
- exactly one nontrivial conjugacy class admits one, represented by s(k)=-k+1 mod 12;
- the other reflection class, represented by s(k)=-k, does not;
- no subgroup of larger order admits one.

T352 supplies an explicit integer 15x9 right inverse for the feasible reflection. T353 freezes the actual matrix from the successful T352 CI log and rechecks it against the reconstructed integer system.

Interpretation: in this particular integral module problem, a specific order-two symmetry survives, while the full dihedral symmetry does not. This is a precise example of an arithmetic obstruction to preserving all symmetries.

## 5. T354–T355: gauge covariance through faces

For orthogonal vertex-frame changes G_v in O(r), edge transports transform by
[
T'_{u\to v}=G_vT_{u\to v}G_u^T.
]
With the frame conventions above, the verified transformation laws are
[
D'_0G_0=G_1D_0,\qquad
D'_1G_1=G_2D_1,
]
and hence
[
D'_1D'_0G_0=G_2D_1D_0.
]
Each square holonomy transforms by conjugation at its base vertex. Consequently, its Frobenius curvature energy is gauge invariant.

The tests use signed-permutation orthogonal matrices and integer cochains, so these regressions are exact in binary arithmetic for the tested finite model. General non-orthogonal GL(r) gauge transformations require transporting stalk inner products and adjoints; they are not claimed here.

## 6. T356: first nonlinear gauge-equivariant layer

The prototype applies
[
z_v=a x_v-b(L_Fx)_v,
qquad
y_v=\sigma(c\lVert z_v\rVert+d)z_v.
]
Scalar coefficients and a norm-based scalar gate preserve orthogonal gauge covariance. Coordinatewise ReLU and fixed vector biases are intentionally avoided because they do not commute with arbitrary orthogonal frame changes.

Masses are restricted to a positive scalar per vertex, acting isotropically on each stalk. The implementation and gauge-equivariance regression pass CI.

This is a minimal nonlinear propagation layer, not a trained network, a benchmark result, or evidence of superiority over Sheaf-MPNN or PolyNSD.

## 7. Exact status and open work

**Established in the current repository**
1. Exact graph-sheaf interpretation of the Q6 degree-zero connection operator.
2. Existing Q6 face holonomy and curved D1D0 obstruction.
3. Orthogonal gauge covariance of vertex, edge and face operators.
4. Orientation invariance of the degree-zero energy.
5. A minimal nonlinear O(r)-equivariant diffusion prototype.
6. Exact integral-section classification and explicit witness for the separate Artinian pairing model.

**Still open**
1. A genuine cellular sheaf on all Q6 cells whose restriction maps satisfy face-poset composition, including a careful separation between flat sheaves and curved connections.
2. Non-orthogonal gauge covariance with transported stalk metrics.
3. Higher-order learned messages on square stalks and a well-defined treatment of curvature.
4. A trained Q6 network and fair task benchmark against graph baselines, Sheaf-MPNN and PolyNSD.
5. A certified spectral interval for each chosen normalization before using Chebyshev scaling.
6. A proved mathematical bridge between the T351 integral symmetry obstruction and the gauge-equivariant cellular-sheaf construction.

## 8. Suggested questions for a research discussion

1. What is the cleanest way to encode the Q6 square-holonomy defect in a higher-order neural sheaf without forcing D1D0=0 on curved data?
2. Can the local/global message-passing equivalence be extended from the graph sheaf Laplacian D0*D0 to a face-aware Hodge operator containing D1*D1?
3. Which gauge-equivariant nonlinearities and spectral filters are most appropriate when stalk frames vary over Q6?
4. Is there a useful categorical or representation-theoretic framework connecting the integral symmetry obstruction in T351–T353 to equivariant sheaf modules?

## 9. Reproducibility pointers

- Q6 graph-sheaf operator: src/q6_sheaf_mpnn_local.py
- Q6 connection/sheaf model: src/q6_sheaf_vision.py
- Q6 covariant D0,D1: src/q6_degree_one_cubical_weitzenboeck.py
- Gauge transformations: src/q6_sheaf_gauge.py
- Edge/face cochain gauge actions: src/q6_sheaf_higher_order_gauge.py
- Nonlinear equivariant layer: src/q6_gauge_equivariant_diffusion.py
- T351–T353 frozen integral witness: research/t353_frozen_integral_section/certificate.json

Relevant merged comparison note: research/Q6_BORGI_SHEAF_MPNN_POLYNSD_AUDIT.md.

All branch/PR statuses should be checked live before a presentation. No PR in the T351–T356 sequence is merged by this brief.
