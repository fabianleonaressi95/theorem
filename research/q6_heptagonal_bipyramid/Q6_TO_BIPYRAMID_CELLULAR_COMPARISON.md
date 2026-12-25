# Q6 versus the heptagonal bipyramid: chain-level comparison

Status: **OPEN**. This note records the precise gap between the known orbit-level construction and a genuine map of complexes.

## 1. What is already specified

The heptagonal bipyramid has 9 vertices, 21 edges and 14 triangular facets. Its symmetry group \(D_7\) acts by rotations and reflections of the equator while fixing the two apices.

The Q6 state set is \(\mathbb F_2^3\oplus\mathbb F_2^3\), with 64 vertices. A previously constructed equivariant map on the 63 nonzero states assigns one free 14-orbit to the two apices and seven 7-orbits to the seven equatorial vertices. This is a set-level construction.

## 2. Why vertex equivariance is insufficient

A simplicial map must send every simplex to a simplex (possibly a degenerate one). A chain map must additionally commute with the boundary operators. Equivariance of a function on vertices establishes neither property.

For the standard 6-cube, adjacency is Hamming distance one. An invertible linear map on \(\mathbb F_2^3\) preserves vector addition but does not automatically preserve Hamming weight. Consequently, the Singer transformations used to describe the two order-seven modes cannot be assumed to be automorphisms of the standard cube graph.

## 3. Required data for a genuine comparison

A future construction must state:

1. the source complex (the cubical 2-skeleton, or a specified triangulation);
2. the target complex (the bipyramid and its chosen orientation);
3. chain bases and coefficient ring;
4. matrices \(f_0,f_1,f_2\);
5. the chain-map identities
   \[
   \partial^{\mathrm{BP}}_1 f_1=f_0\partial^{Q_6}_1,
   \qquad
   \partial^{\mathrm{BP}}_2 f_2=f_1\partial^{Q_6}_2;
   \]
6. the desired equivariance subgroup and the corresponding representations.

If the proposed map is a quotient, the equivalence relation and quotient-cell incidence must be given explicitly. If it is a simplicial map, the image of each source simplex must be checked.

## 4. Numerical and combinatorial cautions

The equality between the 14 bipyramid facets and the 14 points in two Fano planes is only a cardinality coincidence until an incidence-preserving correspondence is constructed. No identification is claimed here.

Likewise, the bipyramid has \(H_2\cong\mathbb Z\), whereas the standard cubical 2-skeleton of \(Q_6\) has free second homology of rank 111. This difference is a strong constraint on any proposed chain map or homotopy equivalence; it is not, by itself, an obstruction to every possible map.

## 5. Classification of claims

- **PROVED once the boundary-matrix audit passes:** the bipyramid chain complex and its signed \(D_7\)-action satisfy the chain identities.
- **OPEN:** a canonical or geometrically meaningful chain map from the Q6 cubical 2-skeleton to the bipyramid.
- **NOT CLAIMED:** a simplicial/cellular realization of the orbit-level 63-to-9 map, or an identification of bipyramid faces with Fano lines.
