# Part XVII — Cross-reference to the Q6–Fano–Singer literature audit

**Companion repository:** [fabianleonaressi95/BBGN-Research, PR #57](https://github.com/fabianleonaressi95/BBGN-Research/pull/57)  
**Master geometry note:** [PART_XVII_Q6_FANO_SINGER_ANISOTROPIC_MASTER_GEOMETRY.md](https://github.com/fabianleonaressi95/BBGN-Research/blob/research/master-q6-majorana-psu-mobius-integration/geometry/master_integration/PART_XVII_Q6_FANO_SINGER_ANISOTROPIC_MASTER_GEOMETRY.md)  
**Annotated bibliography:** [PART_XVII_LITERATURE_REVIEW_Q6_FANO_SINGER_MAJORANA_MOBIUS_FLUID_KERR.md](https://github.com/fabianleonaressi95/BBGN-Research/blob/research/master-q6-majorana-psu-mobius-integration/references/PART_XVII_LITERATURE_REVIEW_Q6_FANO_SINGER_MAJORANA_MOBIUS_FLUID_KERR.md)

This file is the cross-repository index for Part XVII. The full literature analysis and the Singer/Q6 exact audit live in BBGN-Research to keep the BBGN geometry dossier and its source bibliography together.

## Mathematical points imported into this repository

1. **Singer/Fano:** Singer's 1938 construction gives a regular cyclic action on the seven points of PG(2,2), with cyclic difference set D={0,1,3}.
2. **Real representation:** the regular C7 permutation representation on R7 decomposes as 1⊕2⊕2⊕2. The corresponding four real projectors are defined on the seven-point permutation module, not on the six coordinate axes of Q6.
3. **Q6 compatibility obstruction:** for the explicit GF(2) generator S, S^7=I and the seven nonzero vectors form one Fano orbit, but S(e3)=e1+e2. Hence Singer does not preserve standard Q3 Hamming adjacency, and S⊕S does not preserve standard Q6 adjacency.
4. **Hodge:** for a curved connection, d_nabla^2=F_nabla wedge; a twisted covariant derivative is not automatically a cochain differential. Use the complete degree-k Hodge Laplacian.
5. **Majorana:** a linear involution or a unitary intertwiner of involutions is not by itself a Majorana reality structure; antilinearity, Clifford covariance, signature and the square of charge conjugation must be checked.
6. **Möbius/fluid/Kerr:** distinguish the already specified transverse reversal from a bare sheet swap; separate conservative action from two-sheet dissipation; use Israel for non-null shells and Barrabès–Israel for null shells.

## Status and scope

- Singer/Fano finite geometry and the standard representation-theoretic facts: **SOURCE-ESTABLISHED**.
- Explicit failure of Singer to preserve the standard Q6 cube graph: **EXACT_CERTIFICATE** in BBGN-Research PR #57.
- Canonical Fano-to-Q6 transfer, Singer-derived six-axis metric, curved Hodge complex, physical Majorana identification, common gauge-fluid-Cartan action, and exact rotating Möbius–Kerr matching: **OPEN / CONDITIONAL**, not promoted by bibliography alone.

Do not infer that the full master programme is proved from the finite obstruction certificate. The certificate is a precise compatibility boundary: any future Fano–Q6 bridge must state a new carrier or map rather than silently treating Singer as a symmetry of the standard cube graph.


## Part XVII-B — Explicit Fano incidence refinement

The companion dossier now defines Q6=V⊕V* with point-line incidence φ(v)=0. It refines the mixed 49 states into 21 incident flags and 28 nonincident pairs:
\[
64=1+7+7+21+28.
\]
The Singer difference set D={0,1,3} gives the explicit incidence matrix N_ij, with NN^T=2I+J and det(N)=24. The contragredient GL(3,2) action (v,φ)↦(gv,g^{-T}φ) preserves the pairing; the audit exhausts all 168 group elements.

See [BBGN-Research Part XVII-B dossier](https://github.com/fabianleonaressi95/BBGN-Research/blob/research/master-q6-majorana-psu-mobius-integration/geometry/master_integration/PART_XVII_B_EXPLICIT_FANO_INCIDENCE_Q6_V_DUAL.md) and [exact certificate](https://github.com/fabianleonaressi95/BBGN-Research/blob/research/master-q6-majorana-psu-mobius-integration/certificates/PART_XVII_B_FANO_INCIDENCE_Q6_AUDIT.py). CI run [#53009092257](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53009092257) passed.

This resolves the point/dual-line incidence definition, not the B7-to-Q6 chain map, 64→60 reduction, or transport intertwiner. Those remain OPEN.


## Part XVII-C — B7 into the halved-Q6 clique complex

A further companion dossier constructs an explicit injective simplicial embedding of B7 into the clique complex of the halved Q6 graph (even-parity states with Hamming-distance-2 edges). It preserves the 9 vertices, 21 edges and 14 triangular faces, and its oriented fundamental 2-cycle is certified. This is a derived diagonal/clique carrier, not the standard cubical Q6 complex.

There is a fixed-point obstruction to making this embedding C7-equivariant under the chosen natural Singer action: the B7 rotation fixes two apices, while the point/dual Singer action on V⊕V* fixes only zero. Therefore the explicit embedding is non-equivariant; Fano incidence compatibility remains OPEN.

Dossier: [PART_XVII_C_B7_HALVED_Q6_SIMPLICIAL_EMBEDDING.md](https://github.com/fabianleonaressi95/BBGN-Research/blob/research/master-q6-majorana-psu-mobius-integration/geometry/master_integration/PART_XVII_C_B7_HALVED_Q6_SIMPLICIAL_EMBEDDING.md).
