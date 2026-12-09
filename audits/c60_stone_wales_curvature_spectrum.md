# C60 Stone–Wales defects: discrete curvature and dual spectral audit

**Status:** mathematical framework and executable audit specification.  
**Epistemic labels:** theorem / definition / computational test / open question.  
**Scope:** the C60 fullerene graph and a specified Stone–Wales bond rotation. This document does not claim that a new physical law or a literature-priority result has been established.

## 1. Aim

Represent a fullerene and its Stone–Wales (SW) rearrangement as polygonal cell complexes. Separate:

1. global topology, which remains that of the sphere when the rearrangement is a valid local retessellation;
2. local combinatorial curvature, whose distribution may change;
3. spectra of operators built from the dual graph and curvature;
4. molecular energetics, which require an independently specified physical model.

A crucial caution: do **not** assume that an SW operation preserves the face-size census (12\times5+20\times6). The operation must be applied to the actual edge/face incidence data, and the resulting pentagon/hexagon/heptagon census must be measured. In particular, the familiar (5\!-​7\!-​7\!-​5) local motif must not be conflated with a claim about every fullerene SW site.

## 2. Fullerene cell-complex identities

Let (K) be a cellular decomposition of the sphere with 1-skeleton a cubic planar graph. Write (V,E,F) for its numbers of vertices, edges and faces, and let (n_f) be the number of sides of face (f).

For a fullerene:
\[
3V=2E,\qquad V-E+F=2,\qquad \sum_{f\in F}n_f=2E.
\]

Define the face curvature
\[
\boxed{\kappa(f)=6-n_f.}
\]

Then
\[
\begin{aligned}
\sum_{f\in F}\kappa(f)
 &=6F-\sum_f n_f\\
 &=6F-2E\\
 &=6(2-V+E)-2E\\
 &=12+4E-6V\\
 &=12,
\end{aligned}
\]
where the final equality uses (2E=3V).

**Theorem 1 (discrete curvature sum).** For every cubic cellular decomposition of the sphere,
\[
\boxed{\sum_f\kappa(f)=12.}
\]

This is an exact combinatorial identity. It is not specific to C60 and is not, by itself, a new discovery.

For ideal C60, the familiar census is (V=60,E=90,F=32), with twelve pentagons and twenty hexagons. Its curvature sum is (12(1)+20(0)=12).

For any proposed SW product, the same theorem applies if the output remains a valid cubic spherical cellulation. The local face census is an audit output, not an assumption.

## 3. Dual curvature operator

Let (G^*=(F,E^*)) be the face-dual graph: one dual vertex per primal face, with dual adjacency when two faces share an edge. Let
\[
L^*=D^*-A^*
\]
be its combinatorial Laplacian, and let (K=\operatorname{diag}(\kappa(f))).

For a real parameter \(\alpha\), define
\[
\boxed{H_\alpha=L^*+\alpha K.}
\]
Its characteristic polynomial
\[
\boxed{P_K(\lambda,\alpha)=\det(\lambda I-H_\alpha)}
\]
and its ordered eigenvalue list are invariant under relabelling of faces. Under a relabelling, (H_\alpha) changes by permutation conjugation.

This is a **defined candidate descriptor**, not yet a demonstrated complete invariant of fullerene isomers. Non-isomorphic decorated dual graphs can be cospectral. Therefore equality of spectra does not prove isomorphism, and spectral separation must be tested rather than presumed.

A useful baseline is the pair of descriptors:
- the curvature multiset \(\{\kappa(f)\}\), which records face sizes only;
- the dual curvature spectrum of \(H_\alpha\), which also depends on how faces are adjacent.

The second can distinguish some arrangements with the same face-size multiset, but this requires computation.

## 4. Local pentagon adjacency

For the special ideal-C60 census, define \(p_f=1\) on pentagons and zero otherwise. Then
\[
A_{55}=\frac12\sum_{f,g}A^*_{fg}p_fp_g
\]
counts shared edges between pentagons. The isolated-pentagon rule gives \(A_{55}=0\) for ideal C60.

For an SW product, do not assume that this remains zero. Compute it from the resulting face list. For outputs containing heptagons, retain the full curvature \(\kappa(f)=6-n_f\); the pentagon-only indicator loses information.

## 5. Chain-complex compatibility

For a cellular complex, let
\[
C_2(K)\xrightarrow{\partial_2}C_1(K)
\xrightarrow{\partial_1}C_0(K),\qquad
\partial_1\partial_2=0.
\]

If a specified local move is represented by chain maps \(S_i:C_i(K)\to C_i(K')\), require
\[
\boxed{\partial_i' S_i=S_{i-1}\partial_i,\quad i=1,2.}
\]

If each \(S_i\) is an isomorphism, the complexes are chain-isomorphic and have isomorphic homology. If the move is only a homotopy equivalence, state and verify that weaker property instead. Do not infer chain-isomorphism merely from the visual appearance of a bond rotation.

For a spherical cellulation, the expected homology is
\[
H_0\cong\mathbb Z,\qquad H_1=0,\qquad H_2\cong\mathbb Z.
\]

## 6. Reproducible audit code

Input convention: `faces` is a list of cyclic vertex lists, one per face. Vertex labels must be hashable. The routine verifies a closed cubic spherical cellulation, constructs the dual graph, computes face curvature, pentagon adjacency, and the spectrum of \(H_\alpha\).

```python
from collections import Counter
import numpy as np

def audit_fullerene_faces(faces, alpha=1.0, expected_vertices=None):
    faces = [list(face) for face in faces]
    if not faces or any(len(face) < 3 for face in faces):
        raise ValueError("Every face must be a cycle of length >= 3.")

    edge_incidence = Counter()
    vertex_degree = Counter()

    for face in faces:
        if len(set(face)) != len(face):
            raise ValueError("A face cycle repeats a vertex.")
        for v in face:
            vertex_degree[v] += 1
        for i, u in enumerate(face):
            v = face[(i + 1) % len(face)]
            edge = frozenset((u, v))
            if len(edge) != 2:
                raise ValueError("Loop edge detected.")
            edge_incidence[edge] += 1

    vertices = set(vertex_degree)
    V, E, F = len(vertices), len(edge_incidence), len(faces)

    if expected_vertices is not None and V != expected_vertices:
        raise AssertionError((V, expected_vertices))
    if any(d != 3 for d in vertex_degree.values()):
        raise AssertionError("Primal graph is not cubic.")
    if any(count != 2 for count in edge_incidence.values()):
        raise AssertionError("Not a closed 2-manifold edge incidence.")
    if V - E + F != 2:
        raise AssertionError("Euler characteristic is not 2.")

    sizes = np.array([len(face) for face in faces], dtype=int)
    curvature = 6 - sizes
    if int(curvature.sum()) != 12:
        raise AssertionError("Discrete curvature sum failed.")

    # Construct face-dual adjacency from shared primal edges.
    edge_faces = {}
    for fi, face in enumerate(faces):
        for i, u in enumerate(face):
            v = face[(i + 1) % len(face)]
            edge_faces.setdefault(frozenset((u, v)), []).append(fi)

    A = np.zeros((F, F), dtype=float)
    for incident in edge_faces.values():
        if len(incident) != 2:
            raise AssertionError("Each primal edge must border two faces.")
        i, j = incident
        A[i, j] += 1.0
        A[j, i] += 1.0

    if not np.allclose(A, A.T):
        raise AssertionError("Dual adjacency is not symmetric.")

    L = np.diag(A.sum(axis=1)) - A
    H = L + alpha * np.diag(curvature.astype(float))
    spectrum = np.linalg.eigvalsh(H)

    p = (sizes == 5).astype(float)
    A55 = int(round(0.5 * p @ A @ p))

    return {
        "V": V, "E": E, "F": F,
        "face_size_census": dict(sorted(Counter(sizes).items())),
        "curvature_census": dict(sorted(Counter(curvature).items())),
        "curvature_sum": int(curvature.sum()),
        "pentagon_adjacencies": A55,
        "dual_spectrum": spectrum,
        "dual_adjacency": A,
        "curvature": curvature,
    }
```

The code validates a supplied face decomposition; it does **not** generate or certify the Stone–Wales move itself. The move generator must independently update the graph and reconstruct its faces. Run this audit on the pristine C60 and on every generated SW output.

## 7. Required test matrix

For each starting bond/site and each generated product, record:

| Test | Required result |
|---|---|
| Primal graph | connected, simple, cubic |
| Face incidence | every edge incident to exactly two faces |
| Euler | \(V-E+F=2\) |
| Curvature | \(\sum_f(6-n_f)=12\) |
| Face census | measured, never hard-coded |
| Dual graph | 32 vertices only when the output has 32 faces |
| \(A_{55}\) | computed from actual dual adjacency |
| \(H_\alpha\) | spectrum for declared \(\alpha\) values |
| Chain maps | boundary-commutation identities checked exactly |
| Homology | computed or certified independently |

Use several \(\alpha\) values, including \(0\), and report them explicitly. At \(\alpha=0\), the operator reduces to the ordinary dual Laplacian and contains no curvature potential.

## 8. Falsifiable research questions

**Q1. Spectral separation.** Does the curvature-decorated dual spectrum distinguish the ideal C60 from each non-isomorphic SW product? A positive result for a finite set is a computational observation, not a universal theorem.

**Q2. Isomer classification.** Does the pair (dual graph, face-curvature decoration) distinguish the configurations more effectively than face census or ordinary dual spectrum? Compare against graph-isomorphism canonical forms.

**Q3. Energetic correlation.** Across independently optimized structures, do changes in spectral descriptors correlate with relative energies or activation barriers? This requires a stated electronic-structure or validated force-field protocol, geometry relaxation, and uncertainty analysis. A Hückel gap or MMFF energy alone does not establish a physical law.

**Q4. Vesica connection.** Can a geometrically specified Vesica construction select a canonical frame or invariant of the C60 dual complex? This remains an open conjectural direction until the construction is defined without inserting the desired symmetry by hand and tested against alternatives.

## 9. Claims policy

### Established / exact
- The ideal C60 fullerene has 60 vertices, 90 edges and 32 faces, with the familiar 12-pentagon/20-hexagon census.
- The curvature sum theorem above follows exactly from cubicity and Euler's formula.
- The dual curvature operator is well-defined and invariant under relabelling.

### Must be verified from repository data
- The exact list and count of SW sites represented in the existing audit.
- The face lists before and after each move.
- The boundary-commutation identities for the actual stored chain maps.
- The spectra, pentagon adjacency counts and any isomer separation.

### Not claimed
- A new physical law.
- A complete spectral classification of C60 isomers.
- Experimental validation.
- A proof that the Vesica selects the C60 frame.
- That every SW operation preserves the ideal C60 face census.

## 10. Acceptance criteria for a publishable computational result

1. Archive the exact input graph and face cycles for every configuration.
2. Record the move as an explicit edge/adjacency rewrite with a deterministic identifier.
3. Reconstruct faces independently after the rewrite.
4. Pass all incidence, cubicity, Euler and curvature checks.
5. Compare canonical graph-isomorphism labels and dual-curvature spectra.
6. Reproduce the results from a clean environment with pinned dependencies.
7. Keep mathematical identities, numerical observations and physical interpretations in separate sections.

**Suggested commit message:** `Add C60 Stone-Wales curvature and dual-spectrum audit specification`
