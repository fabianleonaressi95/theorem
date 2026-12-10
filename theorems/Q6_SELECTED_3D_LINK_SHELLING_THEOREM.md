# Q6 selected 3D links: shelling theorem and exact audit

**Status:** `EXACT_CERTIFICATE` for the selected-link shelling computation on the audited Q6 model; **not** a codimension-zero métro theorem and **not** a proof of Adiprasito Theorem 9.2.

## 1. Objects

Let (M) be the triangulated PL (6)-sphere used by the Q6 ambient construction. For each ambient (2)-face (\tau), the ambient link (\operatorname{lk}_M(\tau)) is a triangulated PL (3)-sphere. The selected-link audit assigns each tetrahedron in this link the label prescribed by the minimum republic rank in its ambient (6)-simplex. For each distinct prefix threshold, it forms the induced selected tetrahedron subcomplex (K_{\tau,c}).

The construction and threshold convention are implemented in:
- `scripts/audits/q6_selected_3d_link_global_diagnostic.py`;
- `scripts/audits/q6_selected_3d_link_shelling.py`.

## 2. Shelling certificate criterion

Suppose (K_0) is one tetrahedron and (K_i=K_{i-1}\cup \sigma_i), where each (\sigma_i) is a tetrahedron not previously present. Assume
\[
K_{i-1}\cap\sigma_i
\]
is exactly the union of a nonempty proper subset of the four triangular facets of (\sigma_i), including all their subfaces.

Any nonempty proper subset of the boundary facets of a tetrahedron is a PL (2)-disk. Thus each step attaches a PL (3)-ball along a PL (2)-disk in its boundary. By the PL ball-gluing lemma, (K_i) is again a PL (3)-ball. Induction proves:

**Theorem.** An order satisfying the preceding intersection condition is a shelling order and certifies that the resulting pure (3)-complex is a PL (3)-ball.

The audit checks equality of the complete intersection subcomplex, not merely the number of shared triangles. In particular, it rejects a candidate if lower-dimensional intersection faces are not exactly those forced by the shared triangular facets.

The deterministic greedy search is a certificate finder, not a recognition algorithm: if it gets stuck, that is inconclusive and does not imply non-shellability. For this dataset it never gets stuck.

## 3. Exact computation

GitHub Actions workflow `.github/workflows/q6-selected-3d-link-shelling.yml`, run **48309113203**, completed successfully. Its job executed the complete audit and the regression tests (3 passed).

The audited counts are:

| Quantity | Exact count |
|---|---:|
| Ambient (2)-faces (\tau) | 54,832 |
| Distinct threshold states | 192,286 |
| Closed selected states | 54,832 |
| Closed states equal to full ambient link | 54,832 |
| Boundary selected states | 137,454 |
| Boundary states with connected boundary triangle adjacency | 137,454 |
| Boundary states with boundary Euler characteristic (2) | 137,454 |
| Boundary states with a successful greedy shelling | 137,454 |
| Boundary states where greedy search got stuck | 0 |

The shelling orders have lengths between 8 and 190 tetrahedra. The audit reports the full length histogram in the workflow log. The code deterministically reconstructs and checks each order from the underlying ambient triangulation and threshold data.

The closed states are exactly the full ambient links. Since (M) is a PL (6)-sphere and (\dim\tau=2), these links are PL (3)-spheres.

For each of the 137,454 boundary states, the verified shelling order proves that the selected link is a PL (3)-ball. This is stronger than the previously established connectedness and Euler-characteristic diagnostics.

## 4. What this does and does not establish

Established:
1. every selected (3)-dimensional link state is either the complete ambient (S^3) link or a shellably constructed PL (3)-ball;
2. all 192,286 states pass the deterministic incidence and shelling audit;
3. the all-face link-recognition argument can use these (3)-dimensional links as its codimension-three local input, together with the previously audited codimension-two and codimension-one link conditions.

Not established:
1. a codimension-zero selected subcomplex (U\subset M) with the required regular-neighbourhood/star-union identities;
2. Conditions (1)--(3) of Adiprasito's railway construction;
3. the homology injections (5′)--(6′), which in the present (d=7,k=3) case require both (H_0) and (H_1);
4. hereditary metro structure at every terminal link;
5. the hypotheses needed to invoke Theorem 9.2.

In particular, local PL (3)-ball links do not automatically produce a global PL (6)-dimensional metro. The next task is to use these certified local pieces to construct and audit a candidate codimension-zero (U), then prove its global regular-neighbourhood and relative-homology properties.
