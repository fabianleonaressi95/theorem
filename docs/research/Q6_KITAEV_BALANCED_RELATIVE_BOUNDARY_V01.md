# Q6 balanced relative-boundary CSS code — v0.1 (logical-label correction)

## Scope

This document corrects the logical-operator labels for the balanced
four-coordinate relative boundary pair. The underlying code, cell counts,
boundary ranks, and total distance are unchanged.

Write \(Q_6=\{0,1\}^6\), split coordinates as
\(L=(x_0,x_1,x_2)\), \(R=(x_3,x_4,x_5)\). Select
\(S=\{x_0,x_1,x_3,x_4\}\) and define A0/A1 by fixing all selected
coordinates to 0/1 respectively; x2 and x5 are free.

## Relative CSS convention

Use the relative cubical chain complex \(C_*(Q_6,A;\mathbb F_2)\), with
qubits on relative 1-cells and check matrices
\[
H_X=\partial_1,\qquad H_Z=\partial_2^{\mathsf T}.
\]
The identity \(\partial_1\partial_2=0\) gives CSS commutation.

Under this convention, logical-Z representatives are relative 1-cycles,
so a shortest path joining A0 to A1 has
\[
d_Z=4.
\]
Logical-X representatives are relative 1-cocycles, represented here by
edge cuts separating A0 from A1. The exact minimum cut has
\[
d_X=16.
\]

The relative homology long exact sequence gives
\(H_1(Q_6,A;\mathbb F_2)\cong\mathbb F_2\), so \(k=1\).
The unchanged CSS parameters are
\[
\boxed{[[184,1,4]]}.
\]

The exact chain data remain:
- \(n=184\);
- \(\operatorname{rank}H_X=56\);
- \(\operatorname{rank}H_Z=127\);
- \(k=1\);
- \(d_X=16\) (cut), \(d_Z=4\) (path).

## Symmetry and limitations

The pair A0,A1 is preserved by exchange of L and R, so this construction
does not select the \(7_L\) or \(7_R\) sector. It is a relative CSS code on
edge qubits; it is not an encoding isometry from the 64-dimensional vertex
space \(\mathbb C[Q_6]\) to the 184 physical edge qubits. No action of the
imbalance operator D on this code space is asserted.

Distance 4 is not by itself a claim of a practical fault-tolerant memory.

## Epistemic status

- **PROVED:** \(\dim H_1(Q_6,A;\mathbb F_2)=1\) by the relative homology exact sequence.
- **EXACT_CERTIFICATE:** \(n=184\), boundary ranks 56 and 127, and minimum cut 16, subject to the corrected audit run.
- **PROVED:** \(d_Z=4\) from the selected-coordinate Hamming separation.
- **OPEN:** an encoding isometry from \(\mathbb C[Q_6]\), physical realization, and fault-tolerance analysis.

This is a label correction, not a change to the underlying code or its
minimum distance.
