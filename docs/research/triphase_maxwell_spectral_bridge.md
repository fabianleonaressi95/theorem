# Spectral origin of the response polynomial and the three-phase Maxwell comparison

## 1. The original definition of x

In the existing reduced spectral construction, x is the spectral variable of

\[
L_{\mathrm{red}}=\operatorname{diag}(0,4,6).
\]

The response polynomial is fixed by the three spectral data

\[
f(0)=\frac12,\qquad f(4)=\frac35,\qquad f(6)=\frac7{10}.
\]

Writing f(x)=a+bx+cx^2 and solving these three equations gives

\[
a=\frac12,\qquad b=\frac1{120},\qquad c=\frac1{240},
\]

hence

\[
\boxed{f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}
=\frac12+\frac{x(x+2)}{240}.}
\]

This is an exact interpolation identity on the spectrum {0,4,6}. It is not an interpolation in the physical angle x=12 degrees.

## 2. Spectral projectors

For L=L_red, the exact projectors are

\[
P_0=I-\frac5{12}L+\frac1{24}L^2,
\]

\[
P_4=\frac34L-\frac18L^2,
\]

\[
P_6=-\frac13L+\frac1{12}L^2.
\]

They satisfy

\[
P_iP_j=\delta_{ij}P_i,\qquad P_0+P_4+P_6=I,
\]

and

\[
f(L)=\frac12P_0+\frac35P_4+\frac7{10}P_6.
\]

Thus the response is fully determined once the reduced operator and its three eigenspaces are specified.

## 3. The canonical cyclic three-phase network

For a balanced three-phase cycle, orient the three branches cyclically and use the incidence matrix

\[
B=\begin{pmatrix}
1&-1&0\\
0&1&-1\\
-1&0&1
\end{pmatrix}.
\]

The phase-node Laplacian is

\[
L_3=B^TB=3I-J,
\]

where J is the all-ones matrix. Its spectrum is

\[
\operatorname{spec}(L_3)=\{0,3,3\}.
\]

The zero mode is the common-mode direction (1,1,1); the two-dimensional orthogonal complement is the balanced phase plane. The projector onto the balanced plane is

\[
P_{\mathrm{bal}}=I-\frac13J=\frac13L_3.
\]

The eigenvalue 3 is the squared singular value of the cyclic incidence map on the balanced plane. It is also the square of the Vesica/equilateral chord scale \(\sqrt3\) for unit phase vectors separated by 120 degrees:

\[
|e^{i0}-e^{i2\pi/3}|^2=3.
\]

This is an exact geometric and network identity.

## 4. A decisive non-identification result

The canonical unweighted three-phase cycle has eigenvalues {0,3,3}, not {0,4,6}. Therefore it is not legitimate to identify L_red with this Maxwell graph Laplacian without an additional, explicitly derived constitutive or geometric operator.

Applying the already-defined polynomial to L_3 gives

\[
f(L_3)=\frac12P_{\mathrm{cm}}+\frac9{16}P_{\mathrm{bal}},
\]

where \(P_{\mathrm{cm}}=J/3\). The balanced response is 9/16, not 3/5 or 7/10. This mismatch is a useful falsifiable diagnostic: the simple unweighted C3 network alone does not generate the reduced spectrum {0,4,6}.

A weighted three-phase impedance/admittance model could have a different spectrum, but its edge constitutive parameters must come from the Maxwell/material model, not be selected to force the desired eigenvalues.

## 5. Relation to the soccer-ball 12-degree wedges

For the truncated icosahedron, each vertex has one pentagon and two hexagons incident. The intrinsic polyhedral angle defect is

\[
\delta=360^\circ-(108^\circ+120^\circ+120^\circ)=12^\circ.
\]

There are 60 vertices, so

\[
\sum_v\delta_v=720^\circ=4\pi.
\]

The numerical identities

\[
120=2\cdot60,\qquad 240=4\cdot60
\]

are exact. They show that the denominators of f can also be expressed using twice and four times the soccer-ball vertex count. Separately, the original reduced construction used a 120-element flag normalization \(N_{\mathrm{flag}}=120\). These are two equal counts, but an explicit incidence bijection between the flag set and twice the soccer-ball vertex set has not yet been established. The equality of counts alone does not prove that the two normalizations are the same geometric object.

The 12-degree curvature defect, the 120-degree C3 rotation, and the 120-element flag normalization must remain distinct data until a map between their underlying structures is constructed.

## 6. Quaternionic lift

A spatial 120-degree rotation about unit axis n lifts to

\[
q_{120}=\cos60^\circ+\mathbf n\sin60^\circ,
\qquad q_{120}^3=-1,\quad q_{120}^6=1.
\]

The three phase directions lie in the plane orthogonal to n and have pairwise chord length \(\sqrt3\) when normalized to unit radius. The SU(2) lift records the spinorial double cover; it does not by itself determine the Maxwell constitutive operator or the coefficients b,c of f.

## 7. Status

**Exact:**
- interpolation of f on the reduced spectrum {0,4,6};
- exact spectral projectors P0,P4,P6;
- spectrum {0,3,3} and balanced projector for the unweighted three-phase cycle;
- response f(L3) with balanced eigenvalue 9/16;
- soccer-ball defect 12 degrees at each of 60 vertices and total 4 pi;
- quaternionic order-six lift of the 120-degree spatial rotation.

**Open:**
- derive the physical reduced operator whose spectrum is {0,4,6} from a specified three-phase Maxwell system, including its impedance/admittance constitutive matrix and boundary conditions;
- identify a natural map between that operator's eigenspaces and the Q6/icosahedral/tetrad sectors;
- establish any flag-to-soccer-ball incidence correspondence underlying the shared number 120.

No electromagnetic law or fine-structure-constant derivation is claimed by spectral interpolation alone.
