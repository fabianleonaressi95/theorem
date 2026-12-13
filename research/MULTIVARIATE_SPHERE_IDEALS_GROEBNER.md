# Multivariate sphere ideals over Q: exact Groebner backend

## Algebraic model
Work in Q[x,y,z] with sparse rational-coefficient polynomials and lexicographic monomial order. A sphere with rational center c and rational radius r is encoded by f_c,r = (x-c_x)^2+(y-c_y)^2+(z-c_z)^2-r^2. A plane is encoded by a linear polynomial.

## Ideal intersection
For finitely generated ideals I=(f_1,...,f_a) and J=(g_1,...,g_b), the common algebraic locus is V(I) intersect V(J)=V(I+J). The implementation computes a Groebner basis of I+J using Buchberger's algorithm over Q. This is a certificate for the generated ideal and its zero locus; it is not the ideal-theoretic intersection I intersect J (which is a different operation).

## Exact examples
Two unit spheres centered at (0,0,0) and (1,0,0) yield the exact common-locus equations x=1/2 and y^2+z^2=3/4. A radius-2 sphere cut by z=1 yields x^2+y^2=3 and z=1. These are exact rational Groebner-basis outputs, not numerical intersections.

## Scope and limitations
Implemented: sparse multivariate polynomials over Q, lex leading terms, multivariate division, S-polynomials, Buchberger basis, ideal sums, rational sphere and plane equations. Not yet implemented: ideal intersection via elimination, reduced-basis uniqueness guarantees beyond the present normalization pass, multivariate real-root isolation, radical/primary decomposition, algebraic number coefficient fields, or p-adic Groebner bases.

## Geometry interface
Use the Groebner basis to describe the algebraic common locus. To recover real geometric components, add a separate real-algebraic stage (real-root isolation/cylindrical algebraic decomposition). The four-open-octant requirement is checked only after selecting real points/components and must not be inferred from a complex algebraic variety alone.