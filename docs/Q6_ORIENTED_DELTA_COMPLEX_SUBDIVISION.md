# Q6 oriented Δ-complex: square-to-two-triangle subdivision

**Status: EXACT_CERTIFICATE** for the finite oriented subdivision and its integral chain identities.

## 1. Orientation convention

A simplex is an ordered generator modulo the alternating relation
[
[v_{sigma(0)},\ldots,v_{sigma(k)}]
=\operatorname{sgn}(\sigma)[v_0,\ldots,v_k].
]
In particular, reversing the orientation of a triangle changes its chain by a minus sign; it does not change its underlying geometric support or relabel its vertices.

The boundary is
[
\partial[v_0,\ldots,v_k]
=\sum_{r=0}^{k}(-1)^r
[v_0,\ldots,\widehat v_r,\ldots,v_k].
]
For a triangle,
[
\partial[v_0,v_1,v_2]
=[v_1,v_2]-[v_0,v_2]+[v_0,v_1].
]

This is the convention explained in the accepted answer to “Orientation of Δ-complex structure” (Mathematics Stack Exchange, question 4121970): an odd permutation gives the negative generator. Vertex names, however, refer to globally identified 0-cells and must remain consistent under face identifications.

## 2. Q6 square subdivision

For every square of Q6, choose axes i<j and let its cyclically ordered vertices be
[
v_{00},\ v_{10},\ v_{11},\ v_{01}.
]
Orient the square by (+e_i\wedge +e_j), and split it along the diagonal (v_{00}v_{11}):
[
\tau_1=[v_{00},v_{10},v_{11}],\qquad
\tau_2=[v_{00},v_{11},v_{01}].
]
Both triangles inherit the orientation of the square. Their boundaries are
[
\partial\tau_1=
[v_{10},v_{11}]-[v_{00},v_{11}]+[v_{00},v_{10}],
]
[
\partial\tau_2=
[v_{11},v_{01}]-[v_{00},v_{01}]+[v_{00},v_{11}].
]
Adding gives
[
\boxed{
\partial(\tau_1+\tau_2)
=[v_{00},v_{10}]+[v_{10},v_{11}]
+[v_{11},v_{01}]+[v_{01},v_{00}].
}
]
The shared diagonal cancels as
[
-[v_{00},v_{11}]+[v_{00},v_{11}]=0.
]
If one triangle is assigned the opposite orientation without changing its coefficient, this cancellation fails. Equivalently, reverse that triangle and also reverse its chain coefficient.

## 3. Counts and chain matrices

The Q6 square 2-skeleton has 64 vertices, 192 cube edges, and 240 squares. Splitting every square adds one distinct diagonal per square and doubles the 2-cells:
[
f_0=64,\quad f_1=192+240=432,\quad f_2=480.
]
The integer incidence matrices have shapes
[
D_1\in\mathbb Z^{64\times432},\qquad
D_2\in\mathbb Z^{432\times480}.
]
The finite audit constructs these matrices from globally ordered vertex and edge generators and verifies
[
\boxed{D_1D_2=0}
]
over the integers, as well as the square-by-square perimeter identity and orientation-reversal sign rule.

This is an actual simplicial subdivision of each square face. It does not triangulate the entire 6-cube: the present certificate concerns the 2-skeleton only.

## 4. Δ-complex versus simplicial complex

A Δ-complex permits distinct characteristic simplices to have the same vertex list after identifications, and face maps need not be inclusions of abstract vertex subsets. Therefore a global vertex order alone is not a substitute for checking attaching maps and face identifications.

For the Q6 square subdivision used here, each square has four distinct vertices, and each diagonal is uniquely determined by its pair of opposite vertices and the two varying coordinate axes. The construction is an ordinary simplicial complex on this 2-skeleton, with the displayed global generators. If later quotienting identifies vertices or edges (for example in a two-sheet or antipodal quotient), the quotient must be rebuilt as a Δ-complex or CW complex and its attaching maps re-audited; one must not reuse the unquotiented incidence matrices blindly.

## 5. Relation to Kirchhoff and FEEC

The identity (D_1D_2=0) is the discrete statement that the boundary of a boundary vanishes. For an edge 1-chain (j), (D_1j) is its vertex boundary; for a triangle 2-chain (s), (D_2s) is its oriented edge boundary. This topological identity is independent of metric weights, Hodge stars, constitutive laws, and physical source terms.

It is therefore the correct orientation foundation for subsequent flux and Hodge-Laplacian constructions, but it does not by itself prove a Kirchhoff constitutive law, Frolov–Zelnikov dynamics, or PSU/Anti-Twin charge transfer.

## 6. Reproducibility

Implementation: `audits/q6_delta_complex_orientation.py`.

Regression tests: `tests/test_q6_delta_complex_orientation.py`.

Run:
```bash
python -m pytest -q tests/test_q6_delta_complex_orientation.py
python audits/q6_delta_complex_orientation.py
```
