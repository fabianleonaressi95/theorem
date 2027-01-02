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


## Incidence-resolved rerun (2027-01-02, commit b26b149b3218adc39f5d9d7f3749ff3107825069)

The corrected audit script now executes and its regression test passes in GitHub Actions (run 53298641930; 1 test passed). This is a **software PASS**, not a geometric-lift PASS. The numerical output sharpens the diagnosis:

- BGTD connection half-turn angle residual: \(4.44\times10^{-16}\).
- Orthogonality of local coframe blocks: \(3.83\times10^{-15}\).
- Full operator covariance: \(66.9445658141\); reverse composition: \(4.3132709107\).
- Degree blocks: \(R_{01}=R_{10}=47.3369564507\), \(R_{12}=R_{21}=3.1113051811\); diagonal and non-adjacent blocks vanish in this audit.
- Incidence-resolved \(D_0\) defect: Frobenius norm \(46.5725795129\). The largest individual endpoint incidence is \((e_2,v_3)\), residual \(21.2184873160\); the next is \((b_3,v_3)\), residual \(5.7868601771\). Other listed endpoint incidences are at or below \(1.9289533924\).
- \(D_1\) Cartan defect: \(3.1113051811\), led by faces \(L_3,U_3,L_2,U_2\) (each about \(1.06814\)). Cartan torsion covariance defect: \(0.2028975097\).

The concentration at the fixed equatorial vertex \(v_3\) is a strong diagnostic clue, not yet a proof of the cause. The current implementation chooses a canonical reference face by first-match ordering (ref_face) and then chooses a BFS path in the target vertex star (transport_star). Under the half-turn, these choices need not be paired as inverse paths. Since the BGTD connection is curved, changing the star path can change the induced fibre map. The next mathematical test should compare the source and reflected target star paths incidence-by-incidence, especially at \(v_3\), and determine whether an equivariant path/gauge choice exists while preserving one well-defined stalk map at each vertex. Do not repair this by fitting arbitrary O(2) matrices.

**Current status:** connection-angle covariance NUMERIC; local coframe orthogonality NUMERIC; candidate stalk intertwiner FAILED; a geometric Majorana lift remains OPEN.


## Fixed-vertex path-symmetry obstruction (2027-01-02; code awaiting CI)

At the half-turn-fixed equatorial vertex \(v_3\), the canonical reference face is \(U_2\), while its image under the half-turn is \(L_3\). The dual face-adjacency graph inside the star of \(v_3\) is the four-cycle
\[
U_2-U_3-L_3-L_2-U_2.
\]
There are exactly two shortest paths from \(L_3\) to \(U_2\):
\[
P_1=(L_3,L_2,U_2),\qquad P_2=(L_3,U_3,U_2).
\]
The face involution is \(U_i\leftrightarrow L_{5-i}\). Applying the involution to a path and reversing its order exchanges \(P_1\) and \(P_2\). Hence **neither shortest path is fixed by reflection followed by reversal**. More strongly, the involution has no fixed face in this four-cycle and no invariant star edge (it exchanges opposite vertices). If a finite walk were fixed by reflection followed by reversal, an even-length walk would have a fixed middle face, while an odd-length walk would have a middle edge invariant under the involution. Both are impossible. Thus there is an exact finite combinatorial obstruction to *any* reflection-equivariant walk in this vertex star, not just to a shortest path. This rules out a path-selection cure at \(v_3\) for the present face involution. It does **not** rule out a gauge-covariant fibre map defined without an invariant path, nor a groupoid/local-system construction.

The audit code now enumerates shortest paths and records this obstruction rather than silently treating a BFS tie-break as geometric. For the other vertex orbits it pairs paths by the reflection-reversal rule. At \(v_3\), it retains a deterministic representative only to keep the existing candidate lift executable; the lift is still not claimed equivariant there. Regression assertions check the two paths, their exchange, and the midpoint obstruction (no fixed faces and no invariant star edges). The commits containing this diagnostic are 8d80eee, fafd39e, and c3f4dd4; a fresh GitHub Actions run for the latest commit has not yet been returned, so this code-level certificate remains **pending CI**.

**Mathematical consequence:** the dominant \(D_0\) defect at \((e_2,v_3)\) is now linked to a precise ambiguity in the canonical shortest-path prescription. The next step is not to search for a longer reflection-symmetric path (the midpoint obstruction rules those out). It is to construct the fibre map at the level of the path groupoid: compare the two reflected paths and include their curvature holonomy as an explicit transition/gauge datum. Then test whether this groupoid-level map descends to a well-defined stalk map and restores the incidence intertwiner. If it does not descend, the correct geometric object is a path groupoid/local system rather than one path-selected map per stalk.
