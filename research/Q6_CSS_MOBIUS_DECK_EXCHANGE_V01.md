# Q6/CSS Mobius deck-exchange compatibility (v0.1)

Follow-up to #1522/#1591. Uses an explicit 12-cycle in the 6-cube plus its
antipodal complement translate, giving 24 Q6 vertices.

## Certified

- The 12-cycle and its complement translate are disjoint; together they form
  a 24-vertex subset of Q6.
- Labeling positions `0..11` as the base cycle and `12..23` as the complement
  translate makes the Q6 complement act as `j -> j+12 mod 24`, exactly the
  T254 deck exchange `tau(j)=j+12` on `Z24 -> Z12`.
- The deck exchange is a fixed-point-free involution with 12 transpositions
  and eigenvalue multiplicities `+1:12`, `-1:12` on the 24-set; the quotient
  by deck orbits is `C12`.
- Under the #1522 isometry, the restricted `R = E_{(1,...,1)} X_L` acts as the
  same deck exchange on these 24 basis states.

## Still open

- Mobius holonomy `-1`: every coordinate is flipped an even number of times
  around the base 12-cycle, so any sign system depending only on the flipped
  coordinate has trivial holonomy `+1`. Realizing `Hol=-1` needs a
  non-coordinate `Z2` local system (one negative edge, as in T255) whose
  lift is an abstract connected 24-cycle, not a subgraph of the 6-cube.
  Transporting that sign onto the Q6/CSS complex requires the #1552 chain
  map or an explicit signed-edge assignment.
- Kerr/Anti-Twin physical origin and 600-cell equivariance remain open
  pending #1552.
