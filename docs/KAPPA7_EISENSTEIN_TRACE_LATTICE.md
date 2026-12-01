# The trace lattice of K7 contains an exact Eisenstein C6 lattice

## Result

Let
[
K_7=mathbb Q(s,t),qquad s^2=3,qquad t^3+t^2-2t-1=0,
]
with integral basis
[
b=(1,t,t^2,s,st,st^2).
]
Let (sigma(s)=-s), (sigma(t)=t^2-2), and let (A) be its matrix in this basis. The trace pairing has Gram matrix (G), with (det G=4,148,928), and
[
A^6=I,qquad A^TGA=G.
]

The integral (Phi_6)-isotypic sublattice is the saturated rank-two kernel of
[
Phi_6(A)=A^2-A+I.
]
A basis is
[
e_1=s(-1+2t+t^2),qquad
e_2=s(-2-t+t^2).
]
In this basis the restricted trace metric and the induced Galois action are
[
G_E=42egin{pmatrix}2&-1\-1&2end{pmatrix},
qquad
R_E=egin{pmatrix}0&1\-1&1end{pmatrix}.
]
Thus
[
R_E^6=I,qquad R_E^TG_ER_E=G_E.
]
The matrix (egin{psmallmatrix}2&-1\-1&2end{psmallmatrix}) is the Gram matrix of the (A_2)/Eisenstein lattice. Equivalently, for (a,binmathbb Z),
[
|(a,b)|_{m Tr}^2=84(a^2-ab+b^2).
]
This is an exact integral Eisenstein lattice, with scale factor 84 relative to the standard norm (N(a+bomega)=a^2-ab+b^2).

## The integral gluing is nontrivial

The orthogonal complement is spanned by (1,t,t^2,s), and its trace Gram determinant is (7056). The rank-two Eisenstein sublattice is orthogonal to this rank-four sublattice, but their sum has index
[
[mathcal O_{K_7}:langle 1,t,t^2,s,e_1,e_2angle]=3.
]
Consequently,
[
operatorname{disc}(K_7)
=rac{7056cdot5292}{3^2}
=4,148,928.
]
So the full trace lattice is an index-three overlattice of the orthogonal sum. It is not an integral orthogonal direct sum. This 3-primary gluing is part of the arithmetic structure and must not be discarded.

## Geometric interpretation and limits

The Vesica chord has Eisenstein representation (1+2omega), with norm (3). The rank-two sublattice found here carries precisely the Eisenstein norm, multiplied by (84). This supplies an exact arithmetic metric for the Eisenstein (C_6) sector of (K_7), rather than merely a real similarity or a spectral resemblance.

What is proved is an integral embedding of the Eisenstein rank-two lattice into (mathcal O_{K_7}), invariant under the order-six Galois action, together with its exact metric and index-three gluing to the complement.

What is not proved is an integral isometry of the entire rank-six trace lattice with a previously proposed six-dimensional geometric/Vesica lattice, nor a physical interpretation of the scale factor. Those require an explicitly specified rank-six geometric Gram matrix and an integral intertwiner.

## Reproducibility

Run:
```bash
python audits/kappa7_eisenstein_trace_lattice.py
```
The audit uses exact SymPy integer/rational matrix arithmetic and asserts the action, metric, saturated kernel, Gram determinants, and index-three gluing. It contains no floating-point tests.


## Formal discriminant-form gluing (order three)

Write C = <1,t,t²,s> and E = <e₁,e₂>, so L₀ = C ⊥ E is the orthogonal direct sum inside O_K7. Let c₄=s denote the fourth basis vector of C. The missing integral generator is

    g = st.

The defining vectors satisfy the exact relation

    3g = e₁ − e₂ − c₄,

because e₁ − e₂ = s + 3st. Therefore

    O_K7 = L₀ + Z g,       [O_K7 : L₀] = 3.

In the rational coordinates of the orthogonal-sum basis (1,t,t²,s,e₁,e₂),

    g = (0, 0, 0, −1/3, 1/3, −1/3).

Thus g is not in L₀, while 3g is in L₀. Its class [g] in the discriminant group A(L₀)=L₀*/L₀ has exact order three.

The pairings with the orthogonal-sum basis are

    (g,1)=(g,t)=(g,t²)=0,
    (g,s)=−6,
    (g,e₁)=42,   (g,e₂)=−42,
    (g,g)=30.

These are all integral, so g belongs to L₀*. The earlier zero claimed for (g,s) is corrected: the trace Gram matrix gives (st,s)=−6. Since L₀ is even and (g,g)=30 is even, [g] is isotropic for the discriminant quadratic form q₀([x])=(x,x) mod 2Z.

More explicitly, under A(L₀)=A(C)⊕A(E), the glue class is

    h = ( [−s/3], [(e₁−e₂)/3] ).

Both components have order three. Their norms are respectively 2 and 28, so q₀(h)=2+28=30=0 mod 2Z. The overlattice is exactly the isotropic overlattice associated with H=<h>≅Z/3Z:

    O_K7 = { x in L₀* : [x] in H }.

Its discriminant is consequently

    disc(O_K7) = disc(L₀) / |H|²
               = (7056 · 5292) / 9
               = 4,148,928.

This is the full gluing datum, not merely an index calculation. It identifies the order-three subgroup of the discriminant form and its explicit generator. The gluing couples the rank-four complement and the Eisenstein plane; it is not a direct product decomposition of their discriminant groups.

The audit now checks the glue vector, its rational coordinates, exact order, dual-lattice pairings, evenness/isotropy, and discriminant formula using exact integer/rational arithmetic.


## Vesica chord and the glue subgroup: exact C6-module theorem

Let \(\omega^2+\omega+1=0\), \(\mathcal E=\mathbb Z[\omega]\), and let
\[
\pi=1+2\omega=\omega(1-\omega).
\]
Its Eisenstein norm is \(N(\pi)=3\). Since \(\omega\) is a unit,
\((\pi)=(1-\omega)\), and
\[
\mathcal E/(\pi)\simeq\mathbb Z/3\mathbb Z=\mathbb F_3,
\]
via \(a+b\omega\mapsto a+b\pmod3\). The sixth root of unity
\(\zeta_6=1+\omega\) maps to \(2=-1\) in this quotient. Thus the
natural \(C_6\)-action on \(\mathcal E/(\pi)\) is inversion.

On the trace-lattice side, put \(g=st\) and \(h=[g]\in A(L_0)\).
For the Galois generator \(\sigma(s)=-s,\ \sigma(t)=t^2-2\),
\[
\sigma(g)=-st^2+2s,
\qquad
\sigma(g)-2g=s-e_1\in L_0.
\]
Consequently \(\sigma(h)=2h=-h\). Since \(h\) has exact order three,
the map
\[
\boxed{\quad
\mathbb Z[\omega]/(1+2\omega)\longrightarrow\langle h\rangle,
\qquad [1]\longmapsto h=[st],
\quad}
\]
is a well-defined isomorphism of cyclic groups and is \(C_6\)-equivariant,
where multiplication by \(\zeta_6\) on the left corresponds to \(\sigma\)
on the right. This proves an exact arithmetic/representation-theoretic
identification between the Vesica chord quotient and the order-three
discriminant glue subgroup.

**Metric limitation.** This is an isomorphism of finite \(C_6\)-modules,
not an isometry sending the chord vector to \(g\). Their lattice norms are
\(N(\pi)=3\) and \((g,g)=30\), respectively; no norm-preserving
identification of those vectors is asserted. The theorem identifies the
order-three quotient and its rotational/Galois action, not the full
rank-six Vesica lattice with the trace lattice.


## Geometric map: Vesica chord boundary to the glue class

A standalone diagram and full derivation are provided in
[`docs/VESICA_CHORD_BOUNDARY_GLUE_MAP.md`](VESICA_CHORD_BOUNDARY_GLUE_MAP.md).
It distinguishes the oriented simplicial boundary `[Q]-[P]`, its affine
displacement `Q-P=1+2ω`, the ideal generated by that displacement, and
the resulting order-three quotient. The final arrow is the proved
\(C_6\)-equivariant isomorphism to \(\langle[st]\rangle\), not an
assertion that the chord vector and glue vector are metrically identical.


## Natural boundary-to-glue map (stronger construction)

The earlier cyclic-module identification is now realized through the
integral Eisenstein plane \(E=\langle e_1,e_2\rangle\), not by an arbitrary
assignment of generators. The full construction, including its marked
frame, is documented in
[VESICA_BOUNDARY_TO_K7_GLUE_NATURAL_MAP.md](VESICA_BOUNDARY_TO_K7_GLUE_NATURAL_MAP.md).

In the ordered frame \(\rho(1)=e_1,\ \rho(\omega)=-e_1-e_2\), multiplication
by the Vesica chord \(\pi=1+2\omega\) is represented by
\[
P_\pi=2R_E-I=
\begin{pmatrix}-1&2\\-2&1\end{pmatrix},
\qquad \det P_\pi=3,\quad P_\pi^2=-3I.
\]
The exact dual-lattice map
\[
E/P_\pi E\longrightarrow A(E),\qquad
[x]\longmapsto[P_\pi^{-1}x]
\]
sends the residue of \(1\) to
\[
h_E=[(e_1-e_2)/3].
\]
The actual overlattice glue subgroup is the graph generated by
\[
h=[st]=[-s/3]+h_E.
\]
Projection of that graph to \(\langle h_E\rangle\) is an isomorphism,
so it has a unique lift. This constructs the map from the chord quotient
to the specified glue class using the Eisenstein-plane operator and the
actual integral overlattice.

The construction is canonical relative to the displayed oriented
\(C_6\)-frame. It is not a norm-preserving map from the chord vector to
\(st\), and it does not prove a full rank-six lattice isometry.
Exact assertions are in
[audits/vesica_boundary_to_kappa7_glue.py](../audits/vesica_boundary_to_kappa7_glue.py).
