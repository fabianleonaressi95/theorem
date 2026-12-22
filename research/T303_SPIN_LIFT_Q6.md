# T303 — Spin lift, 720° periodicity, and Q6 binocular coupling

**Status:** initial algebraic audit; no physical spinor identification is claimed.

**Separation from T302.** T302 certifies moving-panel geometry and its normal-contact invariant. T303 studies the double cover of rotations. A geometric panel angle is not automatically a spinorial phase, and no panel-to-spin map is assumed.

## 1. The C3 rotation and its Spin(3) lift

For a fixed unit axis \(\mathbf n\), the unit quaternion
\[
q=\cos(\theta/2)+\mathbf n\sin(\theta/2)
\]
projects to the rotation of \(\mathbb R^3\) through angle \(\theta\).

At \(\theta=2\pi/3\), choose
\[
q=\frac12+\frac{\sqrt3}{2}\mathbf n.
\]
Then
\[
q^3=-1,\qquad q^6=+1.
\]
The projected SO(3) rotation has order three, while this chosen lift has order six. This is the algebraic content of the C3-to-C6 lift; it does not yet say that a physical Jitterbug panel carries this spinor.

## 2. The 720-degree periodicity

For a rotation about a fixed axis:
\[
\widetilde R(2\pi)=-1,\qquad
\widetilde R(4\pi)=+1.
\]
A spinor changes sign after one 360-degree turn and returns after 720 degrees. The audit implements this with unit quaternions and checks the central signs.

## 3. What \(\pi/8\) does—and does not—mean

An SO(3) increment of \(\pi/8=22.5^\circ\) lifts using quaternion half-angle \(\pi/16=11.25^\circ\). Therefore:
- eight SO(3) increments of \(\pi/8\) total \(\pi\), a half-turn;
- sixteen such increments total \(2\pi\), whose Spin(3) lift is \(-1\);
- thirty-two such increments total \(4\pi\), whose Spin(3) lift is \(+1\).

Thus eight panel labels alone do **not** justify assigning one \(\pi/8\) rotation to each panel and calling the result a full spinor cycle. That assignment requires an independently defined ordered transport and a demonstrated action on the spin bundle.

## 4. The 3–2–8–24 bookkeeping hypothesis

The proposed counts are retained as a research hypothesis:
- 3: Vesica/C3 phase labels;
- 2: the two sheets or left/right channels;
- 8: the eight signed panel labels;
- 24: the product \(3\times8\), pending a precise object on which this count acts.

At this stage, \(24=3\cdot8\) is arithmetic bookkeeping, **not** a proved incidence count, group order, spin representation dimension, or physical multiplicity. The two Q6 channels remain distinct; a coupling operator or exchange symmetry must be specified before identifying their spin actions.

## 5. Open interfaces

| Interface | Status | What would close it |
|---|---|---|
| C3 rotation → Spin(3) lift | **PROVED algebraically** | Unit-quaternion multiplication |
| 2π → −1, 4π → +1 | **PROVED algebraically** | Double-cover computation |
| \(\pi/8\) increment → eight-panel transport | **OPEN** | Ordered frame/connection and its spin lift |
| Tribonacci phase → spin representation | **OPEN** | Explicit representation or equivariant cocycle |
| Q6 left/right channels → spinor coupling | **OPEN** | Defined actions on both channels and an intertwiner |
| 3–2–8–24 interpretation | **CONJECTURAL** | A canonical set/action with a verified 24-element count |

The earlier obstruction to a nonzero constant linear intertwiner between the specific Tribonacci companion representation and the six-cycle representation is local to those representations. It does not exclude nonlinear cocycles or a larger extension, but T303 does not assert such a coupling.

## 6. Reproducible audit

Run the following from the repository root:

    python -m unittest tests.test_t303_spin_lift_q6 -v
    python scripts/audit_t303_spin_lift_q6.py

The script uses only the Python standard library. Its PASS result certifies the stated quaternion identities and bookkeeping checks, not a physical spin model.

## Epistemic boundary

- **PROVED (algebraic):** the displayed quaternion lift has \(q^3=-1\), \(q^6=1\); a 2π rotation lifts to −1 and a 4π rotation to +1.
- **NUMERIC (implementation audit):** floating-point checks of those identities.
- **OPEN:** identification of this lift with the physical Jitterbug mechanism, the eight Q6 panel frames, the Tribonacci twist, or a binocular spin coupling.
