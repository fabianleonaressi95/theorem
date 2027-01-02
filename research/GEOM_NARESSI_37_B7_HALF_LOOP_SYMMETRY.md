# GEOM-NARESSI-37 — B7 geometric half-turn and rank-four Kato sector

## Question

Can the rank-four zero-mode bundle found in GEOM-NARESSI-36 carry a *geometrically induced* rank-two splitting, rather than choosing a two-plane by hand?

## Candidate geometric symmetry

Use the proper half-turn of the embedded heptagonal bipyramid
\[
(x,y,z)\longmapsto(x,-y,-z),
\]
which exchanges the apices A and B and sends \(v_i\mapsto v_{6-i}\). It preserves the Guadagnuolo Example 5.3 weight data because \(q_A=q_B\) and \(q_{v_i}=q_{v_{6-i}}\).

On oriented cells:
- vertices: \(A\leftrightarrow B\), \(v_i\mapsto v_{6-i}\);
- equatorial edges: \(e_i\mapsto-e_{5-i}\);
- spokes: \(a_i\mapsto b_{6-i}\), \(b_i\mapsto a_{6-i}\);
- faces: \(U_i\mapsto L_{5-i}\), \(L_i\mapsto U_{5-i}\).

The induced 88-dimensional cochain map acts trivially on local \(\mathbb R^2\) frame coordinates. This is a geometric candidate, not an assumed symmetry: the audit tests its exact involution/orthogonality and its covariance on the actual BGTD–Cartan operator family.

## Half-loop covariance and induced action

The deformation directions in GEOM-NARESSI-36 are both odd under this half-turn, while the BGTD base connection is expected to be invariant. The proposed relation is
\[
H(\vartheta+\pi)=S\,H(\vartheta)\,S^T.
\]
The audit tests this numerically at 193 points on the half-loop. It then transports the rank-four kernel from \(0\) to \(\pi\) by discrete Kato transport \(T_{0\to\pi}\), and compares it with the geometric half-turn \(S\).

The induced endomorphism of the initial kernel is
\[
A=T_{0\to\pi}^{-1}\,S\big|_{\ker H(0)},
\]
represented in the transported orthonormal frame. It is tested for orthogonality, involutivity, eigenvalues, and a possible \(2+2\) real eigenspace split.

## Epistemic boundary

- **EXACT_CERTIFICATE (cell action):** the listed signed permutation is intended to satisfy \(S^2=I\) and \(S^TS=I\); CI checks this.
- **NUMERIC:** covariance of the actual BGTD–Cartan family, transport, and induced \(4\times4\) matrix.
- **OPEN:** an exact representation-theoretic proof of covariance, convergence of the half-loop transport, and an independent intertwiner from any resulting rank-two eigenspace to the PR #2013 Majorana logical fibre.
- **Not claimed:** a Majorana gate, a braid, or a physical Berry phase.

The candidate is falsifiable: failure of the covariance test rejects this half-turn as a symmetry of the chosen B7 deformation loop.


## CI result and correction (2027-01-01)

The first run exposed an indexing defect in the cyclic edge/face action: the index \(5-i\) must be read modulo 7. After correcting that implementation, the signed cellular map satisfies \(S^2=I\) and \(S^TS=I\) exactly (floating residual 0).

The corrected numerical audit then rejects the *cell-only lift with identity action on each local \(\mathbb R^2\) fibre* as a symmetry of the supplied BGTD–Cartan operator family:

- maximum sampled covariance defect: \(118.98124710037341\);
- minimum adjacent Kato overlap singular value: \(0.9999985850169895\);
- endpoint symmetry-to-kernel projector residual: \(1.4343224957042529\);
- induced 4×4 matrix orthogonality error: \(1.4138107756813079\);
- induced matrix involution error: \(1.4138899657163275\).

Thus the signed cellular permutation is an **EXACT_CERTIFICATE**, but its trivial local-fibre lift is a **NUMERICALLY REJECTED** operator symmetry. No \(2+2\) eigenspace split is certified. The rank-four Kato transport itself remains as in GEOM-NARESSI-36; it does not imply that this half-turn preserves the kernel.

**Next mathematical task:** derive the induced action on the local Cartan coframe/fibre \(\mathbb R^2\), rather than inserting the identity by convention, and repeat the covariance test. Until that is done, the proposed B7-to-Majorana rank-two identification remains **OPEN**. This is a no-go for the present lift, not for every possible geometrically induced lift.
