# RGS quaternionic–tetrad bridge and gauge-generator audit

**Status:** executable finite-algebra audit and a first discrete transport scaffold.
**Epistemic boundary:** the Lie-algebra representation checks and the quaternion/tetrad identities are mathematical checks. They do not derive the Standard Model from Bagua/PSU, nor do they establish a continuum Lorentzian solution of Einstein–Cartan gravity.

## 1. Gauge generators on the 32-state Fock space

Take five fermionic modes and the full exterior/Fock space
\[
\mathcal H=\Lambda^\bullet\mathbb C^5,\qquad \dim_\mathbb C\mathcal H=2^5=32.
\]
Split the one-particle space as
\[
\mathbb C^5=\mathbb C^3_C\oplus\mathbb C^2_L.
\]
The first three modes carry the defining representation of colour \(SU(3)\), and the last two carry the defining representation of weak \(SU(2)\). This is a declared standard embedding, not a result derived from the eight Bagua states.

Use the Hermitian generators
\[
T_a^{(3)}=\frac{\lambda_a}{2},\quad a=1,\ldots,8,
\qquad
T_r^{(2)}=\frac{\sigma_r}{2},\quad r=1,2,3,
\]
embedded in the corresponding 3- and 2-dimensional blocks. Choose
\[
Y=\operatorname{diag}\left(-\frac13,-\frac13,-\frac13,
\frac12,\frac12\right).
\]
The trace of \(Y\) is zero. On the 32-state Fock space all generators act by second quantization:
\[
d\Gamma(A)=\sum_{i,j=1}^5 A_{ij}c_i^\dagger c_j.
\]
The audit checks the Lie-bracket homomorphism
\[
[d\Gamma(A),d\Gamma(B)]=d\Gamma([A,B]),
\]
the mutual commutation of the colour, weak and hypercharge algebras, Hermiticity, and preservation of fermion-number parity. Quadratic Casimirs \(C_2(SU(3))=\sum_a T_aT_a\) and \(C_2(SU(2))=\sum_r t_rt_r\) are also checked on the even sector, resolving the six charge blocks into the expected triplet/antitriplet, doublet and singlet factors.

The even sector has dimension 16 and its hypercharge multiplicities are:

| \(Y\) | Multiplicity in \(\Lambda^{\rm even}\mathbb C^5\) |
|---:|---:|
| \(-2/3\) | 3 |
| \(-1/2\) | 2 |
| \(0\) | 1 |
| \(1/6\) | 6 |
| \(1/3\) | 3 |
| \(1\) | 1 |

These are the dimensions and charges expected from the standard decomposition
\[
\mathbf{16}= (\mathbf3,\mathbf2)_{1/6}
\oplus(\bar{\mathbf3},\mathbf1)_{-2/3}
\oplus(\bar{\mathbf3},\mathbf1)_{1/3}
\oplus(\mathbf1,\mathbf2)_{-1/2}
\oplus(\mathbf1,\mathbf1)_{1}
\oplus(\mathbf1,\mathbf1)_{0}.
\]
The identification follows from the chosen \(SU(3)\times SU(2)\times U(1)\subset SU(5)\) action on the exterior algebra. It does **not** show that Bagua/PSU degrees of freedom generate this embedding. The audit verifies the operator algebra and parity preservation; the representation-theoretic interpretation should still be independently reviewed before claiming a phenomenological model.

## 2. The imaginary unit as a complex structure

On the realification of a complex coordinate \(z=x+iy\), multiplication by \(i\) is
\[
J(x,y)=(-y,x),\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad J^2=-I.
\]
This is an exact quarter-turn in the complex coordinate plane. It is not automatically a rotation in physical three-space or spacetime. The continuous phase \(e^{i\theta}\) gives planar rotations; a physical rotation requires a specified group representation and generator.

## 3. Quaternion algebra and Spin(3)

Represent a quaternion as \(q=a+bi+cj+dk\), with
\[
i^2=j^2=k^2=ijk=-1.
\]
A unit quaternion
\[
q=\cos(\theta/2)+\mathbf n\sin(\theta/2)
\]
acts on a spatial vector, represented as a pure imaginary quaternion, by
\[
\mathbf v' = q\mathbf v q^{-1}.
\]
This realizes the double cover \(SU(2)\simeq Spin(3)\to SO(3)\). The code also checks a faithful 2×2 complex matrix representation of quaternion multiplication. For the full Lorentz group the relevant spin group is \(Spin(1,3)\simeq SL(2,\mathbb C)\), not the compact unit-quaternion group alone.

## 4. Q6 link transport and face holonomy

The audit constructs the 6-cube graph with 64 vertices, 192 unoriented edges and 240 square faces. Each positively oriented edge in one of the six coordinate directions receives a unit quaternion \(U_{uv}\); the reversed edge receives its inverse:
\[
U_{vu}=U_{uv}^{-1}.
\]
For each square face, compute
\[
H_f=U_{12}U_{23}U_{34}U_{41}.
\]
The code checks unit norm and orientation reversal. Nontrivial \(H_f\) is a discrete curvature/holonomy diagnostic. The present direction-to-quaternion assignment is a controlled toy connection, not a fitted physical field.

## 5. Tetrad reconstruction

A canonical path from the Q6 origin defines a vertex quaternion \(q_v\). It rotates a spatial triad, while the time leg is kept fixed. This gives a coframe \(e^a{}_{\mu}(v)\) and the reconstructed metric
\[
g_{\mu\nu}(v)=\eta_{ab}e^a{}_{\mu}(v)e^b{}_{\nu}(v),
\qquad \eta=\operatorname{diag}(-1,1,1,1).
\]
The audit checks invertible orthonormal frames and exact Minkowski metric up to numerical tolerance at all 64 vertices.

**Important limitation:** this is a kinematic tetrad field built from quaternionic frame rotations. It is not yet a complete discrete Cartan calculus. In particular, a covariant discrete torsion 2-form, an independent Lorentz connection, a discrete action and its variations, local Lorentz covariance, and a continuum/convergence analysis remain to be implemented. Face holonomy alone is not a complete curvature tensor.

## 6. Reproduction

Run:
```bash
python audits/rgs_quaternionic_tetrad_bridge.py
```

The standard-library test suite covers:
- 8 + 3 gauge generators and the hypercharge operator on all 32 Fock states;
- second-quantized Lie brackets and commuting gauge factors;
- the even/odd 16+16 split, even-sector hypercharge multiplicities, and SU(3)/SU(2) quadratic-Casimir eigenvalues;
- the complex structure \(J^2=-I\);
- quaternion multiplication and its 2×2 complex representation;
- Q6 edge/face counts, inverse link transport and face holonomies;
- quaternion-generated tetrads and Minkowski metric reconstruction.

## 7. Epistemic register

| Claim | Status |
|---|---|
| \(J^2=-I\) for multiplication by \(i\) | EXACT |
| Quaternion algebra and \(SU(2)\to SO(3)\) action | EXACT |
| \(d\Gamma\) preserves Lie brackets | EXACT algebraic identity; finite numerical audit |
| Standard embedded \(SU(3)\times SU(2)\times U(1)_Y\) action on 32 states | EXACT construction |
| Even-sector 16-dimensional charge multiplicities | EXACT |
| Bagua/PSU derives the gauge embedding | OPEN |
| Quaternionic link field defines a physical spacetime connection | HYPOTHESIS |
| Current tetrad scaffold gives full Cartan torsion/curvature dynamics | NOT IMPLEMENTED |
| Lorentzian continuum limit and Einstein–Cartan/Sakharov dynamics | OPEN |


## 8. Lorentzian and Cartan extension

The next implementation is documented separately in [RGS_DISCRETE_CARTAN_LORENTZ_TWO_SHEET.md](RGS_DISCRETE_CARTAN_LORENTZ_TWO_SHEET.md). It adds an SL(2,C) spinor representation of Lorentz rotations and boosts, independent Q6 link connections, transported coframe-closure torsion diagnostics, face holonomies, and a two-sheet exchange/mixing operator. These are finite kinematic constructions; a covariant discrete Cartan action, field equations, physical cut-and-project and continuum limit remain open.
