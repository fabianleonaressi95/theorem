# T302 — Vesica trifase, Stachel–Jessen \(\varphi\), and Jitterbug panel matrices

**Status:** exact algebraic panel-angle certificate + exact finite phase/incidence bridge + numerical full-path frame audit. The measured phase-to-actuator calibration and full In2Infinity five-solid identity remain OPEN.

## 1. The angle \(\varphi\): silver section, not Tribonacci

For the eight moving equilateral panels in Stachel's \(M_O\) construction,
\[
\tan(\varphi/2)=\sqrt2,\quad
\sin^2(\varphi/2)=2/3,\quad
\cos^2(\varphi/2)=1/3.
\]
Therefore
\[
\boxed{\cos\varphi=(1-2)/(1+2)=-1/3},
\qquad \varphi=\arccos(-1/3)\simeq109.4712206345^\circ.
\]
The silver ratio is \(\delta_S=1+\sqrt2=1+\tan(\varphi/2)\).
Thus \(\sqrt2\), the silver section, and the fixed panel dihedral are directly related. The silver ratio is not the golden ratio \(\Phi=(1+\sqrt5)/2\).

**Terminology correction:** \(\varphi\) is Stachel's constant angle between adjacent moving triangular panels. It is not the dihedral angle of the completed Jessen orthogonal icosahedron, whose interior dihedrals are \(90^\circ/270^\circ\), with cosine zero. Jessen enters through the vertex locus \(t=1/3,2/3\), not by changing \(\varphi\).

## 2. The actual panel matrices

For every panel label \(\epsilon\in\{\pm1\}^3\), the existing Gray continuation supplies an ordered triangle and a right-handed frame
\[
R_\epsilon(s)=[e_{1,\epsilon}(s)\ e_{2,\epsilon}(s)\ n_\epsilon(s)]\in SO(3).
\]
For a pair of panels \(a,b\) sharing one Jitterbug joint, define
\[
U_{ab}(s)=R_a(s)^T R_b(s)\in SO(3).
\]
This is the relative orientation of the two panel coordinate frames. Its normal-normal entry is
\[
(U_{ab})_{33}=e_3^TU_{ab}e_3=n_a(s)\cdot n_b(s).
\]
The full audit computes \(R_\epsilon(s)\) for all eight panels and \(U_{ab}(s)\) for all twelve panel-contact edges, at every sampled point of the Gray pseudo-arclength path. It records all eight matrices and the six Vesica-cycle relative matrices at start, midpoint, and endpoint.

### Exact representative-contact certificate

For one representative contact, the two strut-orbit constraints reduce to
\[
Q_1(w)=2A(w)=1,\quad Q_2(w)=2B(w)=1,
\]
where
\[
A=x^2-xy-xz+y^2-yz+z^2,\quad
B=x^2+xy+xz+y^2-yz+z^2.
\]
The ordered raw panel normals are
\[
N_a=-A(1,1,1),\quad N_b=B(1,1,-1).
\]
Hence
\[
N_a\cdot N_b=-AB,\quad
\|N_a\|^2=3A^2,\quad \|N_b\|^2=3B^2.
\]
The constraints give \(A=B=1/2>0\), so
\[
\boxed{\frac{N_a\cdot N_b}{\|N_a\|\|N_b\|}=-\frac13.}
\]
The proper tetrahedral group acts transitively on the twelve cuboctahedral joints, and each joint is one panel-contact edge. The representative identity therefore transports to all twelve contacts. The independent numerical frame audit checks that the reconstructed \(U_{ab}(s)\) matrices retain this value along the complete sampled continuation.

This gives the matrix-level link:
\[
\boxed{(R_a^TR_b)_{33}=\cos\varphi=-\frac13.}
\]
No unique revolute hinge axis is inferred: the Jitterbug contacts in this model are point joints.

## 3. The Vesica's three phases and its six-state lift

For \(R>0\), let
\[
z_k=R e^{2\pi i k/3},\quad k=0,1,2.
\]
Then \(z_0+z_1+z_2=0\), and
\[
|z_j-z_k|=\sqrt3R\quad(j\ne k).
\]
This is exactly the common-chord length of two radius-\(R\) circles whose centres are separated by \(R\). Thus the Vesica chord and the three-phase equilateral orbit share the same exact metric scale.

The six-state cycle is
\[
1,\ -\omega^2,\ \omega,\ -1,\ \omega^2,\ -\omega,
\quad \omega=e^{2\pi i/3}.
\]
It maps to the six panel signs
\[
(++-),\ (+--),\ (+-+),\ (--+),\ (-++),\ (-+-).
\]
Consecutive states map to panels sharing a joint, and the antipodal map \(z\mapsto-z\) maps to \(\epsilon\mapsto-\epsilon\). The three positive phases \(1,\omega,\omega^2\) occupy every other vertex of the six-cycle; their selected panel labels are pairwise Hamming distance two. The other three states are their antipodes. The remaining two panels \((+++)\) and \((---)\) complete the eight-panel cube and are retained in the frame audit.

The \(120^\circ\) spatial phase rotation has a Spin(3) lift
\[
q=\frac12+\frac{\sqrt3}{2}\mathbf n,\quad \mathbf n^2=-1,
\quad q^3=-1,\quad q^6=1.
\]
This is the \(C_3\to C_6\) double-cover statement already audited in the triphase note. It is an algebraic spin lift; it does not by itself assign a physical spinor to a panel.

## 4. Where Jessen sits on the same panel family

Stachel's edge-division parameter has
\[
\ell(t)^2=3t^2-3t+1,\quad
\cos\tau(t)=\frac{2-3t}{2\ell(t)}.
\]
The Jessen vertex shape occurs at \(t=1/3\) and its reflected parameter at \(t=2/3\). Both have shape ratio
\[
\rho=\frac{\max(t,1-t)}{\min(t,1-t)}=2.
\]
Their transformation angles are different:
\[
t=1/3:\ \tau=\pi/6=30^\circ,\quad
t=2/3:\ \tau=\pi/2=90^\circ.
\]
Throughout this distinction, \(\varphi\) remains the fixed panel-to-panel angle. The completed Jessen solid's right/reflex-right face dihedrals are separate.

The golden-ratio regular-icosahedral landmarks \(t=\Phi^{-1},\Phi^{-2}\) belong to the same Coxeter–Stott shape-ratio family, at \(\rho=\Phi\). They are not the source of the silver ratio in \(\varphi\).

## 5. Angles that must not be collapsed into one

| Symbol / datum | Value | Geometric role |
|---|---:|---|
| \(\varphi\) | \(\arccos(-1/3)\approx109.4712^\circ\) | adjacent moving-panel normal angle |
| Vesica phase step | \(120^\circ\) | three-phase phasor rotation |
| \(\tau(1/3)\) | \(30^\circ\) | Stachel triangle rotation at Jessen vertex landmark |
| \(\tau(2/3)\) | \(90^\circ\) | reflected Jessen parameter landmark |
| Jessen completed-solid dihedral | \(90^\circ/270^\circ\) | completed 20-face solid, cosine zero |
| Gray VE–icosahedron \(\gamma_I\) | \(\approx22.23875609^\circ\) | Gray's global Jitterbug parameter |
| In2Infinity reported rotation | \(22.5^\circ\) | source datum; axis/panel/reference frame still unspecified |
| uniform snub-cube twist | \(\approx16.46756^\circ\) | separate Tribonacci-root formula; not used in this synthesis |

The Tribonacci constant appears only in the standard uniform snub-cube twist formula. It is not a parameter of the Stachel \(\varphi\), the silver ratio, the three-phase Vesica, or the Jessen vertex locus. The equation \(t=1+\sqrt2\) that appeared when testing whether the snub twist could equal \(22.5^\circ\) is the silver ratio; it is a forced-value contradiction in that unrelated comparison, not a derivation of the Jitterbug panel geometry.

## 6. Reproduction and epistemic ledger

    python scripts/audit_t302_vesica_triphase_jessen_panels.py --ds 0.02
    python -m unittest tests.test_t302_vesica_triphase_jessen_panels -v

- Stachel half-angle and cosine identity: **EXACT_ALGEBRAIC**.
- Representative panel-normal identity and tetrahedral transport: **EXACT_ALGEBRAIC + GROUP_ACTION**.
- Three-phase Vesica chord: **EXACT_EUCLIDEAN**.
- Six-state Vesica-to-six-panel cycle: **EXACT_COMBINATORIAL**.
- All eight Gray-path panel frames and relative matrices: **NUMERIC**, with CI residual.
- Jessen vertex-set similarity at \(t=1/3,2/3\): **EXACT_COORDINATE**.
- Measured two-circle phase-to-\(t\)/actuator calibration: **OPEN**.
- Physical hinge-axis connection at point contacts: **OPEN**.
- Full five-solid In2Infinity mechanism identity and \(22.5^\circ\) referent: **OPEN**.
