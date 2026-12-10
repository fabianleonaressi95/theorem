# T241 — Q6 mixed sector versus Johnson-surface first homology

**Status:** OPEN pending reproducible CI execution of the exact restriction, coboundary, and symmetry audit.  
**Depends on:** [T201](T201-q6-kernel-mixed-identification.md), [T228](T228-nonorientable-johnson-surface.md), [T239](T239-johnson-surface-transfer-to-genus11-interface.md), [T240](T240-integral-h1-transfer-snf.md).  
**Audit:** `audits/q6_t241_johnson_mixed_h1_representation.py`.  
**Tests:** `tests/test_q6_t241_johnson_mixed_h1_representation.py`.

## Question

T240 identifies a primitive rank-11 transfer image in the genus-11 orientation cover. T201 identifies a 49-dimensional Q6 mixed sector \(V_{11}\), but also warns that the other 49-dimensional space \(\ker d_3\) is not \(V_{11}\). T241 tests whether the mixed sector has a canonical route to the Johnson \(H^1\), rather than equating dimensions or labels.

## Exact restriction

The 20 Johnson vertices are exactly the weight-three vertices of the six-bit cube. With the T201 convention (low three bits = sign, high three bits = representation), restrict the 49 product contrasts
\[
(\delta_a-\delta_0)_{\rm rep}\otimes(\delta_b-\delta_0)_{\rm sign},
\quad 1\leq a,b\leq7
\]
to those 20 vertices.

The exact integer restriction matrix has shape \(20\times49\) and rank 20. Thus the restricted mixed functions span all vertex 0-cochains on the Johnson surface. This is a surjectivity statement on \(C^0\), not a map to cohomology.

## The canonical coboundary obstruction

Let \(D_0:C^0(\Sigma_J;\mathbb Q)\to C^1(\Sigma_J;\mathbb Q)\) be the simplicial coboundary of the T228 Johnson surface. The audit verifies
\[
\operatorname{rank}D_0=19,\qquad
\operatorname{rank}(D_0R)=19,
\]
where \(R:V_{11}\to C^0(\Sigma_J)\) is restriction. Every resulting edge cochain is a coboundary, hence represents zero in \(H^1\). Therefore the natural composite
\[
V_{11}\xrightarrow{R}C^0(\Sigma_J)\xrightarrow{D_0}C^1(\Sigma_J)
\longrightarrow H^1(\Sigma_J;\mathbb Q)
\]
has rank exactly zero.

This rules out the naive identification of the mixed 49-sector with the rank-11 transfer homology by restricting vertex functions and taking their gradient. It does not rule out a different construction involving additional geometric, edge, or higher-cochain data.

## Symmetry gate

The audit enumerates all 72 block permutations \((S_3\times S_3)\rtimes S_2\) and tests the explicit T228 face set. Exactly two preserve all 60 faces: the identity and the involution with bit permutation \((0,2,1,5,4,3)\). Thus the induced subgroup is \(C_2\), not the full order-72 block group and certainly not the full 4608-element Q6 symmetry group.

For the nontrivial element, the exact characters are
\[
\chi_{H^1}(1)=11,\quad \chi_{H^1}(s)=-1;
\qquad
\chi_{V_{11}}(1)=49,\quad \chi_{V_{11}}(s)=9.
\]
Consequently the \(+1/-1\) eigenspace dimensions are \((5,6)\) on \(H^1\) and \((29,20)\) on \(V_{11}\). The character inner product is
\[
\dim\operatorname{Hom}_{C_2}(V_{11},H^1)
=29\cdot5+20\cdot6=265.
\]
This is the dimension of the space of equivariant linear maps for this small subgroup; it is **not** a multiplicity of an irreducible 49-dimensional representation and does not select a canonical map.

## Scope

- **EXACT_CERTIFICATE:** restriction rank 20, coboundary rank 19, and zero induced \(H^1\) map for the vertex-gradient construction.
- **Not claimed:** a canonical nonzero \(V_{11}\to H^1\) map, an identification of the 49 mixed sector with the rank-11 transfer image, or a physical PSU/Anti-Twin field realization.
