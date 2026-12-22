# T303b — Spin lift of the eight Jitterbug panel frames

**Purpose.** This extension tests the full oriented frames of all eight panels. It is intentionally separate from the six-normal Levi-Civita calculation in T302d and from the universal quaternion identities in T303.

## 1. Why normals are insufficient

The oriented panel normal is
\[
n_{(a,b,c)}=\frac{1}{\sqrt3}(-bc,-ac,-ab).
\]
It satisfies \(n_{(-a,-b,-c)}=n_{(a,b,c)}\). Thus the eight signed labels project to four normal directions, each with multiplicity two. But the full frame
\[
R_{(a,b,c)}=(e_1,e_2,n)\in SO(3)
\]
also records an in-plane axis. Complementary labels can have equal normals while their full frames differ. The spin audit must therefore use \(R\), not only \(n\).

## 2. A discrete spin lift around a panel cycle

Fix one Jitterbug configuration and an ordered cycle of panel labels
\[
\epsilon_0,\epsilon_1,\ldots,\epsilon_{m-1},\epsilon_m=\epsilon_0.
\]
For each edge define the relative rotation
\[
U_i=R_{\epsilon_i}^{T}R_{\epsilon_{i+1}}\in SO(3).
\]
The product telescopes:
\[
U_0U_1\cdots U_{m-1}=I.
\]
Choose the principal unit-quaternion lift \(\widetilde U_i\) of each edge (scalar part nonnegative, away from angle-\(\pi\) branch points). Then
\[
\widetilde U_0\widetilde U_1\cdots\widetilde U_{m-1}\in\{+1,-1\}.
\]
This central sign records whether this particular polygonal loop, built from principal shortest SO(3) edges, is contractible in SO(3). It is not the product of the original frames, and it is not automatically a physical spinor phase.

## 3. Eight-panel Gray cycles

The cube of sign triples has six undirected Hamilton cycles using only Hamming-distance-one edges. T303b enumerates all six, evaluates their full-frame relative rotations at five pseudo-arclength checkpoints, and records:
- the SO(3) telescoping residual;
- the central Spin(3) product and its sign;
- each edge angle and distance from the angle-\(\pi\) branch;
- complementary-label full-frame differences.

The CI audit finds the same central sign \(-1\) for all six cycles at all five sampled checkpoints. Every one of the eight relative-frame edge angles is numerically \(\phi=\arccos(-1/3)=109.4712206\ldots^\circ\), matching the T302 Stachel panel angle. Consequently, the scalar part of each principal edge quaternion is \(\cos(\phi/2)=1/\sqrt3\); the audit records the individual edge quaternions so the ordered product can be inspected. No edge is at the \(\pi\)-branch, so the principal lift is unambiguous for these eight-panel Gray cycles. This is a robust numerical result for the chosen discrete connection; an exact symbolic product certificate is still open.

The two four-panel parity classes behave differently: some of their cycle edges reach relative-frame angle \(180^\circ\). A shortest SO(3) geodesic at angle \(\pi\) has no unique axis, so any cycle containing such an edge has a branch-ambiguous principal Spin lift. The script withholds a canonical sign for those cycles, while retaining the principal sign for cycles with no \(\pi\)-edge. A continuous path or additional axis convention is required to resolve the ambiguous cases.

## 4. Two four-panel parity classes

The eight sign triples split into two four-element sets by \(\epsilon_1\epsilon_2\epsilon_3=\pm1\). These are geometrically natural tetrahedral parity classes. The audit evaluates all three undirected four-cycles within each class.

**Important:** these four-panel parity classes are not identified with the user's two seven-state Q6/Fano channels. That identification requires a separate map between panel labels and the two seven-point incidence structures. Until such a map and its equivariance are specified, the channel comparison remains open. Their cycle-dependent \(\pi\)-edge ambiguity is an additional obstruction to assigning a canonical channel spin sign.

## 5. Status of the angles and other couplings

No \(\pi/8\) increment is inserted. The frame-loop sign is a \(\mathbb Z_2\) invariant, not an angle of \(22.5^\circ\). It may constrain a later spin construction, but it does not by itself generate a per-panel twist.

Tribonacci remains separate. The earlier zero-intertwiner result applies to the specific constant linear representations tested; a nonlinear cocycle or extended representation remains possible but is not assumed here.

## 6. Reproduction

The audit imports the repository's existing Jitterbug panel frame field and uses NumPy:

    python -m unittest tests.test_t303b_eight_panel_spin_lift -v
    python scripts/audit_t303b_eight_panel_spin_lift.py

The frame field is sampled along Gray pseudo-arclength, not physical time.

## Epistemic labels

- **EXACT_TELESCOPING:** the SO(3) product around any closed frame-label cycle is the identity by cancellation.
- **EXACT_FOR_NON_PI_EDGE_ROTATIONS:** the principal quaternion lift of each individual edge, once the relative rotation is fixed.
- **NUMERICALLY_AUDITED:** all six eight-panel Gray cycles have Spin(3) sign \(-1\) at five path checkpoints, with every edge angle matching \(\arccos(-1/3)\) and no \(\pi\)-branch edge.
- **BRANCH-AMBIGUOUS:** a four-panel parity cycle containing a \(\pi\)-rotation edge has no canonical shortest-edge Spin lift; the audit records the ambiguous cycles separately.
- **OPEN:** physical spinor interpretation, identification of parity classes with Q6 left/right Fano channels, \(\pi/8\) actuator twist, and Tribonacci coupling.
