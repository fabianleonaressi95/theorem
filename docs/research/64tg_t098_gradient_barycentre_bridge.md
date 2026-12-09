# 64-TG × T098: tetrahedral gradients and barycentric duality

## Purpose and theorem hierarchy

This note connects the exact FCC/D3 reconstruction of the 64-TG to the
already merged gradient–barycentre laws:

- **T098** is the foundational two-circle law: the positive triangle carries
  the mean-gradient/boundary-flux construction; the reflected negative
  triangle carries the paired barycentre and covariance.
- **T097** is the downstream kinematic Frank–Burgers application. Its
  gradient polar frame, structured-gradient mismatch, discrete Stokes
  closure and barycentric covariance correction are not replaced here.
- The present 64-TG bridge supplies an exact 3D tetrahedral cell geometry
  and applies T098 on its 2D triangular faces. It does not silently promote
  a planar theorem to a new 3D physical constitutive law.

## 1. Exact 64-TG barycentres and the two 20-cell simplexes

Use the established integer FCC/D3 coordinates \(n\in\mathbb Z^3\), with
physical embedding
\[
x(n)=\frac{a}{2\sqrt2}n.
\]
For a tetrahedron \(T=[n_0,n_1,n_2,n_3]\), its physical barycentre is
\[
b_T=\frac{a}{2\sqrt2}\frac{n_0+n_1+n_2+n_3}{4}.
\]
The exact barycentre-grid coordinate already used in the IVM reconstruction
is
\[
q_k=\frac{(n_0)_k+(n_1)_k+(n_2)_k+(n_3)_k+6}{4},
\qquad q\in\{0,1,2,3\}^3.
\]
Therefore
\[
\boxed{\frac{b_T}{a}=
\frac{q_T-(3/2,3/2,3/2)}{2\sqrt2}.}
\]
This is an exact affine correspondence, not a fitted coordinate map.

The two candidate IVM clusters are
\[
\mathcal I_-=\{T:q_1+q_2+q_3\leq3\},\qquad
\mathcal I_+=\{T:q_1+q_2+q_3\geq6\},
\]
each with 20 tetrahedra and shell counts \(10+6+3+1\). The map
\(n\mapsto-n\) sends \(q\mapsto3-q\) and \(b_T\mapsto-b_T\), pairing
the two clusters exactly.

The middle band \(q_1+q_2+q_3\in\{4,5\}\) has 24 tetrahedra. It is
**not** the same subset as the 24 axial-octahedron-incidence-one cells
from the independent 40+24 audit: the two subsets intersect in 6 cells.
This mismatch remains open and is not repaired by the gradient bridge.

## 2. Three-dimensional P1 gradient on each tetrahedron

Let \(f\) be a scalar field specified at the 63 FCC/D3 vertices. On a
tetrahedron \(T\), let \(\lambda_i\) be its four barycentric shape functions.
The P1 interpolant is
\[
f_h|_T=\sum_{i=0}^3 f(n_i)\lambda_i,\qquad
\boxed{\nabla_T f_h=\sum_{i=0}^3 f(n_i)\nabla\lambda_i.}
\]
The gradient is constant on each tetrahedron. For every affine field
\(f(x)=c+g\cdot x\), the exact reproduction identity is
\[
\nabla_T f_h=g
\]
on all 64 tetrahedra. On a shared triangular face, the tangential gradient
trace is single-valued; the normal derivative may differ between the two
incident tetrahedra.

Under the exact central inversion \(x\mapsto-x\), the transported scalar
field \(f^I(x)=f(-x)\) satisfies
\[
\nabla f^I(x)=-\nabla f(-x).
\]
This is the 3D inversion action pairing the two 20-cell clusters. It is
not the same map as T098's in-plane line reflection.

## 3. Exact tetrahedral barycentric covariance and quadrature

For a uniform-volume point \(X\) in a regular tetrahedron of edge
\(a/2\), the exact covariance about its barycentre is
\[
\boxed{\Sigma_T=\mathbb E[(X-b_T)(X-b_T)^T]
=\frac{a^2}{160}I_3.}
\]
Consequently, for a scalar density \(\rho\in C^3(T)\), Taylor expansion
about the tetrahedral barycentre gives
\[
\boxed{
\mathbb E_T[\rho(X)]
=\rho(b_T)+\frac12D^2\rho(b_T):\Sigma_T+R_T
=\rho(b_T)+\frac{a^2}{320}\Delta\rho(b_T)+R_T.
}
\]
With \(h_T=\operatorname{diam}(T)=a/2\), one valid remainder estimate is
\[
|R_T|\leq\frac{h_T^3}{6}\sup_T\|D^3\rho\|_{\rm op}.
\]
For quadratic \(\rho\), the barycentric expansion is exact. The full
covariance tensor is retained; the isotropic scalar Laplacian form follows
here from the regular tetrahedron's isotropic covariance.

For a P1 field whose density depends only on the constant cell gradient,
the density is cellwise constant and this correction vanishes. It is
nontrivial for spatially varying densities such as declared energy,
incompatibility or anisotropy densities. Singular core densities require
cell exclusion or an explicitly stated regularisation, as in T097.

## 4. T098 applied to each triangular face

T098 is planar. Its exact application here is facewise, not as a claim that
the 3D tetrahedron itself is a two-circle object.

Take any oriented equilateral triangular face \(F\) of side
\(r=a/2\), choose an edge \(C_1C_2\), and set
\[
u=\frac{C_2-C_1}{r},\qquad M=\frac{C_1+C_2}{2}.
\]
Let \(u^\perp\) be the positive in-plane quarter-turn. The third vertex of
the actual face is \(P_+=M+\sqrt3r\,u^\perp/2\), after choosing its positive
orientation. T098 constructs its reflected partner
\[
P_-=M-\frac{\sqrt3r}{2}u^\perp.
\]
The two are the intersections of the equal-radius circles centred at
\(C_1,C_2\), and the negative-branch barycentre is
\[
\boxed{B_-=M-\frac{r}{2\sqrt3}u^\perp,\qquad
B_+-B_-=\frac{r}{\sqrt3}u^\perp.}
\]
The reflected triangle is a **dual sampling triangle**. It is not asserted
to be another physical face in the FCC/D3 mesh, nor to be the negative
tetrahedral IVM cluster.

For a face restriction of a scalar field \(f\), the T098 positive-branch
mean tangential gradient is
\[
\mathcal G_F[f]=\frac1{|F|}\int_F\nabla_F f\,dA
=\frac1{|F|}\int_{\partial F}f\,n_F\,ds.
\]
For affine \(f\), this equals its exact constant tangential gradient.
Under the T098 reflection \(Q_F=2uu^T-I_2\), the transported gradient
transforms by \(Q_F\), and the negative-branch barycentre/covariance are
the corresponding reflected moments.

The two involutions must remain distinct:

1. 3D central inversion \(n\mapsto-n\): pairs the two 20-cell tetrahedral
   simplexes and their tetrahedron barycentres;
2. 2D T098 reflection across the chosen face edge: pairs a positive face
   triangle with its negative dual sampling triangle and transports its
   tangential gradient.

No automatic identification of these maps, nor of their respective
barycentres, is assumed.

## 5. Combined operational law for the 64-TG

The combined discrete construction is:

1. Build the exact 63-vertex/240-edge/64-tetrahedron FCC/D3 complex.
2. Compute each tetrahedron barycentre \(b_T\), its exact grid label \(q_T\),
   and the \(20+20+24\) barycentre-simplex partition.
3. Given nodal scalar data \(f\), compute \(\nabla_T f_h\) by the P1
   barycentric shape-function formula.
4. For a smooth cell density \(\rho\), evaluate the barycentric sample and
   the covariance correction \(a^2\Delta\rho/320\), with the T097/T068
   regularity and remainder conditions.
5. On each triangular face, use T098's mean-gradient boundary-flux identity
   and reflected negative-branch barycentre as a local planar duality test.
6. If the field is a structured deformation with the T097/T079 split
   \(\nabla g=G+\mathsf D\), compute rotational data from the polar frame of
   \(G\), translational closure from the circulation of \(\mathsf D\), and
   combine them only by the ordered \(SE(2)\)/Cartan transport already
   specified in T097/T098.

The cell barycentre is a quadrature point, not a Burgers vector. The
centroid displacement between two cells is not a substitute for
\(\oint\mathsf D\,t\,ds\). The T098 reflection transports gradient and
barycentric data according to their tensor character; it does not identify
Frank and Burgers sectors or create a new constitutive map.

## 6. Reproduction and epistemic status

Run:
    python scripts/audit_64tg_t098_gradient_barycentre_bridge.py
    python -m unittest discover -s tests -p "test_64tg_t098_gradient_barycentre_bridge.py" -v

Exact in the current FCC/D3 model and its declared face geometry:
- tetrahedron barycentre to \(4^3\) grid formula;
- 20+20 candidate simplex partition and central-inversion pairing;
- uniform tetrahedral covariance \(a^2I_3/160\);
- P1 reproduction of affine gradients on all 64 tetrahedra;
- T098 two-circle, reflected-barycentre and boundary mean-gradient
  identities on all 256 tetrahedral faces.

Not established by this audit:
- nonlinear measured-field reconstruction or convergence;
- identification of the negative T098 sampling triangle with a physical
  FCC/D3 face or tetrahedron;
- equivalence of the simplex middle-24 and axial-incidence-one 24 sets;
- historical authentication of the complete source 40+24 construction;
- a new 3D physical constitutive law.

The bridge is an exact geometric/numerical compatibility layer between
the 64-TG cell model and T098. Physical assignments remain model-dependent.
