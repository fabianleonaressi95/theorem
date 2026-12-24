# T386.2 — The Example 5.3 sheaf on the heptagonal bipyramid: exact comparison protocol

**Purpose.** Reconstruct the user's Example 5.3 from the recovered data and set up a reproducible comparison with BGTD torsion. This note distinguishes recovered input data from claims that still require matrix certification.

## 1. The sheaf data recovered for Example 5.3

Let \(B_7\) be the suspension of the 7-cycle, with apices \(A,B\), ring vertices \(v_0,\ldots,v_6\), ring edges \(e_i=[v_i,v_{i+1}]\), and spokes \(s_i^A=[A,v_i]\), \(s_i^B=[B,v_i]\), indices modulo 7. There are 9 vertices, 21 edges and 14 triangular faces.

The reported sheaf has real one-dimensional stalks on every simplex:
\[
\mathcal F(\sigma)=\mathbb R\quad\text{for every }\sigma\in B_7.
\]
The reported vertex weights are
\[
(q_0,\ldots,q_6)=(1,6,11,8,11,6,1),\qquad q_A=q_B=3.
\]
For an incidence \(v\le e=[u,v]\), the restriction \(F_{v\le e}\) is multiplication by the weight of the *other* endpoint. For an incidence \(e\le t\), where \(t\) is a triangle and \(z\) is its vertex opposite \(e\), \(F_{e\le t}\) is multiplication by \(q_z\). Consequently the composite \(F_{v\le t}\) along either of the two edge paths is multiplication by the product of the weights at the other two vertices. This verifies the required path-independence of the reported restriction system.

## 2. The cochain matrices to construct

Choose orientations on all edges and faces. With all stalks equal to \(\mathbb R\),
\[
C^0(\mathcal F)\cong\mathbb R^9,\quad
C^1(\mathcal F)\cong\mathbb R^{21},\quad
C^2(\mathcal F)\cong\mathbb R^{14}.
\]
The sheaf coboundaries are assembled from the weighted restrictions and the ordinary incidence signs:
\[
(d_{\mathcal F}^0x)_e
=\sum_{v\prec e}[e:v]\,F_{v\le e}x_v,
\qquad
(d_{\mathcal F}^1y)_t
=\sum_{e\prec t}[t:e]\,F_{e\le t}y_e.
\]
Path-independence of the restrictions implies
\[
d_{\mathcal F}^1d_{\mathcal F}^0=0.
\]
This identity must still be checked in the chosen orientation and matrix implementation. The sheaf cohomology is then computed from the exact ranks:
\[
\dim H^0=9-\operatorname{rk}d^0_{\mathcal F},\quad
\dim H^1=21-\operatorname{rk}d^0_{\mathcal F}
             -\operatorname{rk}d^1_{\mathcal F},\quad
\dim H^2=14-\operatorname{rk}d^1_{\mathcal F}.
\]
The user's report describes the cohomology as trivial; the ranks and the precise meaning of “trivial” (all degrees versus a specified reduced/cohomological degree) must be recovered from the original manuscript or certified from these matrices before stating a theorem.

## 3. Reported degree-one curvature data

The recovered Example 5.3 data report a degree-one sheaf-Ricci expression
\[
\operatorname{Ric}_{\mathcal F}(e)
=q_u^2+q_v^2+q_{z_1}^2+q_{z_2}^2
-\sum_{\widetilde e\parallel e}q_xq_y,
\]
where \(e=[u,v]\), \(z_1,z_2\) are the opposite vertices in the two incident triangles, and the final sum runs over the edges parallel to \(e\) in the adopted local configuration. The exact definition of the parallel-edge set and its multiplicities must be taken from the manuscript; do not infer it from the abbreviated formula alone.

The recovered table reports strictly positive values on all 21 edges:
- spokes: \(+2\) for indices \(0,6\); \(+2\) for indices \(1,5\); \(+12\) for indices \(2,4\); \(+194\) for index \(3\);
- equatorial edges: \(+8\) for indices \(6,0\); \(+38\) for pairs \(0,1\) and \(5,6\); \(+34\) for pairs \(2,3\) and \(3,4\); \(+116\) for pairs \(1,2\) and \(4,5\).

The side combinatorial curvature was separately reported as \(-1\) on all 14 edges/faces in the user's convention. This is a useful contrast, but the object and normalization of that side curvature must be checked against the original definition before comparing numerical magnitudes.

## 4. How BGTD enters without conflating curvatures

BGTD (Braune–Gillespie–Tong–Desbrun, ACM TOG 44(4), Article 67, 2025, DOI 10.1145/3731197) works on a triangulated Riemannian surface. It defines a discrete metric connection on dual edges and a low-torsion reference connection \(\alpha^{LC}\) by distributing curvature over dual faces. The torsion datum is
\[
\tau_{BGTD}=\alpha-\alpha^{LC}\in C^1(B_7^*;\mathbb R).
\]
Its connection curvature is a dual-face/vertex holonomy quantity.

The Example 5.3 sheaf curvature is instead a degree-one operator term on the sheaf cochain space \(C^1(\mathcal F)\). These are different constructions:
\[
\text{BGTD connection curvature on dual cells}
\quad\ne\quad
\operatorname{Ric}_{\mathcal F}\text{ on sheaf 1-cochains}.
\]
The comparison must be made through an explicitly defined connection Laplacian on the same rank-one-per-simplex coefficient system, or through a specified bundle map intertwining the two operators. Positivity of the two unrelated curvature quantities is not by itself a theorem.

## 5. Exact comparison experiment

A reproducible comparison should proceed as follows.

1. Generate the oriented face-edge and edge-vertex incidence matrices and the weighted restriction matrices from the \(q\)-data.
2. Verify every restriction square commutes and certify \(d^1_{\mathcal F}d^0_{\mathcal F}=0\) over \(\mathbb Z\).
3. Compute exact rational ranks, kernels, images, and all three sheaf cohomology dimensions.
4. Construct the BGTD reference connection on the same geometric embedding, preferably with a barycentric dual as a robust first choice; the BGTD paper notes that circumcentric duals can suffer flipped edges on low-quality meshes.
5. Specify a metric/inner product on each sheaf stalk and the induced adjoints. Form the degree-one sheaf Laplacian
   \[
   \Delta_{\mathcal F,1}
   =d^0_{\mathcal F}(d^0_{\mathcal F})^*
    +(d^1_{\mathcal F})^*d^1_{\mathcal F}.
   \]
6. Specify how the BGTD connection acts on the sheaf's coefficient spaces. Only then define a twisted differential \(d_{\mathcal F,\alpha}\), its Laplacian, and a comparison/intertwining map.
7. Test whether the BGTD torsion offset changes the degree-one curvature term while preserving or changing the kernel. Report eigenvalues only as numerical evidence; use exact ranks for cohomology.
8. Compare with the user's Bochner–Weitzenböck identity only after its precise connection, curvature endomorphism, and Laplacian conventions have been recovered.

## 6. Status and non-claims

- **RECOVERED INPUT:** \(B_7\), all stalks \(\mathbb R\), the weights \(q\), the two incidence restriction rules, the abbreviated degree-one curvature formula, and the reported positive edge values.
- **EXACT CONSEQUENCE (once restrictions are assembled):** path-independence gives \(d^1_{\mathcal F}d^0_{\mathcal F}=0\).
- **NOT YET CERTIFIED:** the numerical ranks/cohomology of the weighted sheaf matrices; the complete definition of \(\widetilde e\parallel e\); the precise interpretation of the reported side curvature; a BGTD-twisted sheaf connection; and a Bochner–Weitzenböck identity relating these operators.
- **IMPORTANT:** do not identify the sheaf's reported positive curvature with BGTD's connection curvature, nor with Cartan torsion. They are distinct types of data.

## References

- Braune, T., Gillespie, M., Tong, Y., Desbrun, M. (2025), *Discrete Torsion of Connection Forms on Simplicial Meshes*, ACM Transactions on Graphics 44(4), Article 67, DOI: 10.1145/3731197.
