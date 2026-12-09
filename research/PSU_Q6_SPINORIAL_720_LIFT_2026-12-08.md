# PSU–Q6–QLG: spinorial 720-degree lift

**Status:** exact finite-dimensional representation identities and regression tests. No claim is made that the PSU physically rotates through 720 degrees or that face reversal itself is a 2π rotation.

## 1. Spin-1/2 rotation

For a unit spatial axis \(\hat n\), the spin-1/2 representation is

\[
U(\theta,\hat n)=\exp\!\left(-\frac{i\theta}{2}\hat n\cdot\boldsymbol\sigma\right)
=\cos\frac\theta2 I-i\sin\frac\theta2\,\hat n\cdot\boldsymbol\sigma.
\]

Consequently,

\[
U(2\pi,\hat n)=-I,\qquad U(4\pi,\hat n)=+I.
\]

More generally, \(U(\theta+2\pi)=-U(\theta)\) and \(U(\theta+4\pi)=U(\theta)\). The adjoint action

\[
U(\hat n\cdot\boldsymbol\sigma)U^\dagger
\]

induces the ordinary Rodrigues rotation \(R(\theta)\in SO(3)\). Thus \(SU(2)\to SO(3)\) is a double cover with kernel \(\{+I,-I\}\).

A 2π rotation changes the spinor vector by a sign. Its rank-one projector \(|\psi\rangle\langle\psi|\) is unchanged; the sign can nevertheless matter in interference relative to another coherent amplitude. The 4π rotation returns the spinor itself.

## 2. Three different Z2 structures

Do not identify these operations:

1. **Geometric face exchange** \(S_f\): swaps the two oriented sides of the same PSU surface, with \(S_f^2=I\).
2. **Spinorial central element** \(z_s=-I\): acts on the spinor fiber, commutes with every \(SU(2)\) element, and obeys \(z_s^2=I\).
3. **Spin lift of a frame holonomy**: a path in \(SO(3)\) lifts to a path in \(SU(2)\); a closed 2π loop in \(SO(3)\) lifts from \(+I\) to \(-I\), while the 4π loop closes at \(+I\).

The first is a permutation of geometric face labels; the second is a scalar action on spinors. In a product space they act on different tensor factors and commute, but they are not the same operator. The code tests this distinction explicitly.

## 3. What the normal reversal does not imply

The normal reversal \(n\mapsto -n\) in the two-face surface model is not, by itself, a 2π rotation. An adapted frame includes tangent vectors as well as the normal. Reversing only the normal reverses the orientation of that triad; restoring a chosen right-handed convention requires an additional frame convention. Depending on the geometric structure being preserved, the comparison may involve an orientation-reversing map and a Pin lift, or a specified proper Lorentz transformation with a compensating tangent-frame change.

Therefore no canonical spinorial sign can be assigned to the face exchange until the face-frame identification and its Spin/Pin lift are specified. The 720-degree spinor periodicity is exact, but it does not solve the PSU throat matching problem.

## 4. Q6 integration

The new module is a representation-level primitive for the existing Q6 Dirac sector. It does not change the 512×512 Hamiltonian or add a new dynamical degree of freedom. The existing \(64=1+7+7+49\) decomposition remains untouched.

Tests cover:
- \(U(2\pi)=-I\) and \(U(4\pi)=I\) for coordinate and generic axes;
- 2π sign change and invariance of the spinor projector;
- 2π anti-periodicity and 4π periodicity for arbitrary angles;
- unitarity, determinant one, and projection to the Rodrigues \(SO(3)\) rotation;
- distinction between face exchange and the spinorial central element;
- Pauli algebra and invalid-axis rejection.

**Not established:** a Pin/Spin lift of PSU face reversal, the induced spin structure on the PSU worldvolume, a Lorentzian \(Spin(1,3)\) link, Dirac boundary conditions at \(l=0\), spontaneous spin generation, or a physical 720° rotation of the PSU.

## 5. Next gate

The next geometric step is to provide an adapted tetrad on each face and an explicit transition map \(\Lambda_{+-}\). Its lift to Spin or Pin must then be fixed and tested against the induced Dirac boundary operator. Only that map can determine whether face exchange carries a spinorial sign or another Clifford action.
