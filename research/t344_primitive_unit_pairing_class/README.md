# T344 — Primitive degree-one class with an integral unit partner

## Result

T343 showed that the original fixed marked class (u_0=e_1) has
pairing-row divisor 1800, so no integral degree-two class pairs to one
with (u_0). T344 asks whether this is an obstruction for every
primitive degree-one class.

It is not. T344 constructs a different primitive class (u) and an
integral class (eta_\ast) with
[
\langle u,\beta_\ast\rangle=1.
]
The construction is exact and uses the Smith/Hermite data of the
same integral pairing matrix (P:\mathbb Z^{15}\to\mathbb Z^9).

## Why the construction exists

Let (N=|\operatorname{coker}P|). If a prime (p\nmid N), then
(P\bmod p) has full row rank, so no nonzero vector (u\bmod p)
lies in its left kernel.

For each prime (p\mid N), the first Smith invariant is 1, so
(P\bmod p) is not the zero matrix. Its left kernel is therefore a
proper subspace. We choose a residue vector with first coordinate 1
outside that kernel: use (e_1) if the first row is nonzero modulo
(p), otherwise use (e_1+e_i) for any nonzero row (i). The latter
works because (e_1) is in the left kernel while (e_i) is not.

The Chinese remainder theorem combines these finitely many local
choices while keeping the first coordinate of the integral vector
exactly 1. Thus (u) is primitive and (u^TP) is not divisible
coordinatewise by any prime. Its coordinate gcd is 1. Bézout then
produces an integral (eta_\ast) with (u^TP\beta_\ast=1).

## Interpretation and boundary

- **EXACT_CERTIFICATE:** explicit primitive (u), explicit primitive
  (eta_\ast), and exact pairing 1.
- The T343 obstruction is specific to its original marked class
  (u_0); it is not universal over all primitive classes.
- The global map (B_2\to B_1^\ast) still has the nontrivial T342
  finite cokernel. A unit pair in one rank-two plane does not make
  that map surjective and does not establish a full integral
  symplectic splitting.
- No rescaling or change of the underlying integral lattices is used.
