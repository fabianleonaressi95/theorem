# GEOM-NARESSI-38 — B7 Cartan coframe lift

## Mathematical question

GEOM-NARESSI-37 rejected the cellular half-turn when every stalk was assigned the identity map in its local \(\mathbb R^2\) coordinates. The missing point is that the stalk frames are not all the same: vertices use a canonical incident-face frame, edges use their left-face frame, and faces use their own oriented frame.

This dossier derives the fibre maps directly from the embedded Cartan coframes and the ambient proper half-turn. No \(O(2)\) matrix is fitted to the desired answer.

## Construction

Let \(g\) be the proper half-turn
\[
(x,y,z)\mapsto (\cos(12\pi/7)x+\sin(12\pi/7)y,
\sin(12\pi/7)x-\cos(12\pi/7)y,-z),
\]
which sends \(A\leftrightarrow B\), \(v_i\mapsto v_{6-i}\), \(U_i\mapsto L_{5-i}\), and \(L_i\mapsto U_{5-i}\).

For any source and target coframes (F_s,F_t), the coordinate map induced by the spatial half-turn (g) is
[
Q_{tleftarrow s}=F_t^{mathsf T},R,F_s,
]
where (Rin SO(3)) is the explicit half-turn matrix. This construction is applied separately to the canonical vertex reference-face frames, edge left-face frames, and oriented face frames. It incorporates the necessary frame change when an equatorial edge's carried left face becomes the target right face, without choosing a path through a curved dual-star connection.

The half-loop audit tests family covariance, orthogonality, Kato seam, and the correct parameter-dependent inverse law. The spatial coframe map itself is independent of the twist parameter; the family covariance is tested against the parameter-dependent operator. The required involution law is therefore S(theta+pi) S(theta)=I, not S(theta)^2=I at a fixed theta. The audit composes the forward lift built from alpha(theta+pi) with the reverse lift built from alpha(theta).

## Epistemic status

All reported numerical checks are finite-dimensional numerical diagnostics. Even if the covariance and involution pass, a rank-two sector is not identified with the Majorana logical doublet until an independent exact intertwiner is constructed and verified.


## GEOM-NARESSI-38 numerical outcome (2027-01-02)

The frame-aware transformation law for the **BGTD dual-edge connection itself** is verified on all 21 dual edges under the proper B7 half-turn. The maximum wrapped angle residual is
\[
4.440892098500626\times 10^{-16},
\]
consistent with floating-point roundoff. Thus the connection-angle assignment is half-turn covariant after including the induced face-coframe phases.

This does **not** make the current 88-dimensional stalk lift an operator intertwiner. The CI run on commit `66fa37331881b965198f98e4379a989514225261` gives:
- block orthogonality error: \(3.83\times10^{-15}\);
- reverse-composition error: \(4.3132709107\);
- operator covariance Frobenius error: \(66.9445658141\);
- endpoint kernel seam residual: \(1.4092514033\);
- induced 4D involution error: \(1.4035795184\).

The revised regression test **passes by certifying this distinction**: the coframe blocks are orthogonal and the present candidate demonstrably fails the stronger intertwining/half-loop conditions. It is not a PASS for a geometric Majorana lift. The exact connection-angle covariance is a positive result; the stalk-level operator lift remains OPEN. The residual may be caused by the way canonical vertex reference faces and BGTD star paths are assembled in build_coframe_lift; the next audit must isolate the C0, C1 and C2 block intertwining defects separately before proposing another lift.
