# Zernike modal basis to Q6: a non-forced bridge

## 1. What Zernike supplies

On the unit disk, the real Zernike modes are
\[
Z_n^{m,c}(\rho,\theta)=N_{nm}R_n^m(\rho)\cos(m\theta),\qquad
Z_n^{m,s}(\rho,\theta)=N_{nm}R_n^m(\rho)\sin(m\theta),
\]
where \(0\leq m\leq n\), \(n-m\) is even, and the sine mode is omitted for
\(m=0\). With the disk inner product
\[
\langle f,g\rangle_D=\frac1\pi\int_0^{2\pi}\int_0^1
f(\rho,\theta)g(\rho,\theta)\,\rho\,d\rho\,d\theta,
\]
the normalization is \(N_{n0}=\sqrt{n+1}\) and
\(N_{nm}=\sqrt{2(n+1)}\) for \(m>0\). Through radial order \(N\), the
number of real modes is \((N+1)(N+2)/2\).

## 2. Rotation is already represented

For a relative rotation of identical, concentric pupils, the modal transport is
block diagonal in \((n,m)\). In each real cosine/sine pair it is a two-dimensional
rotation by \(m alpha\). The mode basis and this representation are implemented
in zernike_q6_bridge.py. This is a representation of pupil-plane rotations on
each finite truncation; it is not a fitted Q6 symmetry.

This simple rotation model does not include translation/decentration, unequal
pupil masks, noncircular pupils, refraction, propagation, or a full retinal
correspondence map. Those require additional calibrated operators.

## 3. Explicit interface to the 64 Q6 states

The bridge does not invent a correspondence between eight elements of
F_2^3 and Zernike modes. It requires two measured or independently defined
coefficient maps
\[
A_L,A_R\in\mathbb R^{8\times K}
\]
and a modal transport matrix \(T\in\mathbb R^{K\times K}\). For each state
q=(l,r), with index l+8r, define the mismatch feature
\[
e_{(l,r)}=a_L(l)-T a_R(r).
\]
Stacking these rows gives E in R^(64 x K). A natural positive semidefinite
state-coupling Gram matrix is
\[
K_Z=EE^T\succeq0.
\]
It is generally dense and is not assumed to equal the diagonal selector
P_eq. The code provides a scalar-fit residual to test whether K_Z is
proportional to P_eq, but that comparison is meaningful only after the
coefficient maps and transport have empirical provenance.

## 4. Relation to the existing operator

The existing model is
\[
H_\lambda=L_{\rm hamming}(Q_6)+\lambda P_{\rm eq}.
\]
The Zernike-informed extension to test is
\[
H_{\lambda,\eta}=L_{\rm hamming}(Q_6)+\lambda P_{\rm eq}+\eta K_Z,
\qquad \eta\geq0.
\]
Since K_Z is positive semidefinite, this preserves positive semidefiniteness
and gives monotone ordered eigenvalues in eta. It does not imply that K_Z
commutes with eye swap or any GL(3,2) action; those properties must be tested
from the actual coefficient maps.

## 5. What is and is not established

- PROVED by construction: the finite Zernike rotation matrix is orthogonal;
  K_Z=EE^T is positive semidefinite.
- Not established: a physical assignment A_L,A_R for the eight local states;
  calibrated binocular transport; equivalence to P_eq; Panum/Vieth-Muller
  correspondence; Cartan connection or Weitzenbock term.
- Status: basis/representation implementation is specified; empirical
  Zernike-to-Q6 coupling remains OPEN until measured coefficient maps are
  supplied and the induced matrix is audited.

Run:
    python -m pip install numpy
    python -m unittest -v test_zernike_q6_bridge.py

No test execution is claimed by this commit.
