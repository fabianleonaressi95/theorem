# Three exact geometry backends: real jets, p-adic balls, and ideals

## Scope
This extension adds three distinct small exact backends. It does not claim a universal metric shared by the coefficient systems.

## A. Real and first-order hyperreal proxy
The real sphere family remains the Euclidean baseline; the existing four-open-octant condition is meaningful there. For infinitesimal deformation we implement dual numbers Q[ε]/(ε²), with x=a+bε and standard-part map st(x)=a. This is a first-order jet algebra and a controlled proxy for first-order infinitesimal calculations, NOT a full hyperreal field or an ultrapower. In particular ε²=0 here, whereas a nonzero hyperreal infinitesimal has ε²≠0.
For a 1D quadric residual F=(x-c)²-r², the implementation retains the first-order coefficient exactly. The full hyperreal backend and surreal arithmetic remain OPEN.

## B. p-adic geometry
For rational x and prime p, compute v_p(x), with v_p(0)=+∞. A p-adic ball is B(c,k)={x in Q: v_p(x-c)>=k}. The implementation tests membership and the ultrametric nesting/disjointness rule for two balls over the same p. These are rational sample points in Q_p, not a complete enumeration of Q_p or a Euclidean projection model. Replace Cartesian octants by valuation and residue strata.

## C. Ideal geometry
Implement principal ideals in Q[x] using exact rational polynomial arithmetic. In the PID Q[x], (f)+(g)=(gcd(f,g)); consequently V((f)+(g))=V(f) intersect V(g). This is an exact algebraic-geometric intersection backend in one variable. It does not yet handle multivariate Gröbner bases, non-principal ideals, rings of integers, or ideal class groups.

## Validation
Tests cover dual-number nilpotence and first-order residuals; p-adic valuations, ball containment and disjointness; and exact polynomial gcd/ideal-sum zero-locus intersections.

## Status
- REAL: existing rational Euclidean sphere-section engine; four-octant audit remains specific to real coordinates.
- HYPERREAL: first-order dual-number proxy IMPLEMENTED; full hyperreal field OPEN.
- P-ADIC: rational valuation and ball backend IMPLEMENTED; full local-field geometry OPEN.
- IDEALS: principal ideals in Q[x] IMPLEMENTED; multivariate and number-ring ideal theory OPEN.
- SURREALS: symbolic model selection and implementation OPEN.