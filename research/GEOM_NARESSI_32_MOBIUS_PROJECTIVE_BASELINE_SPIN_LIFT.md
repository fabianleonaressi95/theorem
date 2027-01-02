# GEOM-NARESSI-32 — Möbius projective baseline and the Spin lift

## 1. Main result

The GEOM-NARESSI-31 no-go applies to a **closed oriented lift** of the baseline, \(u(1)=u(0)\). It does not apply to a closed director loop, for which the oriented lift ends at the antipode:
\[
[u(1)]=[u(0)]\in\mathbb{RP}^2,\qquad u(1)=-u(0).
\]
This is the generator of \(\pi_1(\mathbb{RP}^2)=\mathbb Z_2\), and its restriction to a projective line is the Möbius loop.

For the BB-31 compensator frame
\[
C(u)=\big((u,0),(0,-Mu)\big),
\]
one has the exact transition
\[
\boxed{C(-u)=-C(u).}
\]
The local projected connection remains zero along a unit lift, but the endpoint frame transition is \(-I_2\). Thus the projective loop has vector-plane holonomy
\[
\boxed{\operatorname{Hol}_{\mathcal C}=-I_2=R(\pi).}
\]
This supplies the missing \(\pi\) without adding a channel-mixing block \(K\).

## 2. Bundle interpretation

Let \(L\to\mathbb{RP}^2\) be the tautological real line bundle. The BB-31 compensator plane is naturally
\[
\mathcal C\simeq L\oplus L,
\]
where the second copy is identified with the first through the fixed orthogonal map \(-M\). On the double cover \(S^2\to\mathbb{RP}^2\), the deck transformation \(u\mapsto-u\) acts on the adapted frame by \(-I_2\).

Since \(\det(-I_2)=+1\), this rank-two plane bundle is orientable; its holonomy around the generator is the half-turn \(R(\pi)\). The underlying real line \(L\), by contrast, has Möbius holonomy \(-1\). These are related but not identical statements.

The local connection calculation of GEOM-NARESSI-31 is unchanged:
\[
\mathcal A_{\mathcal C}=C^T dC=(u^Tdu)I_2=0
\]
for a unit path, in the chosen lifted frame. The nontrivial holonomy is in the deck/transition identification at the end of the projective loop. There is no contradiction with the trivial holonomy for paths whose oriented lift closes.

## 3. Spin lift

Use the Clifford convention \((\gamma_3\gamma_4)^2=-I\). A rotation through angle \(\theta\) in the \(3\)-\(4\) plane lifts as
\[
S(\theta)=\exp\!\left(\frac{\theta}{2}\gamma_3\gamma_4\right).
\]
At the Möbius half-turn \(\theta=\pi\),
\[
\boxed{S(\pi)=\gamma_3\gamma_4,\qquad S(\pi)^2=-I.}
\]
In the fixed PR #2013 Jordan–Wigner convention and logical basis \((|010\rangle,|001\rangle)\),
\[
\boxed{\left.S(\pi)\right|_{\mathcal H_{\rm log}}=iZ_M.}
\]
The other Spin lift differs by the central sign \(-1\), so the lift sign must be fixed by a continuous lift/path convention or a specified spin structure. The projective logical action is \(Z_M\).

## 4. What is now established and what is not

- **EXACT_CERTIFICATE:** \(C(-u)=-C(u)\); the compensator plane is \(L\oplus L\); the projective generator has transition/plane holonomy \(-I_2\); the Spin lift of the half-turn is \(\pm\gamma_3\gamma_4\); in the PR #2013 convention the chosen lift restricts to \(iZ_M\).
- **PROVED:** the GEOM-NARESSI-31 local-connection no-go for closed oriented lifts does not rule out projective director loops. The Möbius sign is a bundle transition, not a nonzero local connection coefficient.
- **CONDITIONAL:** identifying the deck transformation of the binocular plane with the physical Majorana Spin action requires a specified Spin structure/lift and an intertwiner from the compensator plane to the \((\gamma_3,\gamma_4)\)-plane.
- **OPEN:** deriving that intertwiner from BB-31/BBGN/Q6; identifying the physical spectator reflection with the active logical \(X_M\); proving a device-level Berry transport, gap, parity protection, or Majorana braid.

## 5. Relation to GEOM-NARESSI-29

GEOM-NARESSI-29's punctured cylinder carries a chosen generator holonomy \(iZ_M\). GEOM-NARESSI-32 identifies a natural source for the required half-turn: the nontrivial projective baseline loop of the BB-31 compensator plane. This is a geometric candidate for deriving the same holonomy, not yet a proof that the cylinder loop and projective-baseline loop are the same base loop. The map between their fundamental-group generators and the corresponding bundle fibres remains to be constructed.

## 6. Exact elementary model

On the projective line choose the lift
\[
u(s)=(\cos\pi s,\sin\pi s,0),\qquad 0\le s\le1.
\]
Then \(|u|=1\), \(u(1)=-u(0)\), and \(u^T\dot u=0\). Thus the local connection is identically zero, while
\[
C(u(1))=-C(u(0)).
\]
The induced deck transition is \(-I_2\), a rotation by \(\pi\), whose Spin lift is \(\gamma_3\gamma_4\). This exact path separates the local connection from the global Möbius transition.
