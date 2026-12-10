# Q6 ambient S6: exact l.s.o.p. and Artinian Gorenstein structure

**Status:** EXACT_CERTIFICATE — the ambient combinatorial S6, its f/h-vector, and a rational l.s.o.p. are reconstructed and verified exactly; the Gorenstein conclusion follows from Novik–Swartz.

**Date:** 2026-12-10

**Scope:** this theorem identifies the Artinian face-ring structure for the explicit ambient S6. It does not prove any Adiprasito Lefschetz map, biased Poincaré pairing, or métro condition.

## 1. The ambient combinatorial sphere

Let (C=[0,1]^6). Triangulate each square face by coning its boundary 4-cycle to a new square-centre. For every 3-, 4-, and 5-dimensional face, cone its already triangulated boundary to a new face-centre. These compatible face triangulations give a combinatorial triangulation of (partial Ccong S^5). Suspend this triangulation by two distinct vertices. The resulting complex (Delta_6) is a combinatorial (S^6).

The exact reconstruction gives 538 vertices and 46,080 six-simplices. Its f-vector is
[
(f_0,ldots,f_6)=(538,9288,54832,153600,222720,161280,46080),
]
and its h-vector is
[
h(Delta_6)=(1,531,6081,16427,16427,6081,531,1).
]
The audit also checks that all 161,280 codimension-one faces occur in exactly two six-simplices and verifies Euler characteristic (2) and Dehn–Sommerville symmetry.

The 304-vertex face-centre republic (Gamma), with (f(Gamma)=(304,1152,960)), is a two-dimensional subcomplex/tabula. It is not the ambient S6 face ring.

## 2. Explicit rational l.s.o.p.

Let
[
S=mathbb Q[x_v:v=0,ldots,537]/I_{Delta_6}
]
be the Stanley–Reisner ring. Define seven linear forms
[
	heta_j=sum_{v=0}^{537}(v+1)^j x_v,qquad j=0,ldots,6,
]
and let (Theta=(	heta_0,ldots,	heta_6)).

The coefficient matrix is the committed (7	imes538) rational matrix in `data/q6_s6_lsop_vandermonde_7x538.csv). For any six-simplex (F={v_0,ldots,v_6}), its restriction is a Vandermonde matrix on the seven distinct integers (t_i=v_i+1), hence
[
det(Theta|_F)=prod_{0le i<jle6}(t_j-t_i)
e0
]
after ordering the facet vertices increasingly. The exact audit checks all 46,080 facets. Therefore every facet restriction is nonsingular, and the facet criterion for a pure six-dimensional simplicial complex proves that (Theta) is an l.s.o.p.

The exact audit reports minimum and maximum absolute facet determinants
[
9,218,320,463,786,786,381,718,198,753,574,256,640,000,000
]
and
[
1,608,519,816,715,911,905,470,864,316,921,286,086,570,803,200,000,
]
respectively.

## 3. Hilbert vector of the Artinian reduction

Set
[
A(Delta_6,Theta)=S/(	heta_0,ldots,	heta_6).
]
A combinatorial sphere is Cohen–Macaulay over (mathbb Q). Since (Theta) is an l.s.o.p., the Hilbert function of this Artinian reduction is the h-vector:
[
igl(dim_{mathbb Q}A_0,ldots,dim_{mathbb Q}A_7igr)
=(1,531,6081,16427,16427,6081,531,1),
]
and (A_j=0) for (j>7).

This is a theorem-level dimension statement; the explicit quotient bases and multiplication tables have not yet been materialized.

## 4. Gorenstein consequence from Novik–Swartz

The complex (Delta_6) is a rational homology 6-sphere. For a connected orientable homology manifold without boundary, Novik–Swartz Theorem 1.3 gives
[
dim_{mathbb Q}operatorname{Soc}(A)_j
=inom{7}{j}widetildeeta_{j-1}(Delta_6).
]
For (S^6), all reduced Betti numbers below degree six vanish and (widetildeeta_6=1). Hence
[
operatorname{Soc}(A)_j=0quad(0le j<7),qquad
dim_{mathbb Q}operatorname{Soc}(A)_7=1.
]
The lower-socle ideal (I_{mathrm{NS}}=igoplus_{j<7}operatorname{Soc}(A)_j) is therefore zero. Novik–Swartz Theorem 1.4 says that quotienting by this ideal gives a Gorenstein algebra; because the ideal is zero, (A) itself is Artinian Gorenstein with one-dimensional socle in degree seven.

Thus the standard Artinian face-ring reduction for this explicit S6 has a proved Gorenstein structure. This does not identify it with the AHK Chow ring or a Giesler interior Jacobian module.

## 5. Reproducibility

- Ambient f/h-vector and codimension-one incidence: `scripts/audits/q6_ambient_s6_f_vector.py`.
- Rational l.s.o.p. and all facet determinants: `scripts/audits/q6_ambient_s6_lsop.py`.
- Matrix: `data/q6_s6_lsop_vandermonde_7x538.csv`.
- Regression tests: `tests/test_q6_ambient_s6_f_vector.py`, `tests/test_q6_ambient_s6_lsop.py`.
- GitHub Actions run [48539895976](https://github.com/fabianleonaressi95/theorem/actions/runs/48539895976): both exact audits passed; 5 regression tests passed.

## 6. Logical boundary: what remains OPEN

This theorem does **not** certify:
1. explicit quotient bases, multiplication matrices, a concrete socle generator, or the degree functional;
2. the four generic Lefschetz maps
   [
   ell^7:A^0	o A^7,quad
   ell^5:A^1	o A^6,quad
   ell^3:A^2	o A^5,quad
   ell:A^3	o A^4;
   ]
3. Adiprasito's biased Poincaré nondegeneracy on every squarefree monomial ideal;
4. the codimension-zero métro, Conditions (1)–(3), or the actual H0/H1 injections (5′)–(6′);
5. any product-compatible comparison with the AHK Chow ring or Giesler's interior Jacobian modules.

A Gorenstein Artinian algebra has a perfect top-degree pairing, but that fact alone does not imply the required Hard Lefschetz maps. Those remain separate exact computations.
