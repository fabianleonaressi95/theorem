# T232 — Divisibility of the Q6 orientation-cover class

**Status:** EXACT CERTIFICATE — divisibility in the integral relative homology lattice.  
**Depends on:** T224 subdivision equivalence, T225 integral relative homology, T230 orientation-cover chain map, T231 integral coordinates.  
**Audit:** `audits/q6_t232_orientation_class_divisibility.py`.  
**Tests:** `tests/test_q6_t232_orientation_class_divisibility.py`.

## Theorem

Let (x\in H_2(K,A;\mathbb Z)\) be the class represented by the T230 orientation-cover cycle, pulled back to the original Q6 relative cubical complex by the T224 subdivision equivalence. In the T225 pivot-normalized integral basis of
[
H_2(K,A;\mathbb Z)=\ker\partial_2\cong\mathbb Z^{91},
]
its T231 coordinate vector (x_F\) has greatest common divisor exactly (2). Hence
[
\boxed{\operatorname{div}(x)=2.}
]
There is a unique primitive class (y=x/2\) on this rational ray, and
[
\boxed{x=2y,\qquad \operatorname{div}(y)=1.}
]

## Proof

T225 supplies a determinant-one pivot minor for the relative boundary map. Therefore the 91 free coordinates identify the integral kernel with (\mathbb Z^{91}), not merely with a rational vector space. T231 records all 91 coordinates of (x). Every coordinate is even, and at least one has absolute value (2). Their gcd is therefore exactly (2). Dividing the coordinate vector by (2) gives an integral vector whose coordinates have gcd (1), which is precisely primitivity in a free integral lattice. The audit imports the T231 exact chain computation and checks these gcd statements with integer arithmetic only.

## Wall pairing

T231 proves
[
\langle[\alpha_W],x\rangle=-60.
]
By bilinearity and (x=2y),
[
\boxed{\langle[\alpha_W],y\rangle=-30.}
]
This is the period on the primitive homology class. It does not imply that the cohomology class ( [\alpha_W]\) is primitive: a single nonzero pairing, even on a primitive homology vector, does not determine the gcd of all its evaluations on an integral homology basis.

## Exact scope and open questions

- **PROVED:** (H_2(K,A;\mathbb Z)\) is free of rank 91 (T225).
- **PROVED:** the T230 orientation class has divisibility exactly 2; its primitive part has period (-30) against the T206-W cocycle.
- **OPEN:** divisibility of ( [\alpha_W]\in H^2(K,A;\mathbb Z)\). This requires its full coordinate vector in the dual integral lattice, equivalently its evaluations on all 91 primitive basis cycles.
- **OPEN:** identification of (y) or ( [\alpha_W]\) with a separately defined PSU throat generator, and the complete PSU–Anti-Twin lattice pairing.

Thus the factor (2) is an exact property of the finite Q6 relative homology class. It is not, by itself, a proof of a physical double-cover multiplicity or a continuum throat identification.
