# Q6 A/B subspace-sheaf: exact cochain comparison

**Status: EXACT_CERTIFICATE** for the explicitly defined rational subspace-sheaf candidates and their abstract cellular cochain complexes. **OPEN** for a canonical BBGN/Fano interpretation and for any neural advantage.

## 1. Construction under test

The carrier is the 2-skeleton of the six-cube:
- 64 vertices;
- 192 edges;
- 240 square faces.

The ambient vector space is V = Q e0 direct-sum Q^3. For each cell with direction set I, |I| <= 2, the stalk is

W_I = span_Q(e0, v_k : k in I).

The restriction maps are inclusions of these subspaces. In local bases:
- vertex: [e0];
- edge in direction i: [e0,v_i];
- square in directions i<j: [e0,v_i,v_j].

Every face-poset composition identity holds because the maps are literal inclusions.

## 2. Exact A/B configurations

Both candidates use v0=e1, v1=e2, v2=e3, v3=e1+e2, v4=e2+e3. They differ at v5:

- A: v5=e1+e2+2e3 = v3+v4;
- B: v5=e1+e2+e3.

Thus rank(v3,v4,v5)=2 in A, while the determinant of [v3 v4 v5] is 1 and the rank is 3 in B. All pairs of distinct direction vectors are non-proportional, so all local stalk dimensions on the 2-skeleton agree: 1, 2, 3.

## 3. Crucial theorem-level observation: the 2-skeleton forgets this distinction

In the chosen local bases, every restriction map is the same standard coordinate inclusion:
- vertex to edge: [1] ↦ (1,0);
- vertex to square: [1] ↦ (1,0,0);
- edge i to square (i,j): (a,b) ↦ (a,b,0);
- edge j to square (i,j): (a,b) ↦ (a,0,b).

These matrices contain no information about a linear dependence among three distinct direction vectors, because no cell in the 2-skeleton contains three directions.

Consequently, after forgetting the external embedding W_I subset V, the A and B diagrams are isomorphic as abstract cellular sheaves. Their cellular coboundary matrices are literally identical in the displayed local bases. No gauge-invariant or spectral statistic computed solely from these abstract cochain matrices can distinguish A from B.

This is stronger than observing coincident spectra: it is an explicit isomorphism of the cellular sheaf diagrams on this carrier. To retain the triple-rank datum, one must enrich the object, for example by:
1. including 3-cells (where three directions occur together);
2. retaining the ambient embedding as part of the structure and defining embedding-sensitive observables;
3. adding explicit higher-order incidence data not determined by the 2-skeleton sheaf.

Which enrichment is geometrically canonical for BBGN/Fano remains OPEN.

## 4. Exact cochain matrices and invariants

The script constructs integer matrices for the cellular coboundaries. The cochain dimensions are

dim(C^0,C^1,C^2) = (64,384,720),

with shapes
- delta0: 384 x 64;
- delta1: 720 x 384.

The square orientation is the standard cubical orientation. The script verifies exactly over Z that

delta1 delta0 = 0.

Exact rational ranks are
- rank(delta0)=63;
- rank(delta1)=315.

Therefore the sheaf Betti numbers are
- b0 = 64-63 = 1;
- b1 = 384-63-315 = 6;
- b2 = 720-315 = 405.

These are not the ordinary scalar cohomology Betti numbers of Q6: they belong to this rank-varying cellular sheaf with stalk dimensions 1/2/3.

## 5. Reproduction

Run:
```bash
python scripts/audits/q6_subspace_sheaf_ab_exact_audit.py
```
The script writes `audits/Q6_SUBSPACE_SHEAF_AB_EXACT.json` and asserts the exact ranks, dimensions, and Betti numbers above.

## 6. Interpretation and next step

**Established — EXACT_CERTIFICATE**
- A and B have different ambient triple-rank data.
- Both define valid cellular sheaves on the 2-skeleton.
- Their abstract restriction diagrams and cochain matrices are identical in natural local bases.
- The exact sheaf Betti numbers are (1,6,405).

**OPEN**
- Whether the ambient embedding is part of the intended BBGN geometry and which observables are canonically allowed.
- Whether passing to the 3-skeleton yields a meaningful, geometrically justified distinction.
- Whether a Fano-compatible construction over the correct coefficient field can be lifted to a useful neural architecture.
- Any advantage over GNN, Hodge-GNN, or neural sheaf diffusion.

The immediate research correction is clear: do not spend effort searching for a 2-skeleton Laplacian invariant that distinguishes two abstract sheaves which are already isomorphic. First decide what additional geometric structure is legitimately part of the BBGN model.
