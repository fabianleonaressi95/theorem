# Heptagonal vesica bipyramid: weighted chain complex, Hodge operators, and Singer transport

**Status:** exact constructions and algebraic derivations; no Lean compilation, independent numerical matrix run, or CI certification is claimed by this note.

## 1. Geometric realization

Fix a scale (a>0), put (h=\sqrt{3}a/2), and set
[
N=(0,0,h),\qquad S=(0,0,-h),
]
[
V_k=(a\cos(2\pi k/7),a\sin(2\pi k/7),0),\qquad k\in\mathbb Z/7.
]
The two apices (N,S) are the intersections of two radius-(a) circles whose centers are distance (a) apart, in a plane perpendicular to the equatorial plane. Hence
[
NS=2h=\sqrt3a.
]
This equals the common-chord length of the generating vesica and the circumradius of a cube of side (2a). It is not the full space diagonal of that cube, which is (2\sqrt3a).

The regular heptagonal bipyramid has 9 vertices, 21 edges, and 14 triangular faces. Its Euler characteristic is (9-21+14=2).

The three edge lengths are
[
\ell_E=|V_kV_{k+1}|=2a\sin(\pi/7),
]
[
\ell_N=|NV_k|=|SV_k|=\sqrt{a^2+h^2}=\frac{\sqrt7}{2}a.
]
Thus the squared edge metric, in the order (equatorial, north, south), is
[
G_1=\operatorname{diag}\left(
4a^2\sin^2(\pi/7)I_7,\frac{7a^2}{4}I_7,\frac{7a^2}{4}I_7
\right).
]

## 2. Oriented simplicial chain complex

Use oriented edges
[
e_k=[V_k,V_{k+1}],\quad n_k=[N,V_k],\quad s_k=[S,V_k].
]
Orient the upper faces by (U_k=[N,V_k,V_{k+1}]) and the lower faces by (D_k=[S,V_{k+1},V_k]). The boundary formulas are
[
\partial_2U_k=e_k-n_{k+1}+n_k,
]
[
\partial_2D_k=-e_k-s_k+s_{k+1}.
]
The signs of all three terms are fixed by the declared orientation: since $\partial[S,V]=[V]-[S]$, the boundary is $[V_{k+1},V_k]-[S,V_k]+[S,V_{k+1}]$ after expanding the oriented simplex boundary, i.e. $-e_k-s_k+s_{k+1}$ in the declared edge basis. Thus each face separately has zero boundary-of-boundary. Moreover, summing over all seven upper and seven lower faces gives $\sum_k(\partial_2U_k+\partial_2D_k)=0$: the equatorial terms cancel, and the north and south spoke terms telescope. The two hemispheres therefore induce opposite orientations on their common equator.

Let (\partial_1:C_1\to C_0) be the oriented vertex-edge incidence matrix (size (9\times21)) and (\partial_2:C_2\to C_1) the face-boundary matrix (size (21\times14)). By construction,
[
\partial_1\partial_2=0.
]
The triangulated surface is a 2-sphere, so
[
\operatorname{rank}\partial_1=8,\qquad
\operatorname{rank}\partial_2=13,
]
and
[
(b_0,b_1,b_2)=(1,0,1).
]
In particular, (\dim\ker\partial_1=13=\operatorname{im}\partial_2), so every 1-cycle is a face boundary.

## 3. Weighted graph Laplacian on vertices

Define edge conductances (c_e=\ell_e^{-2}), equivalently (G_1^{-1}). The weighted vertex Laplacian is
[
L_0=\partial_1G_1^{-1}\partial_1^{\mathsf T}.
]
For a vertex function (x\in\mathbb R^9),
[
x^{\mathsf T}L_0x
=\sum_{e=[u,v]}\frac{(x_v-x_u)^2}{\ell_e^2}.
]
This is a weighted graph Laplacian determined by the chosen edge-length conductances. It is not, without further dual-cell or cotangent data, asserted to be the intrinsic finite-element Laplace--Beltrami operator of the polyhedral surface.

Put
[
c_E=\frac{1}{4a^2\sin^2(\pi/7)},\qquad
c_N=\frac{4}{7a^2}.
]
The (C_7)-Fourier modes on the equator give, for (m=1,2,3), eigenvalues
[
\lambda_m=2c_E(1-\cos(2\pi m/7))+2c_N
=\frac1{a^2}\left[
\frac{\sin^2(m\pi/7)}{\sin^2(\pi/7)}+\frac87
\right],
]
each with real multiplicity 2.

The remaining three modes are: the constant mode with eigenvalue 0; the north-minus-south apex mode with eigenvalue (7c_N=4/a^2); and the coupled equatorial-constant/apex-symmetric mode with eigenvalue (9c_N=36/(7a^2)). Therefore
[
\operatorname{Spec}(L_0)=
\left\{0^{(1)},(4/a^2)^{(1)},(36/(7a^2))^{(1)},
\lambda_1^{(2)},\lambda_2^{(2)},\lambda_3^{(2)}\right\}.
]
The multiplicities sum to 9. This spectrum is for (L_0), not for the unsigned incidence Gram (AA^{\mathsf T}).

## 4. A consistent weighted cochain Hodge structure

To avoid mixing chain and cochain metrics, specify the inner products explicitly. Let
[
d_0=\partial_1^{\mathsf T}:C^0\to C^1,
\qquad
d_1=\partial_2^{\mathsf T}:C^1\to C^2,
]
and choose cochain Gram matrices
[
H_0=I_9,\qquad H_1=G_1^{-1},\qquad H_2=I_{14}.
]
Then the adjoints are
[
d_0^*=\partial_1G_1^{-1},\qquad
d_1^*=G_1\partial_2.
]
Consequently,
[
\Delta_0=d_0^*d_0
=\partial_1G_1^{-1}\partial_1^{\mathsf T}=L_0,
]
[
\boxed{\Delta_1=
\partial_1^{\mathsf T}\partial_1G_1^{-1}
+G_1\partial_2\partial_2^{\mathsf T}},
]
[
\Delta_2=d_1d_1^*
=\partial_2^{\mathsf T}G_1\partial_2.
]
The operator (\Delta_1) is self-adjoint and nonnegative with respect to the (H_1)-inner product, not necessarily the ordinary unweighted coordinate dot product. Its kernel has dimension (b_1=0). Hodge decomposition gives
[
C^1=\operatorname{im}d_0\oplus\operatorname{im}d_1^*,
\qquad 21=8+13.
]
No complete list of the 21 eigenvalues of (\Delta_1) is claimed here.

This is a deliberately specified weighted combinatorial Hodge model. A genuinely intrinsic piecewise-flat Hodge star would require a separately chosen dual-cell construction (or a finite-element/cotangent prescription); it must not be silently identified with the diagonal edge-length matrix above.

## 5. Singer-equivariant flag-to-edge transport

Let (P) be a Singer 7-cycle on the seven Fano points and the seven Fano lines. The 21 incident flags split into three Singer orbits, represented by difference classes (d\in\{0,1,3\}):
[
F_{k,d}=(p_{k+d},\ell_k).
]
Define a set bijection to the bipyramid edges by
[
F_{k,0}\mapsto e_k,\qquad
F_{k,1}\mapsto n_k,\qquad
F_{k,3}\mapsto s_k.
]
With the corresponding block orderings, the transport matrix is (T=I_{21}), and both Singer actions are
[
P_F=P_E=\operatorname{diag}(C_7,C_7,C_7).
]
Thus (TP_F=P_ET). This is an equivariant bijection of 21-element sets; it is not an isomorphism between the Heawood graph and the bipyramid graph, nor an incidence-preserving identification of their structures.

The edge metric commutes with the Singer action:
[
G_1P_E=P_EG_1,
]
because each of the three orbit blocks has constant edge length. Hence the weighted graph Laplacian and the weighted cochain Hodge operators are (C_7)-equivariant.

This does not extend to an isometric action of the full (GL(3,2)) on the cubical metric, and no such extension is asserted for the bipyramid metric.

## 6. North-south exchange and odd data

Let (\tau) fix the equatorial vertices and edges, exchange (N\leftrightarrow S), and exchange (n_k\leftrightarrow s_k). It preserves all edge lengths and therefore
[
\tau G_1\tau^{-1}=G_1.
]
It also exchanges the upper and lower face families, with orientation signs determined by the chosen face orientations.

A torsion tensor or discrete connection has **not** yet been defined by the simplicial data above. The desired exchange-odd condition
[
\tau(T_{\mathrm{tors}})\tau^{-1}=-T_{\mathrm{tors}}
]
is a research target, not a consequence of the metric or of the flag-edge bijection. To establish it, one must first specify parallel transports on oriented incidences (including their inverse/reversal rules), define the discrete connection and torsion, and then compute the exchange action.

## 7. Exact claims versus open tasks

### Exact from the stated definitions
- (NS=\sqrt3a), equal to the vesica common chord.
- The edge lengths and diagonal matrix (G_1).
- The oriented boundary formulas, including $\partial_2D_k=-e_k-s_k+s_{k+1}$, the facewise identity $\partial_1\partial_2=0$, and the closed oriented fundamental 2-cycle $\sum_k(U_k+D_k)$.
- The ranks (8,13), Betti numbers ((1,0,1)), and Euler characteristic 2.
- The weighted graph Laplacian (L_0) and its stated (C_7)-Fourier spectrum.
- The explicitly defined weighted cochain adjoints and Hodge operators.
- The Singer-equivariant bijection between the 21 Fano flags and the 21 bipyramid edges.

### Open / not certified here
- Independent symbolic or numerical matrix verification of all displayed ranks and spectra.
- Lean formalization and compilation.
- The full numerical spectrum of (\Delta_1).
- An intrinsic piecewise-flat Hodge star from a specified dual cellulation.
- A discrete connection, torsion, curvature, and an exchange-odd torsion theorem.
- Any extension from (C_7)-equivariance to full (GL(3,2))-equivariance.

## 8. Reproducibility checklist

A subsequent audit should construct the matrices in the declared edge/face order and check:
1. (\partial_1\partial_2=0) face by face, and $\partial_2\sum_k(U_k+D_k)=0$;
2. ranks (8) and (13);
3. (G_1P_E=P_EG_1);
4. the nine eigenvalues of (L_0) against the closed forms above;
5. (H_1\Delta_1=\Delta_1^{\mathsf T}H_1) and nonnegativity;
6. (\dim\ker\Delta_1=0).

No test is marked as run by this document.
