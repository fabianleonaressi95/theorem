# Sphere families over distinct number systems

## Scope and status

This note separates a common algebraic template from the different geometries carried by its coefficient systems. It does **not** claim that one Euclidean construction literally realizes every number system.

Status labels:
- **EXACT**: identities proved algebraically in the stated setting.
- **IMPLEMENTED**: executable rational and valuation utilities in `scripts/sphere_number_systems.py`.
- **CONDITIONAL**: requires a chosen quadratic form, involution, ordering, or model of the coefficient system.
- **OPEN**: a full computational surreal backend and a general non-Archimedean projection/intersection engine.

## 1. Common sphere equation

Let (K) be a commutative field of characteristic different from two, equipped with a chosen quadratic form (q:K^d\to K). A sphere-like quadric is

\[
\Sigma(c,r)=\{x\in K^d:q(x-c)=r^2\}.
\]

For an ordinary Euclidean sphere, (K=\mathbb R) and
(q(x)=x_1^2+\cdots+x_d^2). The equation alone does not determine a metric topology, an ordering, or a notion of orthogonal projection. Those are extra structures.

For two Euclidean spheres with center distance (d>0), their common section lies in the radical hyperplane. Its signed squared radius is

\[
\rho^2=r_1^2-
\left(\frac{r_1^2-r_2^2+d^2}{2d}\right)^2.
\]

The intersection is a real circle precisely when
\(|r_1-r_2|<d<r_1+r_2\). Tangency and disjointness are separate cases. In exact rational calculations, retain \(\rho^2\) rather than inventing a square root.

## 2. Number-system map

| Coefficients | What transfers | What must not be conflated |
|---|---|---|
| \(\mathbb N,\mathbb Z,\mathbb Q\) | Algebraic equations and exact rational coordinates (where defined) | They are not complete Euclidean spaces; \(\mathbb N\) is not a field |
| \(\mathbb R\) | Standard metric, order, angles, orthogonal projections | Baseline Euclidean model |
| \(\mathbb C\) | Complex quadrics and algebraic intersections | No compatible ordered-field Euclidean distance; \(\sum z_i^2\) is not a positive norm |
| \(\mathbb H\) | Quaternion multiplication, conjugation, norm, 3D rotations | Noncommutative; not a commutative field extension of \(\mathbb C\) |
| \({}^*\mathbb R\) | Transfer of first-order real algebra; infinitesimal displacements | Requires a specified nonstandard model; infinitesimal is not simply a very small real |
| \(\mathbf{No}\) | Ordered-field algebra and infinitesimal/infinite elements | Proper-class-sized; computation needs a set-sized subfield/representation |
| \(\mathbb Q_p\) | Exact field arithmetic and valuation geometry | Ultrametric balls replace Euclidean intuition; no compatible field ordering |

The inclusions \(\mathbb N\subset\mathbb Z\subset\mathbb Q\subset\mathbb R\subset\mathbb C\) are the familiar embeddings. The hyperreals extend \(\mathbb R\); the surreals contain a copy of \(\mathbb R\) as an ordered subfield. The p-adic fields are different completions of \(\mathbb Q\), not extensions inside the ordered-real chain.

## 3. Hyperreal and surreal parameters

A hyperreal radius may be \(r=R+\varepsilon\), where \(\varepsilon\ne0\) is infinitesimal. Then the exact sphere equation remains meaningful by transfer. One must distinguish:
- exact equality in \({}^*\mathbb R\);
- infinitesimal closeness;
- standard part, when the quantity is finite.

For surreals, the same polynomial equations can be interpreted in the real-closed ordered field \(\mathbf{No}\). However, \(\mathbf{No}\) is a proper class, so a software implementation must restrict to a specified set-sized subfield or finite symbolic fragment. No general surreal engine is claimed here.

## 4. p-adic geometry

For \(x\in\mathbb Q_p^\times\), write \(|x|_p=p^{-v_p(x)}\). The strong triangle inequality is

\[
|x+y|_p\le\max(|x|_p,|y|_p).
\]

Thus balls are ultrametric: two balls that intersect are nested. A p-adic sphere defined by a quadratic form
\(q(x-c)=r^2\) is an algebraic level set, but its non-emptiness and shape depend on the prime and on the quadratic form (including isotropy). There is no meaningful Cartesian sign-octant test over \(\mathbb Q_p\), and Euclidean orthogonal projection cannot be imported unchanged.

## 5. Hypercomplex layer

Quaternions use \(q\bar q=|q|^2\) and encode rotations by
\(x\mapsto uxu^{-1}\) for unit \(u\). Clifford algebras generalize geometric products and reflections. These are algebraic/operator layers over a coefficient system; they are not additional commutative number fields. For p-adic or surreal coefficients, each construction needs its own involution and quadratic-form conventions.

## 6. Proposed computational contract

Each backend must declare:
1. coefficient domain and exactness;
2. ordering (if any);
3. absolute value/valuation (if any);
4. quadratic form and its isotropy assumptions;
5. admissible rotations/projections;
6. equality versus approximate/infinitesimal equivalence.

The existing real-sphere octant condition is retained only for ordered real coordinates. For \({}^*\mathbb R\), signs are meaningful but infinitesimal boundary cases need exact predicates. For \(\mathbb Q_p\), replace octants with valuation strata and residue-class data. For \(\mathbf{No}\), use a declared set-sized coefficient domain.

## 7. Next exact experiments

1. Rational two-sphere intersection: compute the radical hyperplane and \(\rho^2\) exactly.
2. Hyperreal deformation: introduce a formal infinitesimal parameter and compare exact expressions before taking standard parts. This is a symbolic proxy, not a full construction of \({}^*\mathbb R\).
3. p-adic shell experiment: compare valuations and residue classes for rational sample points; do not call these Euclidean projections.
4. Surreal work remains a specification until a concrete representation/model is selected.

No universal claim that arbitrary number systems or arbitrary hypercomplex algebras are generated by changing sphere radii is made. The defensible claim is that a common polynomial family can be interpreted in several coefficient systems, with different geometric semantics.
