# Q6–Fano–Heawood bridge via a cellular coefficient sheaf

**Classification:** exact finite-dimensional construction; the sheaf transfer and graph correspondence are proved algebraically.  
**Not claimed:** a cellular map from the cubical 2-skeleton to the Heawood graph, a Singer action by cubical automorphisms, or a geometric realization of the abstract \(GL(3,2)\)-action on cubical chains.

## 1. Purpose and logical separation

There are three objects which must not be identified:

1. the cubical 2-skeleton \(Q_6^{(2)}\), with \((f_0,f_1,f_2)=(64,192,240)\) and \(H_2\cong\mathbb Z^{111}\);
2. the Fano point/line incidence geometry;
3. the expanded incidence graph on 63 vertices and the 14-vertex Heawood graph.

A direct chain map from \(Q_6^{(2)}\) to the Heawood graph cannot carry nonzero cubical \(H_1\), since \(H_1(Q_6^{(2)})=0\). The construction below therefore uses a **coefficient-sheaf transfer over the cubical complex**, together with a separate, split graph-chain correspondence. It is a two-leg bridge, not a map identifying the two topologies.

## 2. State space and the Fano quotient

Let \(G=\mathbb F_2^3\), \(X=G\times G\), and let \(P=G\setminus\{0\}\) be the seven points of the Fano plane. Define
\[
\Delta:X\longrightarrow G,\qquad \Delta(x,y)=x+y.
\]
For each \(p\in P\), the fiber
\[
F_p=\{(x,y)\in X:x+y=p\}
\]
has eight elements. The zero fiber is the diagonal
\[
F_0=\{(x,x):x\in G\},
\]
also of size eight.

Work over \(\mathbb Q\). Let \(V_X=\mathbb Q[X]\) and \(V_P=\mathbb Q[P]\). Define
\[
\pi:V_X\longrightarrow V_P,\qquad
\pi(e_{(x,y)})=
\begin{cases}
 e_{x+y},&x+y\ne0,\\
 0,&x+y=0.
\end{cases}
\tag{2.1}
\]
This is a surjective linear map: for every nonzero \(p\), \(e_{(p,0)}\) maps to \(e_p\). Consequently
\[
\operatorname{rank}\pi=7,\qquad \dim\ker\pi=64-7=57.
\]
More precisely,
\[
\ker\pi=
\mathbb Q[F_0]\oplus
\bigoplus_{p\in P}
\left\{\sum_{s\in F_p}a_s e_s:\sum_{s\in F_p}a_s=0\right\},
\tag{2.2}
\]
with dimensions \(8+7\cdot7=57\). Thus the kernel separates into the eight diagonal states and seven independent seven-dimensional zero-sum fiber spaces.

The diagonal action of \(GL(3,2)\) on \(X\), \(g(x,y)=(gx,gy)\), and its natural action on \(P\) make \(\pi\) equivariant:
\[
\pi\,\rho_X(g)=\rho_P(g)\,\pi.
\tag{2.3}
\]
This is an exact representation-theoretic quotient. It does not assert that this \(GL(3,2)\) action preserves the standard cube edges.

## 3. Fano incidence operator

Let \(\mathcal L\) be the seven lines of the Fano plane and define the \(7\times7\) incidence matrix
\[
B_{p,L}=1\quad\Longleftrightarrow\quad p\in L.
\]
Every point lies on three lines and every pair of distinct points lies on exactly one common line. Hence
\[
BB^{\mathsf T}=2I_7+J_7.
\tag{3.1}
\]
The eigenvalues of \(2I_7+J_7\) are \(9\) on the all-ones line and \(2\) with multiplicity six. In particular
\[
\det(BB^{\mathsf T})=9\cdot2^6=576,\qquad |\det B|=24,
\]
so \(B\) is invertible over \(\mathbb Q\). The point-to-line incidence transfer
\[
T=B^{\mathsf T}\pi:V_X\longrightarrow\mathbb Q[\mathcal L]
\tag{3.2}
\]
therefore has rank seven and the same 57-dimensional kernel as \(\pi\). Both stages are \(GL(3,2)\)-equivariant, where \(GL(3,2)\) acts on points and lines.

## 4. Cellular-sheaf lift over the cubical complex

Let \(K=Q_6^{(2)}\), with rational cellular cochains \(C^*(K;\mathbb Q)\). Form the constant cellular sheaves
\[
\underline{V_X},\qquad \underline{V_P},\qquad
\underline{V_{\mathcal L}}
\]
on \(K\), with identity structure maps along every face relation. Equations (2.1) and (3.2) define morphisms of constant cellular sheaves. They induce cochain maps
\[
C^*(K;\underline{V_X})
\xrightarrow{\;\pi\;}
C^*(K;\underline{V_P})
\xrightarrow{\;B^{\mathsf T}\;}
C^*(K;\underline{V_{\mathcal L}}),
\tag{4.1}
\]
which commute with the cubical coboundary by functoriality of the coefficient maps.

Since the coefficient maps are surjective and split as rational vector-space maps, the induced cohomology transfer is surjective in every degree. For the standard cubical 2-skeleton, whose rational Betti numbers are \((1,0,111)\), the degree-two dimensions are
\[
\dim H^2(K;\underline{V_X})=64\cdot111=7104,
\]
\[
\dim H^2(K;\underline{V_P})=
\dim H^2(K;\underline{V_{\mathcal L}})=7\cdot111=777.
\]
The degree-two kernel has dimension
\[
57\cdot111=6327=8\cdot111+7\cdot(7\cdot111).
\tag{4.2}
\]
This gives a precise coefficient-level bridge from cubical cohomology to Fano point and line modules. The 111-dimensional cubical factor is retained; the 57-dimensional coefficient kernel is not misidentified with cubical \(H_2\).

**Interpretation limit.** The constant-sheaf lift is canonical after the state set \(X\) and the difference map \(\Delta\) have been specified, but it is a coefficient extension. It is not evidence that the Singer matrices act as automorphisms of the cubical cell structure, nor does it produce a nonzero map \(H_1(K)\to H_1(\text{Heawood})\).

## 5. The graph-chain leg: expanded incidence graph to Heawood

Define the expanded graph \(E\) with vertices
\[
V(E)=\mathcal L\sqcup(X\setminus F_0)
\]
and an edge between \(L\in\mathcal L\) and \(s=(x,y)\) precisely when \(\Delta(s)\in L\). There are seven line vertices and \(7\cdot8=56\) state vertices, hence 63 vertices. Each Fano line contains three points, each with eight states in its difference fiber, so
\[
|E(E)|=7\cdot3\cdot8=168.
\]
Let \(H\) be the Heawood graph, with point and line vertices and the 21 Fano incidences. The vertex map
\[
q_0(L)=L,\qquad q_0(x,y)=x+y
\]
and edge map
\[
q_1(L,(x,y))=(L,x+y)
\]
define a graph morphism and hence a chain map \(q:C_*(E;\mathbb Q)\to C_*(H;\mathbb Q)\). Every Heawood edge has exactly eight preimage edges.

There is an explicit chain section: send a point \(p\) to the state \((p,0)\), keep every line vertex fixed, and lift the incidence edge \((L,p)\) to \((L,(p,0))\). Thus
\[
q\circ s=\mathrm{id}_{C_*(H)}.
\tag{5.1}
\]
It follows that \(q_*\) is split-surjective on homology. Since both graphs are connected,
\[
\beta_1(E)=168-63+1=106,\qquad
\beta_1(H)=21-14+1=8,
\]
and the kernel on first homology has dimension \(106-8=98\) over \(\mathbb Q\). This 98-dimensional graph-cycle kernel is not cubical \(H_2\), and is not the 57-dimensional coefficient kernel in (2.2).

## 6. The bridge diagram and what it proves

The construction has two compatible but distinct legs:
\[
\begin{array}{ccccc}
C^*(K;\underline{\mathbb Q[X]})
&\xrightarrow{\pi}&
C^*(K;\underline{\mathbb Q[P]})
&\xrightarrow{B^{\mathsf T}}&
C^*(K;\underline{\mathbb Q[\mathcal L]})\\
&&\text{coefficient transfer}&&
\end{array}
\]
and
\[
C_*(E;\mathbb Q)
\;\underset{s}{\stackrel{q}{\rightleftarrows}}\;
C_*(H;\mathbb Q),\qquad q s=I.
\]
The first leg transports cubical cohomology with coefficients; the second leg is a split graph-chain correspondence. They share the same Fano difference/incidence data, but no chain map between the cubical 2-skeleton and the Heawood graph is asserted.

## 7. Literature and scope

The construction uses established frameworks, not a new Hodge theorem:

- J. Hansen and R. Ghrist, *Toward a spectral theory of cellular sheaves*, Journal of Applied and Computational Topology 3 (2019), 315–358, DOI: 10.1007/s41468-019-00038-7. Cellular sheaves assign vector spaces to cells and linear structure maps to incidences; their cochain complexes and Hodge Laplacians generalize graph and cellular Hodge theory.
- K. Adiprasito, J. Huh, and E. Katz, *Hodge theory for combinatorial geometries*, Annals of Mathematics 188 (2018), 381–452, DOI: 10.4007/annals.2018.188.2.1. This proves hard Lefschetz and Hodge–Riemann relations for the matroid Chow ring. It does **not** directly imply a hard Lefschetz theorem for this Q6 cellular sheaf.
- Standard mapping-cone and bicomplex methods provide tools for comparing chain complexes, but a mapping cone requires an actual chain map. The present construction deliberately does not invent a cubical-to-Heawood chain map.

## 8. Status ledger and next exact tasks

| Claim | Status |
|---|---|
| Difference map has seven nonzero fibers of size eight and diagonal fiber of size eight | **PROVED** |
| \(\pi\) is surjective, equivariant, rank 7, kernel 57 | **PROVED** |
| Fano incidence matrix satisfies \(BB^{\mathsf T}=2I+J\), determinant magnitude 24 | **PROVED** |
| Coefficient-sheaf maps commute with cubical coboundary | **PROVED** |
| Degree-two coefficient dimensions 7104, 777, kernel 6327 | **PROVED**, conditional on the stated cubical \(b_2=111\) |
| Expanded graph has 63 vertices and 168 edges | **PROVED** |
| Expanded-to-Heawood graph chain map has an explicit section | **PROVED** |
| Graph homology kernel has dimension 98 | **PROVED** |
| Natural Singer action on the standard cubical cells | **OPEN / obstructed for the previously proposed matrices** |
| A nontrivial cubical-to-Heawood chain map inducing homology transfer | **NOT CLAIMED** |
| A nonconstant cellular sheaf encoding the physical local transition operators | **OPEN** |
| Hodge-Laplacian intertwining between cubical Q6 and Heawood | **OPEN** |

### Reproducible finite checks implemented in the audit

1. Enumerate the seven nonzero vectors and seven Fano lines; verify point degree 3, pairwise line intersection 1, and \(BB^{\mathsf T}=2I+J\).
2. Construct \(\pi\) as a \(7\times64\) integer matrix; verify rank 7 and the fiber-kernel decomposition \(8+7\cdot7\).
3. Construct the 14-by-21 Heawood boundary matrix and the 63-by-168 expanded boundary matrix; verify \(\partial^2=0\), \(q_0\partial_E=\partial_Hq_1\), and \(q s=I\).
4. Compute exact rational ranks to certify cycle ranks 106 and 8 and the induced kernel rank 98.
5. Keep the cellular-sheaf coefficient calculation separate from the graph-chain calculation in both code and reporting.

**Reproduction.** From the repository root run `python3 scripts/audits/q6_fano_heawood_cellular_sheaf_bridge.py` and `python3 -m unittest discover -s tests -p 'test_q6_fano_heawood_cellular_sheaf_bridge.py' -v`. The workflow `.github/workflows/q6-fano-heawood-cellular-sheaf-bridge.yml` runs these checks on relevant pull-request changes.

**Conclusion.** This is a genuine, explicit bridge at the level of equivariant coefficient sheaves and graph-chain correspondences. It preserves the cubical cohomology factor while exposing the Fano quotient and the 98-dimensional graph-cycle kernel. It does not collapse the three topologies into one, and it identifies exactly which further geometric and Hodge-theoretic statements remain open.
