# T213 — Does the throat class alpha_W survive T^6?

Answer: YES, via orbit symmetrization -- and it lands on a
NONDEGENERATE SYMPLECTIC FORM that itself satisfies hard
Lefschetz.

## Computation

alpha_W = indicator of the 90 wall (cross) faces in
H^2(K, K_- u K_0).  Under the T^6 quotient the wall cochain
is NOT orbit-constant (all 15 orbits are mixed) -- alpha_W
does not descend literally.  Its orbit SUM does:

```
wT[S] = sum over ambient faces in orbit S of alpha_W
      = 6   for EVERY 2-subset S of {0..5}
=>  [wT] = 6 * sum_{i<j} a_i ^ a_j   in  H^2(T^6)=Lambda^2 R^6
```

All 15 coefficients equal 6 -- the "complete" alternating
form omega_all, not the block-pairing Kähler form of T212.

## omega_all is symplectic and Lefschetz

The 6x6 alternating matrix of omega_all has rank 6
(eigenvalues pure imaginary, nonzero) -> NONDEGENERATE
symplectic form on R^6, i.e. a second Kähler structure on
T^6 = (S^1)^6.

Hard Lefschetz verified numerically for L = cup omega_all:

```
L^3: H^0 -> H^6   iso (1->1)
L^2: H^1 -> H^5   iso (6->6)
L^1: H^2 -> H^4   iso (15->15)
```

(same ranks as the T212 pairing form; the middle H^3->H^3
map is the identity at L^0.)

## Meaning

The throat class and the Lefschetz class are THE SAME
OBJECT on T^6: [alpha_W] descends (after the canonical
orbit average, which is the only G0-invariant lift) to a
nonzero multiple of a symplectic form omega_all whose cup
powers generate the hard Lefschetz isomorphisms.

First co-existence in the program of:
  - a nontrivial relative throat class (exact over Q, T210)
  - a verified hard Lefschetz operator (T212)
  - the geometric throat S^2 (T209)

Caveats: the descent used orbit SUM (averaging), not a
literal invariant cochain; the normalization 6=|orbit| is
combinatorial, not the geometric 4 pi r0^2 period; and the
ball-side relative class vs the torus absolute class live
in different groups -- the identification is via the
quotient map, whose effect on the period is not yet
computed.
