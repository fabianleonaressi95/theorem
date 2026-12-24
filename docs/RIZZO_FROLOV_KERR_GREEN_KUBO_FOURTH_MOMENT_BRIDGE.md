# Rizzo–Frolov–Kerr–Green–Kubo: scaling and fourth-moment bridge

**Classification: CONDITIONAL_ANALYSIS / NUMERIC_RGS_INPUT_SEPARATE / OPEN_PHYSICAL_IDENTIFICATION.**

## 1. Rizzo's static scaling datum

The letter discussed in the 13 December 2026 exchange gives
\[
\frac{mc\bar r}{\hbar}=\frac{\alpha}{2}.
\]
Thus
\[
\bar r=\frac{\alpha\hbar}{2mc},\qquad m\bar r=\frac{\alpha\hbar}{2c}.
\]
For the two reported configurations,
\[
\bar r_2=2\bar r_1,\qquad m_2=m_1/2.
\]
This is a fixed-product scaling relation. It is not, by itself, a field equation or a proof that one dynamical trajectory connects the configurations.

The normalized curvature profiles reportedly superpose after rescaling radius and central curvature. That is evidence for a self-similar pair of static profiles. A dynamical self-similarity claim additionally requires the source stress tensor and field equations to transform consistently.

## 2. Moment scaling: general formula before choosing Rizzo's definition

Let a static spherical scalar curvature profile have the scaling form
\[
R_\lambda(r)=\lambda^{-2}R_1(r/\lambda),
\]
and use the Euclidean leading-order radial measure \(dV=4\pi r^2dr\). Define, only for this scaling audit,
\[
\mathcal M_p(\lambda)=\int R_\lambda(r)^p\,dV.
\]
Changing variables \(r=\lambda x\) gives
\[
\boxed{\mathcal M_p(\lambda)=\lambda^{3-2p}\mathcal M_p(1).}
\]
Consequently,
\[
\frac{\mathcal M_p}{\mathcal M_q}\mapsto
\lambda^{-2(p-q)}\frac{\mathcal M_p}{\mathcal M_q}.
\]
A length can be formed, for example, as
\[
r_{p,q}=\left(\frac{\mathcal M_p}{\mathcal M_q}\right)^{1/[2(q-p)]},
\quad q\ne p,
\]
which scales linearly with \(\lambda\). This is a dimensional template, not an assertion that it is Rizzo's definition. In a curved spatial slice the proper-volume measure changes; if the moments use signed curvature, absolute curvature, central normalization, or a different weight, the scaling must be recomputed from that exact definition.

The transcript available in the repository does not state the exact pair of scalar-curvature moments defining \(\bar r\), nor their integration measure and boundary terms. Therefore the exact fourth-moment identity cannot yet be reconstructed from the transcript alone. Do not silently substitute the RGS tensor moment below.

## 3. Keep the two fourth moments separate

There are two mathematically different objects:

1. Rizzo's scalar-curvature moments, used to define a characteristic radius \(\bar r\).
2. The RGS 64-site rank-four spatial tensor
\[
M_{ijkl}^{(4)}=\sum_{s=1}^{64}x_i^{(s)}x_j^{(s)}x_k^{(s)}x_l^{(s)},
\]
whose trace-free cubic anisotropy acts on \(\mathrm{Sym}_0(3)\).

The second object is already implemented in src/rgs_fourth_moment_bridge.py. Its isotropic projection and cubic \(E_g\oplus T_{2g}\) splitting are finite-seed numerical results. They are not Rizzo's curvature moments and cannot be inserted into \(\bar r\) without a proven map from the 64 seed points to the curvature field and its measure.

The correct bridge to investigate is a covariant, weighted spatial moment of the curvature profile, with its angular anisotropy resolved into irreducible sectors. Only after specifying that map can the RGS rank-four tensor be interpreted as a discretization of a continuum curvature moment.

## 4. Kerr scaling test: an important obstruction

Write the dimensionless Kerr spin
\[
\chi=\frac{cJ}{Gm^2},\qquad |\chi|\le1.
\]
At fixed \(\chi\), angular momentum scales as \(J\propto m^2\). Hence for \(m_2=m_1/2\),
\[
J_2=J_1/4.
\]
The Kerr horizon radius is
\[
r_+=\frac{Gm}{c^2}\left(1+\sqrt{1-\chi^2}\right),
\]
so at fixed \(\chi\), halving the mass halves the horizon radius:
\[
r_{+,2}=r_{+,1}/2.
\]
By contrast, Rizzo's characteristic radius doubles. Therefore Rizzo's \(\bar r\) cannot be identified with the Kerr horizon radius in a fixed-\(\chi\) Kerr family. It may characterize an extended regular curvature/source profile, a nonlocal core, or another length, but that identification is open.

At fixed \(\chi\), the horizon angular velocity and Hawking temperature scale as \(m^{-1}\); they double when the mass halves. This gives a nontrivial dynamical scaling test for any proposed rotating extension. If instead dimensional \(J\) is held fixed, \(\chi\) changes by a factor four, and the family may leave the Kerr bound; that is a different comparison.

## 5. Where Frolov–Zelnikov enters

Frolov, Zelnikov and de Paula Netto solve linearized ghost-free gravitational equations for point sources and spherical null-shell collapse, using a nonlocal form factor and heat-kernel methods. Their work demonstrates regularization of selected linearized source fields and collapse profiles; it does not automatically provide the nonlinear rotating regular throat or the source profile in Rizzo's model.

A disciplined construction is:
- use Rizzo's exact static equations and source profile as the static boundary data;
- solve the corresponding Frolov–Zelnikov-type nonlocal response only after matching the form factor, sign convention and source;
- introduce rotation as a stationary axisymmetric perturbation, keeping all signed sectors;
- test whether the same action admits both static scales and a regular rotating branch.

Do not infer a traversable throat merely from a regularized linearized potential.

## 6. Green–Kubo: correct observable and regime

If the rotating solution has a stationary reference state and a well-defined throat/surface, define operational transfer currents \(I_Q\) (the actual conserved charge or explicitly defined polar observable) and \(I_J\) (angular momentum). Then a linear-response cross coefficient has the schematic equilibrium form
\[
L_{QJ}=\frac{1}{Vk_BT}\int_0^\infty
\langle\delta I_Q(t)\delta I_J(0)\rangle\,dt,
\]
with normalization adjusted to whether currents are integrated or densities.

For an evaporating black hole in an Unruh state this equilibrium formula cannot be assumed without modification: the state is nonequilibrium and one needs an appropriate nonequilibrium response/noise formalism. For a stationary thermal reference state, Onsager–Casimir constraints can be applied with the time-reversal parities of the actual observables.

Kirchhoff's discrete continuity equation on Q6,
\[
\dot q+Bj=0,
\]
constrains admissible edge currents. Green–Kubo then correlates those currents in time. This provides a possible discrete-to-continuum transport bridge, not a proof of charge exchange.

## 7. Exact missing input required from Rizzo

To complete the calculation without guessing, obtain:
1. the exact definitions of the two scalar-curvature moments entering \(\bar r\);
2. the integration measure (proper 3-volume, coordinate measure, or another weight);
3. the explicit static metric and curvature profile for both configurations;
4. the source stress-energy/current distributions and their boundary conditions;
5. the precise meaning and units of the reported mass \(m\).

With these data one can calculate the scaling of each moment, derive the fourth-moment contribution, and test whether the same field equations admit both configurations. Until then the result is CONDITIONAL, not PROVED.

## References

- V. P. Frolov, A. Zelnikov and T. de Paula Netto, “Spherical collapse of small masses in the ghost-free gravity”, JHEP 06 (2015) 107, arXiv:1504.00412, DOI: 10.1007/JHEP06(2015)107.
- V. P. Frolov and A. Zelnikov, “Head-on collision of ultrarelativistic particles in ghost-free theories of gravity”, Phys. Rev. D 93, 064048 (2016), DOI: 10.1103/PhysRevD.93.064048.
- V. P. Frolov and A. Zelnikov, “Bi-conformal symmetry and static Green functions in the Schwarzschild-Tangherlini spacetimes”, JHEP 04 (2015) 014, arXiv:1412.6719.
