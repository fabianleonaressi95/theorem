# GEOM-NARESSI-38 — B7 Cartan coframe lift

## Mathematical question

GEOM-NARESSI-37 rejected the cellular half-turn when every stalk was assigned the identity map in its local \(\mathbb R^2\) coordinates. The missing point is that the stalk frames are not all the same: vertices use a canonical incident-face frame, edges use their left-face frame, and faces use their own oriented frame.

This dossier derives the fibre maps from those conventions and from the BGTD dual-star transport. No \(O(2)\) matrix is fitted to the desired answer.

## Construction

Let \(g\) be the proper half-turn
\[
(x,y,z)\mapsto (\cos(12\pi/7)x+\sin(12\pi/7)y,
\sin(12\pi/7)x-\cos(12\pi/7)y,-z),
\]
which sends \(A\leftrightarrow B\), \(v_i\mapsto v_{6-i}\), \(U_i\mapsto L_{5-i}\), and \(L_i\mapsto U_{5-i}\).

For a vertex stalk, carry its canonical reference face by \(g\), then transport inside the target vertex star to the target's canonical reference face. For an edge stalk, carry its left face by \(g\). On spokes this is the target left face; on equatorial edges it is the target right face, so apply the BGTD transport from target-right to target-left. Face stalks use the induced oriented face frame directly.

Thus the cochain lift is determined by the existing frame convention and the BGTD connection, not by an arbitrary fibre ansatz. The half-loop audit tests the family covariance, involution, orthogonality, Kato seam, and induced four-dimensional action.

## Epistemic status

All reported numerical checks are finite-dimensional numerical diagnostics. Even if the covariance and involution pass, a rank-two sector is not identified with the Majorana logical doublet until an independent exact intertwiner is constructed and verified.
