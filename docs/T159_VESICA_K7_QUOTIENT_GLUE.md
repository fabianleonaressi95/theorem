# T159 — Vesica Piscis quotient and the order-three K7 glue subgroup

**Status:** exact quotient-to-glue module isomorphism proved and encoded in an exact audit. The integral lift of the classical chord to the K7 glue relation is also certified.

## 1. Classical Vesica and the Eisenstein relation

Take two unit circles with centres $A=0$, $B=1$, and intersections
\[
P=1+\omega,\qquad Q=1+\omega^2,\qquad
\omega^2+\omega+1=0.
\]
Then the common chord, oriented from $Q$ to $P$, is
\[
P-Q=\omega-\omega^2=1+2\omega=:\pi,
\qquad N(\pi)=3.
\]
The oriented centre segment $AB$, normalized to length one, is the Eisenstein element $1$.

The chord generates the ideal $(\pi)$, and
\[
\mathcal E/(\pi)\cong\mathbb F_3,\qquad
a+b\omega\longmapsto a+b\pmod3.
\]
In this quotient $\omega=1$, so the residue class of the normalized centre segment $1$ is a generator.

## 2. K7 glue subgroup

Use the integral power basis
\[
(1,t,t^2,s,st,st^2),\quad
s^2=3,\quad t^3+t^2-2t-1=0,
\]
with trace Gram matrix $G$ and Galois generator
\[
\sigma(s)=-s,\qquad \sigma(t)=t^2-2.
\]
Let
\[
e_1=s(-1+2t+t^2),\qquad
e_2=s(-2-t+t^2),\qquad
g=st,
\]
and
\[
L_0=\langle 1,t,t^2,s,e_1,e_2\rangle_{\mathbb Z}.
\]
The exact identities are
\[
3g=e_1-e_2-s,\qquad
(g,L_0)\subseteq\mathbb Z,\qquad
(g,g)=30.
\]
Moreover $g\notin L_0$, while $3g\in L_0$. Thus
\[
h=[g]\in A(L_0)=L_0^*/L_0
\]
has exact order 3. Since $L_0$ is even and $(g,g)=30\in2\mathbb Z$, $h$ is isotropic for the discriminant quadratic form. The exact basis replacement $(1,t,t^2,g,e_1,e_2)$ has determinant $-1$ in the power basis, so adjoining $g$ recovers the full integral lattice.

The Galois action satisfies
\[
\sigma(g)+g=-e_2\in L_0,
\]
hence
\[
\sigma(h)=-h.
\]

## 3. Integral lift and quotient map

First define a $\mathbb Z$-linear lift into the K7 overlattice:
\[
F:\mathcal E\longrightarrow\mathcal O_{K_7},\qquad
F(a+b\omega)=(a+b)g,\quad g=st.
\]
This is an additive lattice map, **not** a ring homomorphism or an isometry. It is fixed after choosing the oriented centre segment as $1$ and the distinguished glue representative $g=st$. Its key values are
\[
F(1)=g,\qquad F(\omega)=g,\qquad
\boxed{F(\pi)=3g=e_1-e_2-s.}
\]
Thus the Vesica common chord is sent to the actual integral gluing vector $3g\in L_0$, not to the nonzero discriminant class $[g]$.

Projecting modulo $L_0$ gives
\[
\Psi:\mathcal E\longrightarrow A(L_0),\qquad
\Psi(a+b\omega)=(a+b)[g].
\]
Because $[g]$ has order 3,
\[
\ker\Psi=\{a+b\omega:a+b\equiv0\pmod3\}=(\pi).
\]
Therefore
\[
\boxed{\mathbb Z[\omega]/(\pi)\cong\langle[g]\rangle
\subset A(L_0).}
\]

This is an exact $C_6$-equivariant isomorphism: the Eisenstein generator $\zeta_6=1+\omega$ acts on the quotient as $-1$, and $\sigma$ acts on $[g]$ as $-1$. The lift $F$ itself is equivariant modulo $L_0$; the audit checks this on the integral generators $1,\omega$.

The geometrically important values are
\[
\Psi(1)=[g],\qquad \Psi(\omega)=[g],\qquad \Psi(\pi)=0.
\]
Thus the normalized centre segment represents the generator of the quotient, while the common chord is the relation killed by the discriminant projection.

## 4. The necessary correction

A map that factors through $\mathcal E/(\pi)$ cannot send the Vesica chord $\pi$ to the nonzero discriminant class $[g]$, because $[\pi]=0$ in that quotient. The lift $F$ resolves this precisely: it sends $\pi$ to the integral vector $3g\in L_0$, whose discriminant class is zero.

Consequently the expression
\[
\Psi([Q]-[P])=[st]
\]
is incompatible with the quotient construction when $[Q]-[P]$ is identified with the chord vector $\pi$. It would require a separately defined chain map that does **not** factor through the quotient by that chord.

The isomorphism is canonical after fixing the oriented centre segment $AB$, the chosen Galois generator $\sigma$, and the distinguished glue generator $h=[st]$. Reversing the sign convention for $s$ or for the oriented generator changes $h$ to $-h$; the subgroup $\langle h\rangle$ and the quotient isomorphism up to sign remain unchanged.

## 5. What this does and does not prove

**PROVED / EXACT_CERTIFICATE**
- The classical Vesica chord is $\pi=1+2\omega$, with norm 3.
- $\mathcal E/(\pi)\cong\mathbb F_3$.
- The K7 glue class $h=[st]$ is an isotropic element of exact order 3 in $A(L_0)$.
- The lift sends the Vesica chord to the integral glue relation $3st=e_1-e_2-s$.
- The induced map $\mathcal E/(\pi)\to\langle h\rangle$ is a $C_6$-equivariant isomorphism.
- The chord is the kernel relation; the normalized centre segment gives the quotient generator.

**NOT CLAIMED**
- An integral isometry between the full Eisenstein lattice and the full K7 lattice.
- A map sending the chord itself to $h$ while simultaneously factoring through $\mathcal E/(\pi)$.
- A physical or dynamical interpretation of this finite quotient identification.

## 6. Reproduction

Run:
\`\`\`bash
python audits/vesica_k7_quotient_glue_map.py
python -m pytest -q tests/test_vesica_k7_quotient_glue_map.py
\`\`\`
