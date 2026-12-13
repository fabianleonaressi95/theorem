# Multivariate sphere ideals over Q: exact Groebner backend

## Algebraic model
Work in Q[x,y,z] with sparse rational-coefficient polynomials and lexicographic monomial order. A sphere with rational center c and rational radius r is encoded by f=(x-c_x)^2+(y-c_y)^2+(z-c_z)^2-r^2. A plane is a linear polynomial.

## Ideal sum and geometric intersection
For finitely generated ideals I=(f_i) and J=(g_j), V(I) intersect V(J)=V(I+J). The implementation computes a Groebner basis of I+J using Buchberger's algorithm over Q. This certifies the generated ideal and its algebraic zero locus. It does NOT compute the ideal-theoretic intersection I intersect J, which is a different operation.

## Exact examples
Two unit spheres centered at (0,0,0) and (1,0,0) yield x=1/2 and y^2+z^2=3/4. A radius-2 sphere cut by z=1 yields x^2+y^2=3 and z=1. These are exact rational Groebner-basis outputs, not numerical intersections.

## Scope
Implemented: sparse multivariate polynomials over Q, lex leading terms, multivariate division, S-polynomials, Buchberger basis, ideal sums, rational sphere and plane equations. Not yet implemented: ideal intersection via elimination, multivariate real-root isolation, radical/primary decomposition, algebraic number coefficients, or p-adic Groebner bases.

## Real geometry bridge
A Groebner basis describes the algebraic common locus. Recovering real components requires a separate real-algebraic stage (real-root isolation/CAD). The four-open-octant requirement is checked only after selecting real points/components; it cannot be inferred from a complex algebraic variety alone.
