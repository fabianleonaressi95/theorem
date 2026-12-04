# Explicit Q6 graph windings and coil-level Aquarius coupling

**Status:** parameterized topology layer; candidate/conditional physical interpretation.

A winding is supplied as an ordered closed path of Q6 vertex indices. The implementation builds the signed winding-current operator \(W\in\mathbb Z^{n_c\times192}\), verifying graph adjacency, distinct vertices, independent coils, and exact discrete KCL:
\[
D_0^T W^T=0.
\]
For each cycle it computes a spanning face 2-chain \(S_c\) satisfying \(D_1^T S_c=W_c\). A minimum-norm real solution is used and its boundary residual checked; integer coefficients and a unique physical surface are not asserted.

With projected straight-edge geometry and explicit wire radius \(a\), resistivity \(\rho\), and scale, the edge operators \(R,L\) come from the geometric model. The coil-level operators and flux are
\[
R_c=W R W^T,\quad L_c=W L W^T,\quad \Phi_c=S\Phi_f,
\]
and
\[
(R_c+i\omega L_c)I_c=-i\omega\Phi_c.
\]
An explicit integer turns multiplicity scales both the current operator and linked external flux consistently.

This is an explicit graph-winding topology input, not a hardware winding design. Paths live on Q6 graph edges represented as straight projected segments. Physical embedding, routing for crossings, return paths, joints, conductor cross-section/material response, and experimental calibration remain open. No new force law is proposed.
