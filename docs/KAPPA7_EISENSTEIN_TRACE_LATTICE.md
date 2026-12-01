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
