# Integer parametrization of all C7-equivariant factorizations

## Reduction to three independent cyclic problems

Fix one Fano flag orbit, indexed by a in {0,1,2}, and write s in {0,1,3}.
Let e_d,t_d,b_d be the three length-seven integer coefficient sequences in
the equatorial, north-spoke, and south-spoke rows. The equation B V = R_F
is equivalent, for every d modulo 7, to

    e_d + t_d + t_(d+1) = [d=s],
    e_d + b_d + b_(d+1) = [d=0].

Subtracting gives

    x_d + x_(d+1) = [d=s] - [d=0],   x_d := t_d-b_d.

Because the cycle length is odd, the operator x -> (x_d+x_(d+1)) is
invertible over Q. In these three cases its unique integral solutions are:

- s=0: x=(0,0,0,0,0,0,0);
- s=1: x=(-1,0,1,-1,1,-1,1);
- s=3: x=(-1,0,0,0,1,-1,1).

Consequently **every integer solution**, independently for each flag orbit,
is obtained by choosing an arbitrary b in Z^7 and setting

    t = b + x,
    e_d = [d=0] - b_d - b_(d+1).

Conversely, these formulas satisfy both incidence equations identically.
Thus the integer solution lattice is parametrized by 21 unrestricted
integers (seven entries of b for each of the three flag orbits).

## Support objective

The full 21-by-21 matrix is block-circulant. Each nonzero cyclic coefficient
contributes exactly seven nonzero matrix entries, so minimizing matrix
support is equivalent to minimizing

    sum_a ( ||e^(a)||_0 + ||t^(a)||_0 + ||b^(a)||_0 ).

The optimization separates into three independent seven-variable integer
problems, one for each s in {0,1,3}. The displayed solution in the previous
factorization note chooses b=0 in every orbit. It therefore has 13 nonzero
cyclic coefficients and 91 nonzero matrix entries.

This reduction is stronger than merely knowing the rational affine dimension:
it describes the entire integer lattice of equivariant factorizations without
denominators.

## Epistemic status

**PROVED:** the formulas above parametrize all integer C7-equivariant
solutions, and the support objective separates into three seven-variable
integer problems.

**OPEN:** the exact minimum of that objective, and the classification of all
minimizers. No claim that support 91 is minimal is made here.


## Exact global support minimum

For one orbit with shift s, put

    F_s(b) = ||b||_0 + ||b+x||_0 + ||e||_0,
    e_d = [d=0] - b_d - b_(d+1),

where b is any integer 7-vector and x is the unique vector listed above.

If x_d is nonzero, b_d and b_d+x_d cannot both vanish, so their two
coordinate contributions total at least one. If x_d=0, their contribution
is nonnegative. Hence

    ||b||_0 + ||b+x||_0 >= ||x||_0.

Also e cannot be the zero vector: if e_d=0 for every d, summing
b_d+b_(d+1)=[d=0] over d gives 2 sum_d b_d=1, impossible for integer b.
Thus ||e||_0 >= 1, and

    F_s(b) >= ||x||_0 + 1.

For s=0, x=0 and the sharper direct bound F_0(b)>=1 follows because
b=0 gives e_0=1, while any nonzero b contributes at least two to
||b||_0+||b+x||_0. For s=1 and s=3, ||x||_0 is respectively 6 and 4.
The choice b=0 attains all three bounds. Therefore the exact minima are

    min F_0 = 1,   min F_1 = 7,   min F_3 = 5.

The global minimum is 13 nonzero cyclic coefficient slots, hence exactly
91 nonzero entries in the 21-by-21 block-circulant matrix. This is a global
integer-lattice proof; no bounded search or coefficient-size assumption is
used.

### Exact description of every minimizer

Equality in the lower bound for s=1 or s=3 holds precisely when both
conditions below hold:

1. For every d with x_d=0, b_d=0; for every d with x_d nonzero,
   b_d belongs to {0,-x_d}.
2. The vector e has exactly one nonzero coordinate.

These conditions are necessary and sufficient, so they describe all
minimizers without restricting the integer lattice to a finite box. For
s=0 the unique minimizer is b=0. In particular b=0 is a minimizer for
all three shifts, but uniqueness for s=1 or s=3 is not asserted.

## Epistemic status (supersedes the previous OPEN statement)

**PROVED:** exact global minimum 13 cyclic coefficient slots / 91 matrix
entries; the orbitwise minima are 1, 7, and 5; the equality conditions above
give an exact characterization of all minimizers. The earlier statement
that the minimum remained OPEN is superseded by this proof.
