# 64-TG: geometric-connectivity audit of the candidate IVM split

## Question

The exact axial-incidence reconstruction identifies a 40-cell complement to the 24 cells assigned to the eight corner stars. A canonical determinant sign divides those 40 cells into two sets of 20. This numerical balance was previously recorded as a *candidate* correspondence to the two 20-tetrahedron isotropic vector matrices (IVMs) described by Jerry Gin.

Gin's text describes an IVM as a tetrahedral pyramid with four layers containing 10, 6, 3, and 1 tetrahedra, and describes two IVMs as composing the 40-cell star-tetrahedron structure. See Jerry Gin, *Fundamental Pattern and Consciousness* (2016), pp. 107–109:
https://cosmosandhistory.org/index.php/journal/article/view/553

## Exact test

The audit regenerates the same FCC/D3 coordinate model and the exact 40-cell base set. It then builds three contact graphs on the tetrahedra:

1. two tetrahedra are adjacent if they share a vertex;
2. two tetrahedra are adjacent if they share an edge;
3. two tetrahedra are adjacent if they share a triangular face.

For each of the two 20-cell determinant-sign classes, the exact component sizes are:

| Contact relation | Positive class | Negative class |
|---|---:|---:|
| Shared vertex | 16 + 1 + 1 + 1 + 1 | 16 + 1 + 1 + 1 + 1 |
| Shared edge | 1 repeated 20 times | 1 repeated 20 times |
| Shared triangular face | 1 repeated 20 times | 1 repeated 20 times |

The full 40-cell base set, in contrast, is connected under shared-vertex incidence.

## Result and interpretation

The 20/20 signed-determinant split is an exact arithmetic count, but **it is not a geometric partition into two contact-connected IVMs** under any of these natural simplicial contact relations. In particular, it cannot be used as evidence for the source's 10+6+3+1 layering.

This is a negative result about the *orientation partition*, not a proof that no two-20-cell IVM decomposition exists in the 64-TG. An alternative geometric partition and a source-faithful layer rule remain open. No historical identity with Gin's figure is claimed.

## Reproduction

```bash
python scripts/audit_64tg_ivm_geometric_connectivity.py
python -m unittest discover -s tests -p 'test_64tg_ivm_geometric_connectivity.py' -v
```

Epistemic labels:

- 40-cell base set: `EXACT_FROM_INTEGER_AXIAL_INCIDENCE`
- 20+20 determinant count: `EXACT_ARITHMETIC_COUNT_ONLY`
- determinant classes as two IVMs: `REJECTED_AS_CONTACT_CONNECTED_IVMS`
- alternative two-IVM partition: `OPEN`
- 10+6+3+1 layering: `OPEN`
- historical identity: `NOT_ESTABLISHED`
