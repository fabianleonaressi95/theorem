# T159 — Vesica Piscis quotient and the order-three K7 glue subgroup

**Status:** exact quotient-to-glue module isomorphism proved and encoded in an exact audit. A direct geometric map sending the chord itself to the glue generator is ruled out if the map factors through the chord quotient.

## 1. Classical Vesica and the Eisenstein relation

Take two unit circles with centres (A=0), (B=1), and intersections
[
P=1+omega,qquad Q=1+omega^2,qquad
omega^2+omega+1=0.
]
Then the common chord, oriented from (Q) to (P), is
[
P-Q=omega-omega^2=1+2omega=:pi,
qquad N(pi)=3.
]
The oriented centre segment (AB), normalized to length one, is the Eisenstein element (1).

The chord generates the ideal ((pi)), and
[
mathcal E/(pi)congmathbb F_3,qquad
a+bomegalongmapsto a+bpmod3.
]
In this quotient (omega=1), so the residue class of the normalized centre segment (1) is a generator.

## 2. K7 glue subgroup

Use the integral power basis
[
(1,t,t^2,s,st,st^2),quad
s^2=3,quad t^3+t^2-2t-1=0,
]
with trace Gram matrix (G) and Galois generator
[
sigma(s)=-s,qquad sigma(t)=t^2-2.
]
Let
[
e_1=s(-1+2t+t^2),qquad
e_2=s(-2-t+t^2),qquad
g=st,
]
and
[
L_0=langle 1,t,t^2,s,e_1,e_2angle_{mathbb Z}.
]
The exact identities are
[
3g=e_1-e_2-s,qquad
(g,L_0)subseteqmathbb Z,qquad
(g,g)=30.
]
Moreover (g
otin L_0), while (3gin L_0). Thus
[
h=[g]in A(L_0)=L_0^*/L_0
]
has exact order 3. Since (L_0) is even and ((g,g)=30in2mathbb Z), (h) is isotropic for the discriminant quadratic form. The exact basis replacement ((1,t,t^2,g,e_1,e_2)) has determinant (-1) in the power basis, so adjoining (g) recovers the full integral lattice.

The Galois action satisfies
[
sigma(g)+g=-e_2in L_0,
]
hence
[
sigma(h)=-h.
]

## 3. The actual map

Define the additive map
[
Psi:mathcal Elongrightarrowlangle hangle,qquad
Psi(a+bomega)=(a+b)h.
]
It is well-defined and surjective because (h) has order 3. Its kernel is
[
kerPsi={a+bomega:a+bequiv0pmod3}=(pi).
]
Therefore the first isomorphism theorem gives
[
oxed{mathbb Z[omega]/(pi) cong langle[st]angle
subset A(L_0).}
]

This is an exact (C_6)-equivariant isomorphism: the Eisenstein generator
(zeta_6=1+omega) acts on the quotient as (-1), and (sigma) acts on
(h) as (-1).

The map has the geometrically important values
[
Psi(1)=h,qquad Psi(omega)=h,qquad Psi(pi)=0.
]
Thus the normalized centre segment represents the generator of the quotient,
while the common chord is the relation killed by the quotient.

## 4. The necessary correction

A map that factors through (mathcal E/(pi)) cannot send the Vesica chord
(pi) to the nonzero class (h), because ([pi]=0) in that quotient.
Consequently the expression
[
Psi([Q]-[P])=[st]
]
is incompatible with the quotient construction when ([Q]-[P]) is identified
with the chord vector (pi). It would require a separately defined chain map
that does **not** factor through the quotient by that chord.

The isomorphism above is canonical after fixing the oriented centre segment
(AB), the chosen Galois generator (sigma), and the distinguished glue
generator (h=[st]). Reversing the sign convention for (s) or for the
oriented generator changes (h) to (-h); the subgroup (langle hangle)
and the quotient isomorphism up to sign remain unchanged.

## 5. What this does and does not prove

**PROVED / EXACT_CERTIFICATE**
- The classical Vesica chord is (pi=1+2omega), with norm 3.
- (mathcal E/(pi)congmathbb F_3).
- The K7 glue class (h=[st]) is an isotropic element of exact order 3 in (A(L_0)).
- The map (Psi) induces a (C_6)-equivariant isomorphism from the Vesica quotient to (langle hangle).
- The chord is the kernel relation; the normalized centre segment gives the quotient generator.

**NOT CLAIMED**
- An integral isometry between the full Eisenstein lattice and the full K7 lattice.
- A map sending the chord itself to (h) while simultaneously factoring through (mathcal E/(pi)).
- A physical or dynamical interpretation of this finite quotient identification.

## 6. Reproduction

Run:
```bash
python audits/vesica_k7_quotient_glue_map.py
python -m pytest -q tests/test_vesica_k7_quotient_glue_map.py
```
