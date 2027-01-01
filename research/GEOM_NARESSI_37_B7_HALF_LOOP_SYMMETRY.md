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
