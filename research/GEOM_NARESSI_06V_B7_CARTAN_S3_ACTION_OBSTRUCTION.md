# GEOM-NARESSI-06V — symmetry-group obstruction and exact next test for the B7 Cartan bridge

## Question

Can the Fano stabilizer representation from 06T/06U be identified with
the B7 Cartan coframe action already constructed in GEOM-NARESSI-38?

The answer from the currently published B7 lift is: **not yet**. This is
a group-action obstruction, not a dimension obstruction.

## What 06U requires

The Fano line stabilizer is
\[
G_L\cong S_4,\qquad G_L/V_4\cong S_3.
\]
On the two-dimensional summand W2, two generators must act as
\[
S=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix}
\quad (\mathbb F_2),
\]
with
\[
S^2=T^2=(ST)^3=I.
\]
Over the reals the corresponding standard S3 module has an element of
order three. That order-three action is essential: a single reflection
does not determine the S3 representation.

## What GEOM-NARESSI-38 actually supplies

The existing dossier
research/GEOM_NARESSI_38_B7_CARTAN_COFRAME_LIFT.md derives a stalkwise
lift of one proper half-turn of the heptagonal bipyramid. The map sends
the apices A↔B, vertices v_i↦v_(6−i), and upper/lower faces into one
another. The fibre maps are derived using:
- canonical incident-face frames at vertices;
- left-face frames at edges, with BGTD transport on reversed equatorial
  edges;
- oriented face frames on face stalks.

Its numerical audit transports a four-dimensional kernel and reports
an induced 4×4 matrix, tested for orthogonality and involution. Its
parameter-dependent law is
\[
S(\theta+\pi)S(\theta)=I,
\]
not a fixed-point assertion S(θ)^2=I.

Thus the currently explicit base symmetry is a half-turn, i.e. a
C2-action. The 4×4 kernel action is not, by itself, a specified
three-dimensional S3 action on the Cartan coframe.

## Exact obstruction

A representation of C2 has no element of order three. Therefore the
single GEOM-NARESSI-38 half-turn cannot alone certify the S3 action
required by 06U. In particular:
- a 2+2 eigenspace split of the 4D kernel is not the Fano 1+2 module;
- matching a two-dimensional eigenspace by dimension is insufficient;
- the parameter-dependent reverse-composition law is not a Coxeter
  presentation of S3.

This does **not** prove that no larger B7/BGTD symmetry or no S3 action
exists. It proves only that it is not supplied by the one half-turn
currently audited in 06R/06S/06T/06U/GEOM-NARESSI-38.

## Required next construction

To close the bridge, derive a second geometric coframe operation R from
the same B7 stalk frames and BGTD transport, not by fitting a matrix.
Then compute its induced action on the relevant invariant subspace and
test, exactly where possible,
\[
R^2=I,\qquad S^2=I,\qquad (SR)^3=I.
\]
Also verify that the invariant line is the transported defect/holonomy
direction and that the complementary plane is preserved.

If no such R exists in the actual B7 symmetry group, the correct result
is a no-go for this direct S3 identification; one must instead define
an enlarged incidence/transport group or use only the restriction of
the Fano representation to the subgroup genuinely acting on B7.

## Epistemic status

- **PROVED:** a single C2 generator cannot establish the S3 representation
  required by 06U.
- **SOURCE-VERIFIED:** the current GEOM-NARESSI-38 dossier supplies one
  parameter-dependent half-turn lift and a 4×4 kernel action, not an
  explicit pair of S3 generators on a Cartan 3-space.
- **OPEN:** existence and derivation of the second geometric generator;
  exact intertwiner to the B7 Cartan coframe; any subsequent
  Majorana/Spin^c/Q6 identification.

No CI result is claimed by this dossier. No merge is performed.
