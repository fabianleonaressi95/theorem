# T170 — Homological obstruction to a manifold-preserving resolution of the Q6 cubical 4-skeleton

**Classification:** exact integral homology obstruction. The raw Q6 cubical 4-skeleton cannot be homotopy equivalent to any connected compact PL 4-manifold, with or without boundary. A manifold construction must change the 4-skeleton's homotopy type; retaining only the Q6 square 2-skeleton, as in T167, is a different and consistent construction.

**Dependencies:** T163 (60 four-cells and 160 triple 3-faces); T166 (vertex-link obstruction); T167 (4D handlebody thickening of the square 2-skeleton); T168 (deterministic square attaching words).

## 1. The raw cubical 4-skeleton

Let \(K=I^6_{(4)}\) be the subcomplex of the six-cube containing all coordinate faces of dimensions zero through four. Its cellular chain-group ranks are
\[
(C_0,C_1,C_2,C_3,C_4)=(64,192,240,160,60).
\]
The full six-cube is contractible, so its cellular chain complex is exact in positive degrees. The exact boundary ranks are
\[
\operatorname{rank}\partial_1=63,\quad
\operatorname{rank}\partial_2=129,\quad
\operatorname{rank}\partial_3=111,\quad
\operatorname{rank}\partial_4=49,\quad
\operatorname{rank}\partial_5=11.
\]
They are reproduced by exact Gaussian elimination over \(\mathbb Q\) in scripts/audit_q6_q6_4skeleton_homology_t170.py.

## 2. Homology of the truncated 4-skeleton

In \(K\), there are no 5-cells. Therefore
\[
H_4(K;\mathbb Z)=\ker(\partial_4:C_4\to C_3).
\]
The rank-nullity theorem gives
\[
\operatorname{rank}H_4(K)=60-49=11.
\]
The kernel is a subgroup of the free abelian group \(C_4\), hence is free abelian. Exactness of the full six-cube chain complex shows the lower homology vanishes. Thus
\[
\boxed{(H_0,H_1,H_2,H_3,H_4)(K)
=(\mathbb Z,0,0,0,\mathbb Z^{11}).}
\]
Its Euler characteristic is
\[
\chi(K)=64-192+240-160+60=12
=1+11.
\]

The rank-11 top homology is exactly the image of the omitted 5-boundary in the full cube:
\[
\ker\partial_4=\operatorname{im}\partial_5,\qquad
\operatorname{rank}\operatorname{im}\partial_5=12-1=11.
\]
Truncating at dimension four removes the 5-cells that would fill these eleven independent 4-cycles.

## 3. No connected 4-manifold can preserve this homotopy type

For a connected compact 4-manifold \(M\):
- if \(\partial M\ne\varnothing\), then \(H_4(M;\mathbb Z)=0\);
- if \(M\) is closed and orientable, then \(H_4(M;\mathbb Z)\cong\mathbb Z\);
- if \(M\) is closed and nonorientable, then \(H_4(M;\mathbb Z)=0\).

In every case,
\[
\operatorname{rank}H_4(M;\mathbb Z)\le1.
\]
Homotopy equivalence preserves integral homology. Since \(K\) has \(\operatorname{rank}H_4(K)=11\), it follows that
\[
\boxed{K\not\simeq M}
\]
for every connected compact 4-manifold \(M\), in particular every connected compact PL 4-manifold.

This is stronger than the local T166 link obstruction. Even a hypothetical modification that repaired every vertex link but preserved the homotopy type of the raw 4-skeleton could not produce a 4-manifold.

## 4. Consequence for T164 and T167

T164's local quaternionic junction replacements cannot yield a manifold while preserving all the homotopy data of \(K\). A successful global resolution must alter the 4-dimensional topology: it must remove, identify, or otherwise change the eleven independent top-dimensional homology classes, in addition to repairing the local links.

T167 avoids this obstruction by retaining only the Q6 square 2-skeleton \(Q_6^{(2)}\) as a spine. That 2-complex has
\[
H_1=0,\qquad H_2\cong\mathbb Z^{111},\qquad H_4=0,
\]
and admits the stated smooth 4D 0/1/2-handlebody thickening. This is compatible with a 4-manifold, but it does not retain the 160 triple 3-faces or 60 four-cells of \(K\).

Therefore there are now two mathematically distinct routes:

1. **Full 4-skeleton route:** a resolution may exist only if it changes the homotopy type and discharges the eleven \(H_4\) classes; every new vertex link must then be certified.
2. **Square-spine route:** use T167's manifold thickening, but explicitly construct new attaching maps for the 160/60 higher-dimensional strata; these are not inherited automatically.

## 5. Reproduction

Run:
\`\`\`bash
python scripts/audit_q6_q6_4skeleton_homology_t170.py
python -m unittest discover -s tests -p "test_q6_4skeleton_homology_t170.py" -v
\`\`\`

The audit uses rational row reduction, not floating rank thresholds.

## 6. Evidence classification

- **PROVED EXACTLY:** the Q6 cubical 4-skeleton has \(H_4\cong\mathbb Z^{11}\).
- **PROVED EXACTLY:** no connected compact 4-manifold can be homotopy equivalent to that 4-skeleton.
- **PROVED EXACTLY:** a manifold-preserving resolution of the raw 4-skeleton is impossible; a successful resolution must change its homotopy type.
- **OPEN:** an explicit topology-changing PL resolution with certified \(S^3\)/3-ball vertex links; or a complete extension of T167's square-spine handlebody carrying the 160/60 higher-cell data, together with global Cartan/spin fields and continuum convergence.

This is a no-go theorem for preserving the raw 4-skeleton's homotopy type, not a no-go theorem for all Q6-derived 4-manifold models.
