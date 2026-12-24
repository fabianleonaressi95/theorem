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
