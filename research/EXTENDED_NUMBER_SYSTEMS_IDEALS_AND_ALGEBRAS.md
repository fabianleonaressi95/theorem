# Extended catalog of number systems and ideal structures

## Purpose and status
This catalog extends the sphere-family framework without claiming every algebra is a field or carries Euclidean geometry. A sphere-like locus is interpreted only after its coefficient object, operations, quadratic form, topology/valuation, and admissible transformations are declared.
Status: EXACT means algebraic definition; MODEL-DEPENDENT requires a chosen representation/topology; IMPLEMENTATION-OPEN means catalogued but no complete backend; NOT-A-FIELD marks useful non-field structures.

## 1. Number systems and coefficient domains
Classical domains: N, Z, Q, R, C. Also algebraic number fields K/Q, rings of integers O_K, quadratic and cyclotomic fields, algebraic closures, and splitting fields.
Finite arithmetic: finite fields F_q (including F_p and F_(p^m)); residue rings Z/nZ (usually not fields); localizations S^-1 A; quotient rings; polynomial and rational-function rings.
Series domains: formal power series K[[t]], Laurent series K((t)), Puiseux series when permitted, Hahn-series fields, and valued function fields such as F_q(t).
Non-Archimedean domains: hyperreals *R; surreals No; p-adic fields Q_p and finite extensions; p-adic integers Z_p; valuation rings and residue fields; Laurent-series valued fields; Levi-Civita fields. Hyperreal constructions depend on a model. No is a proper class, so computation needs a set-sized fragment.
Adeles and ideles are restricted products of local completions, not ordinary scalar fields for one Euclidean sphere.

## 2. Ideals and ideal numbers
An ideal is not, in modern algebra, an additional kind of scalar number. For a commutative ring A, an ideal I is an additive subgroup with aI contained in I for every a in A. Important cases include principal, prime, maximal, radical, fractional, and invertible ideals; Dedekind domains; ideal class groups; quotient rings A/I; and localization at prime ideals.
Kummer's ideal numbers are a historical precursor to modern ideal theory, introduced to restore unique factorization where ordinary elements do not factor uniquely. They must be distinguished from modern ideals as subsets/objects of a ring.
Ideals define algebraic loci V(I) = {x : f(x)=0 for every f in I}. Intersections satisfy V(I) intersect V(J) = V(I+J). This is algebraic geometry, not automatically metric sphere geometry. Represent ideals by generators, bases/lattices where available, or exact CAS ideal objects.

## 3. Hypercomplex and alternative algebras
Quaternions H are associative, noncommutative real division algebras; conjugation and norm support 3D rotations. Octonions O are noncommutative and nonassociative normed division algebras; they are alternative, so multiplication order matters. Sedenions and higher Cayley-Dickson algebras are nonassociative and have zero divisors from dimension 16 onward.
Split-complex (hyperbolic) numbers a+bj with j^2=+1 have zero divisors and an indefinite quadratic form. Dual numbers a+bε with ε^2=0 encode first-order/tangent deformations. Clifford/geometric algebras Cl(p,q) encode quadratic forms, reflections, and multivectors. Matrix algebras M_n(K) encode linear operators and composition.
These are algebras, not generally fields. A sphere equation needs an explicitly chosen norm or quadratic form; multiplication alone does not determine one.

## 4. Tropical, Boolean, and related structures
Tropical min-plus/max-plus semirings use min/max as addition and ordinary addition as multiplication; they support valuations and degenerations. Boolean semirings use OR/AND for incidence and reachability. Idempotent semirings, fuzzy numbers, interval arithmetic, truncated polynomial rings, and jet algebras are useful but are not fields.
These structures can encode combinatorial shadows, uncertainty, or limiting geometries, not direct substitutes for real metric geometry.

## 5. Geometry contract
For every coefficient object declare: (1) category: field, ring, division algebra, nonassociative algebra, semiring, ideal or module; (2) operations and characteristic; (3) quadratic form and degeneracy/isotropy; (4) topology, order, absolute value or valuation; (5) meanings of sphere, intersection, projection and octant; (6) exact equality versus numerical, infinitesimal or valuation equivalence.
The real four-octant condition applies only to ordered real coordinates (and specified ordered extensions such as hyperreals). It does not transfer unchanged to C, Q_p, finite fields, tropical semirings, or noncommutative algebras. For p-adics use valuation shells/residue classes; for finite fields count points; for ideals use varieties and quotient structure; for Clifford algebras use the underlying quadratic module.

## 6. Implementation plan and non-claims
The existing rational sphere-section and rational p-adic valuation routines remain the only claimed numerical backends unless tests establish more. This catalog is a taxonomy and contract, not an implementation of every listed system.
Next backends: finite-field point counts for quadratic level sets; exact ideals/varieties over small number fields or polynomial rings; dual-number first-order sphere deformation; split-complex and Clifford examples; p-adic residue/valuation shell enumeration; finite symbolic fragments for hyperreal and surreal arithmetic.
No claim is made that varying sphere radii alone generates all number systems, that every algebra admits a positive norm, or that all ideal classes can be represented by one Euclidean sphere construction.