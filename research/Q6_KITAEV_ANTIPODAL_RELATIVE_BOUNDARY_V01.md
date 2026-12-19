# Q6 antipodal relative-boundary CSS code (v0.1)

## Construction

Let the cubical complex be the standard six-cube Q6 and take the relative
subcomplex
\[
A=A_0\sqcup A_1,\qquad
A_0=\{(0,0,0,0,0,0)\},\quad
A_1=\{(1,1,1,1,1,1)\}.
\]
The pair is invariant under exchange of the two three-coordinate factors
\(T_L\leftrightarrow T_R\). It does not select an L or R branch.

Use the relative chain complex
\(C_*(Q_6,A;\mathbb F_2)\), with qubits on relative 1-cells.
The CSS check maps are
\[
H_X=\partial_1,\qquad H_Z=\partial_2^{\mathsf T}.
\]
CSS commutation follows from \(\partial_1\partial_2=0\).

## Exact finite chain data

Relative cell counts in degrees 0 through 6:
\[
(62,192,240,160,60,12,1).
\]
Ranks of the relative boundary maps \(\partial_k\), for k=1,...,6:
\[
(62,129,111,49,11,1).
\]
Therefore
\[
n=192,\quad \operatorname{rank}H_X=62,\quad
\operatorname{rank}H_Z=129,\quad k=192-62-129=1.
\]
The long exact sequence of the pair gives
\(H_1(Q_6,A;\mathbb F_2)\cong\widetilde H_0(A;\mathbb F_2)
\cong\mathbb F_2\), since Q6 is contractible and A has two components.

## Distances and CSS convention

With \(H_X=\partial_1\) and \(H_Z=\partial_2^{\mathsf T}\), a relative
path joining A0 to A1 represents a logical **Z** operator. Its length is
the Hamming distance between antipodes, hence \(d_Z=6\).

A relative edge cut separating A0 from A1 represents a logical **X**
operator. The edge connectivity of the six-cube is 6: the degree of either
endpoint gives a cut of size 6, and the six-cube is 6-edge-connected. The
audit independently computes the unit-capacity integral min-cut by
Edmonds-Karp. Thus \(d_X=6\).

The CSS parameters are
\[
\boxed{[[192,1,6]]}.
\]

## Symmetry and limitations

The boundary pair is fixed by the L/R exchange and by coordinate permutations
within each factor. It therefore preserves the factor-exchange symmetry, but
it is a chosen antipodal boundary condition, not a canonical structure derived
from Q6 without additional data.

This is a relative CSS code on 192 edge qubits. It is **not** an encoding
isometry from the 64-dimensional vertex space \(\mathbb C[Q_6]\) into those
192 qubits. No physical device, noise threshold, or fault-tolerant protocol is
specified.

## Epistemic status

- Relative homology and encoded dimension: **PROVED** by the pair's long exact
  sequence and the exact boundary-rank computation.
- Finite chain ranks and min-cut: **EXACT_CERTIFICATE** when the accompanying
  audit and regression workflow pass.
- Logical distances: **EXACT_CERTIFICATE** for this specified relative code.
- Map from \(\mathbb C[Q_6]\) to the edge-qubit code: **OPEN**.
- Physical implementation and fault tolerance: **OPEN**.

The committed script and tests are the executable specification. A passing
GitHub Actions run, not the presence of the files alone, is the verification
event.
