# Q6 projected face flux coupled to Aquarius AC circuits

**Status:** finite-dimensional, parameterized geometry-to-AC integration with dedicated regression tests. This is an algebraic loop-basis coupling, not a physical coil reconstruction.

## 1. Shared incidence convention

The implementation imports the existing Aquarius cubical complex from `audits/aquarius_q6_em_bridge.py`. In that module, `D0` is the edge-by-vertex coboundary and `D1` is the face-by-edge oriented boundary matrix. The AC solver uses a selected face-boundary matrix
\[
C=D_1[F,:]^T\in\mathbb R^{192\times m},
\]
so that loop currents map to edge currents as \(i_e=C I\), and KCL follows from \(D_0^T C=0\).

The new integration module checks that the ordering and orientation of the 240 projected faces agree with the existing Aquarius face list before combining any flux vector with \(D_1\). This avoids silently mixing edge or face conventions.

## 2. Why 129 loops, not 240

The Q6 graph has 192 edges and 64 vertices and is connected, hence its cycle-space dimension is
\[
\dim Z_1=192-64+1=129.
\]
The 240 square-face boundaries span this cycle space, but they are not independent. An exact rational row-reduction selects a deterministic independent subset of 129 face boundaries. The remaining 111 face boundaries are redundant as graph cycles. The complete 240-component projected flux vector is retained; the 129 selected components provide coordinates for the chosen loop basis.

## 3. Geometry-to-circuit calculation

For an explicit projection \(P:\mathbb R^6\to\mathbb R^3\), physical scale \(s\), and uniform magnetic phasor \(\widehat{\mathbf B}\), each oriented face has area vector
\[
\mathbf A_f=s^2(P_i\times P_j),
\qquad
\widehat\Phi_f=N_f\mathbf A_f\cdot\widehat{\mathbf B}.
\]
The selected flux linkages enter the already-existing Aquarius solver:
\[
\left[C^T(R+i\omega L)C\right]I
=-i\omega\widehat\Phi.
\]
The solver returns loop and edge currents, induced EMF, KCL/KVL residuals, reciprocity, and average Joule power balance.

## 4. What this does and does not establish

Established by construction and finite regression: shared face ordering/orientation; exact rational rank 129 for the selected face-boundary basis; geometry-derived uniform-field flux phasors; and their numerical propagation through the existing RL/Kirchhoff solver.

Not established: a unique Q6-to-physical-space embedding, an actual winding layout, which of the abstract face loops correspond to hardware, measured resistance/inductance/field calibration, finite-field gradients, skin effect, capacitance, or a new electromagnetic force law. The 111 redundant face boundaries are not 111 additional independent circuit degrees of freedom.
