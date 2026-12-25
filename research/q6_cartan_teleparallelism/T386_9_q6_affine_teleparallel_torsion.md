# T386.9 — An exact affine-teleparallel torsion model on Q6

## Objective

Construct a finite model on the complete 2-skeleton of the 6-cube in which
rotational curvature and translational torsion are computed separately,
then test the exchange of the two three-coordinate blocks.

Write a vertex as
\[
x=(x_0,x_1,x_2\mid x_3,x_4,x_5)\in\{0,1\}^6.
\]
There are 64 vertices, 192 unoriented edges and 240 square faces.

## Affine edge data

Use the affine group \(SE(6)=SO(6)\ltimes\mathbb R^6\), with multiplication
\[
(U,b)(V,c)=(UV,b+Uc).
\]
Every positive edge in direction \(k\) has rotational transport
\(U_{x,k}=I_6\). Its translational coframe is
\[
b_{x,k}=e_k+\tau\,s_a\,x_{3a+(r-1\bmod 3)}\,
e_{3a+(r+1\bmod 3)},
\]
where \(a=\lfloor k/3\rfloor\), \(r=k\bmod 3\),
\(s_0=+1\), and \(s_1=-1\).
The reverse edge is the affine inverse \((I,-b_{x,k})\).

This is a position-dependent discrete coframe. It is not the standard
coordinate coframe unless \(\tau=0\).

## Plaquette quantities

For a square based at \(x\), with directions \(i<j\), the oriented loop is
\(+i,+j,-i,-j\). Its affine holonomy is
\[
H_{x;ij}=(I_6,T_{x;ij}),
\]
with
\[
T_{x;ij}=b_{x,i}+b_{x+e_i,j}
          -b_{x+e_j,i}-b_{x,j}.
\]

Thus the rotational holonomy is exactly the identity on every square.
The translational plaquette defect is the discrete exterior derivative of
the coframe; in this teleparallel gauge it is the model's discrete torsion
2-form. In particular this model has zero rotational curvature but
nonzero torsion. This does **not** say the full affine Cartan curvature is
zero: its translational component is precisely the torsion defect above.

## Exact results at tau = 1

The audit `scripts/audits/q6_affine_teleparallel_torsion.py` enumerates
all 240 squares using rational arithmetic and verifies:

- 64 vertices, 192 edges and 240 squares;
- rotational holonomy is identity on every square;
- 96 squares have nonzero translational torsion and 144 have zero torsion;
- the 96 nonzero squares split into 48 supported in the left 3-cube and
  48 in the right 3-cube; no mixed-block square has nonzero torsion;
- every nonzero torsion vector has squared norm \(\tau^2\);
- reversing \(\tau\) reverses every torsion vector.

These are exact finite computations, not floating-point spectral claims.

## Exchange law

Let \(S(x_0,x_1,x_2\mid x_3,x_4,x_5)
=(x_3,x_4,x_5\mid x_0,x_1,x_2)\), with the same permutation acting on
\(\mathbb R^6\). The sign choice \(s_0=+1,s_1=-1\) gives
\[
S_*b(\tau)=b(-\tau),
\qquad
T_{S(f)}(\tau)=-S\,T_f(\tau),
\]
where the second identity uses the induced orientation on the square.
The audit checks the edge-coframe identity on all 192 positively oriented
edges and the plaquette identity on all 240 squares.

This is an exchange-odd torsion family: block exchange maps the model at
parameter \(\tau\) to the model at \(-\tau\). It is not an invariant
single background at fixed nonzero \(\tau\). The sign law is a property
of this explicit construction, not a universal theorem about Cartan
torsion.

## Relation to the Hodge and binocular sectors

The result supplies a concrete candidate torsion 2-form on Q6, but not yet
a torsion endomorphism \(K_T\) on scalar cochains or on the 36/28
symmetric/antisymmetric vertex-function decomposition. To obtain such an
operator one must specify the coefficient representation and the
contraction (for example a Clifford action or a Weitzenböck curvature
endomorphism), then compute its induced block matrix.

Consequently this certificate does not yet prove that torsion couples the
36- and 28-dimensional channels, nor that it models human binocular
disparity or Panum's fusion limit.

## Epistemic status

- **EXACT_CERTIFICATE:** affine holonomies, torsion support, norms, parameter
  reversal and block-exchange covariance for the stated rational model.
- **PROVED (within the model):** rotational curvature vanishes while the
  translational torsion 2-form is nonzero.
- **OPEN:** geometric derivation of this coframe from the B7 embedding or
  PSU model; construction of \(K_T\); a torsionful Bochner–Weitzenböck
  identity; Hodge spectral consequences and binocular interpretation.
