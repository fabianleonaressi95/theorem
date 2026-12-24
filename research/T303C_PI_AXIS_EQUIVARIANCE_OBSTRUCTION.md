# T303c — Exact obstruction to a canonical axis orientation at a half-turn

## Result

A rotation by exactly \(\pi\) determines an **unoriented axis line**. It does not determine one of the two unit vectors on that line. This is not merely numerical instability: there is an exact symmetry obstruction to choosing the sign in an \(SO(3)\)-equivariant way from the rotation matrix alone.

Take
\[
U=\operatorname{diag}(-1,-1,1),
\qquad
G=\operatorname{diag}(1,-1,-1).
\]
Both are half-turns. They commute, so
\[
GUG^T=U,
\]
but \(G e_3=-e_3\). If an equivariant rule selected an oriented axis \(n(U)\), then the stabilizer identity would force
\[
n(U)=n(GUG^T)=G n(U)=-n(U),
\]
a contradiction.

The canonical object is the axis projector
\[
P=\frac{I+U}{2}=nn^T,
\]
which is unchanged by \(n\mapsto -n\). The line is exact; its orientation is not.

## Consequence for T303b

The four-label parity cycles contain relative-frame half-turns. A continuous lift along a parameter interval can transport an initially chosen orientation of each axis line, provided the line varies continuously. But the two initial choices remain opposite. Continuity alone does not create a canonical initial sign.

To fix the sign one must add and document extra structure, for example:
- a reference orientation at a non-branch configuration connected by a specified path;
- an oriented tangent/velocity datum that is non-orthogonal to the axis, with a rule for handling zeros;
- an independently defined equivariant frame or endpoint constraint.

The current T303b data do not yet specify such a structure. Therefore this result does **not** assign a Spin sign to the four-cycles and does not identify the parity classes with the Q6 left/right Fano channels.

## Exact audit

The accompanying script uses integer matrices only. It checks the stabilizer witness, the half-turn identities, and the rank-one axis projector (represented as \(I+U=2nn^T\)). No floating-point tolerance is involved.

Run:

    python -m unittest tests.test_t303c_pi_axis_equivariance_obstruction -v
    python scripts/audit_t303c_pi_axis_equivariance_obstruction.py

## Epistemic status

- **EXACT:** stabilizer obstruction to an \(SO(3)\)-equivariant oriented-axis selector depending only on a half-turn matrix.
- **EXACT:** the unoriented axis line/projector.
- **IMPOSSIBLE:** canonical oriented axis from the half-turn matrix alone.
- **OPEN:** a path- or frame-enriched orientation convention for the actual Jitterbug four-cycles.
- **OPEN:** their Spin signs, their relation to Q6 Fano channels, and any physical spinor interpretation.
