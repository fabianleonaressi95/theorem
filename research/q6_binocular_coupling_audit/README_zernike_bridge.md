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


## 6. Zeckendorf indexing of the first 64 modes

For a Q6 state (l,r) with l,r in F_2^3, retain the positional state
index
\[
q(l,r)=l+8r\in\{0,\ldots,63\}.
\]
The canonical Zernike shell rank is s=q+1, because the shell enumeration
is 1-based. Write s in its unique Zeckendorf form using
\(F_2=1,F_3=2,F_4=3,\ldots\), with no adjacent Fibonacci indices. The
rank s selects the admissible signed angular label
\[
n=0,1,\ldots,\qquad m=-n,-n+2,\ldots,n,
\]
where the cumulative shell count is T_n=(n+1)(n+2)/2. In the real
basis, negative m selects the sine mode, positive m the cosine mode,
and zero the axisymmetric mode.

Thus the 64 Q6 states are put in bijection with the first 64 real Zernike
modes. This is a reproducible indexing convention, not a geometric
intertwiner. In particular it does not preserve XOR addition, Hamming
adjacency, Fano incidence, or the 1+7_L+7_R+49 sector decomposition.
The repository's earlier Zeckendorf audit explicitly warns that the
positional map q=l+8r is not a nontrivial Zeckendorf group encoding.
The API returns the positional index, the Zeckendorf digits of rank
index+1, and the corresponding mode separately. For reference, the
integer 63 itself has Zeckendorf expansion 63=55+8=F_10+F_6,
whereas the 64th mode is selected by rank 64.

## 7. Leibniz calculus on Q6

For a function f:Q_6 -> R, define the six forward differences
\[
D_i f(q)=f(q\oplus e_i)-f(q),
\]
with three coordinates in the left factor and three in the right factor.
For this forward-difference convention the exact product identity is
\[
\boxed{D_i(fg)=g\,D_i f+f\,D_i g+(D_i f)(D_i g).}
\]
The final term is the discrete Leibniz defect. It is not discarded: its
sector support is the object audited in audits/Q6_LEIBNIZ_SECTORS.json.
The module now exposes the six Q6 difference operators, the defect, and a
residual function for the identity. The convention matches
scripts/audit_q6_leibniz_sectors.py.

This is distinct from the ordinary differential Leibniz rule on the
continuous Zernike polynomial layer. A future chain/intertwining theorem
must compare these two calculi through an explicitly defined transform;
the rank bijection alone does not establish that comparison.

## 8. Combined status

- EXACT_CONSTRUCTION: Zeckendorf round-trip indexing for ranks 1..64.
- EXACT_CONSTRUCTION: bijection between those ranks and the first 64
  admissible real Zernike modes.
- EXACT_IDENTITY: twisted forward-difference Leibniz rule on Q6.
- OPEN: equivariance of the state-to-mode map under Q6 symmetries.
- OPEN: compatibility between discrete Q6 differences and continuous
  Zernike derivatives/products.
- OPEN: whether the induced modal Gram matrix K_Z respects the
  1+7_L+7_R+49 splitting or is proportional to P_eq.
- OPEN: a chain map into Q6 cochains, full-sphere gluing, and a
  physically calibrated binocular transport.

The tests added for these finite identities are defined but have not been
executed in this workflow.
