# Q6 balanced relative-boundary CSS code — v0.1

## Scope

This proposal replaces the asymmetric codimension-two boundary pair used in
the earlier relative-code experiment with a pair invariant under exchange of
the two three-coordinate factors.

Write Q6 = {0,1}^6 and split coordinates as
L=(x0,x1,x2), R=(x3,x4,x5). Select S={x0,x1,x3,x4}, i.e. two coordinates
from each factor, and define

- A0: all selected coordinates are 0; x2 and x5 are free.
- A1: all selected coordinates are 1; x2 and x5 are free.
- A=A0 union A1.

Each component is a 2-cube with four vertices, and the factor exchange
(x0,x1,x2) <-> (x3,x4,x5) preserves A (up to the ordering of selected
coordinates).

## Relative CSS construction

Use the relative cubical chain complex C_*(Q6,A; F2), with qubits on
relative 1-cells. The CSS check matrices are HX=d1 and HZ=d2^T. The
identity d1*d2=0 gives CSS commutation.

The relative homology long exact sequence gives
H1(Q6,A;F2) ~= ker(H0(A)->H0(Q6)) ~= F2, because Q6 is connected and
contractible while A has exactly two connected components. Thus k=1.

The proposed exact parameter set is [[184,1,4]]:
- n=184: 192 Q6 edges minus the 8 edges contained in the two boundary squares.
- rank(HX)=56 and rank(HZ)=127 are expected from the relative boundary matrices.
- dX=4: the two boundary components differ in all four selected coordinates.
- dZ=16: the logical-Z representative is an edge cut separating A0 from A1.
  A candidate cut of size 16 is obtained by taking, for each assignment of
  the two free coordinates, a minimum 4-edge cut in the selected Q4 fibre.
  The audit script computes the integral minimum cut directly.

## Symmetry and limitations

The pair A0,A1 is preserved by exchange of L and R, so this construction
does not select the 7_L or 7_R sector. It is a relative CSS code on edge
qubits; it is not an encoding isometry from the 64-dimensional vertex space
C[Q6] to the 184 physical edge qubits. No action of the earlier imbalance
operator D on this code space is asserted.

Distance 4 is an improvement over the previous [[128,1,2]] candidate, but
is not by itself a claim of a practical fault-tolerant memory.

## Epistemic status

- PROVED by the relative homology exact sequence: dim H1(Q6,A;F2)=1.
- EXACT_COMBINATORIAL: n=184 and dX=4 from the explicit cell/boundary definition.
- COMPUTATIONAL_CANDIDATE: ranks 56 and 127; dZ=16; these are encoded in the
  standard-library audit and regression tests but were not executed when
  this draft was prepared.
- OPEN: an explicit logical operator basis in the chosen CSS matrices; a
  vertex-space-to-edge-code encoding; higher-distance symmetric boundary
  families; physical realization and fault-tolerance analysis.

Do not treat this draft as a test-passing certificate until the script and
tests have actually been run in the repository CI.
