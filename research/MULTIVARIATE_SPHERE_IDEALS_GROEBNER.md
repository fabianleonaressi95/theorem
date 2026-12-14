# Multivariate sphere ideals over Q: exact Groebner backend

## Algebraic model
Work in Q[x,y,z] with sparse rational-coefficient polynomials and lexicographic monomial order. A sphere with rational center c and rational radius r is encoded by f=(x-c_x)^2+(y-c_y)^2+(z-c_z)^2-r^2. A plane is a linear polynomial.

## Two different intersections
For ideals I,J, the common algebraic locus obeys V(I) intersect V(J)=V(I+J). The method `intersection_variety_basis` computes a Groebner basis of I+J.

The ideal-theoretic intersection I intersect J is different. It is now computed by elimination: in Q[t,x_1,...,x_n], form K=tI+(1-t)J and use lex order t>x_1>...>x_n. The elimination ideal K intersect Q[x_1,...,x_n] equals I intersect J. The method `ideal_intersection` returns the exact elimination Groebner basis over Q.

## Exact checks
- Two unit spheres centered at (0,0,0) and (1,0,0) have common locus x=1/2, y^2+z^2=3/4.
- A radius-2 sphere cut by z=1 gives x^2+y^2=3, z=1.
- In Q[x,y], (x) intersect (y)=(xy).
- In Q[x,y,z], (x,y) intersect (x,z)=(x,yz).
These are rational exact-algebra computations, not floating-point approximations.

## Scope
Implemented: sparse multivariate polynomials over Q, lex leading terms, multivariate division, S-polynomials, Buchberger bases, ideal sums, ideal intersections by elimination, rational sphere and plane equations. Not implemented: multivariate real-root isolation/CAD, radical/primary decomposition, algebraic-number coefficient fields, or p-adic Groebner bases. This compact Buchberger implementation is not a full computer algebra system.

## Real geometry bridge
A Groebner basis describes an algebraic locus. Recovering real components requires a separate real-algebraic stage (real-root isolation/CAD). The four-open-octant requirement must be checked on selected real points/components; it cannot be inferred from a complex algebraic variety alone.
