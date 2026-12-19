# Q6 PSU--Anti-Twin connection intertwiner audit

## Purpose

This audit constructs the antipodal action on the finite cubical complex
\(Q_6=(\mathbb Z_2)^6\), then tests a concrete integer-valued edge
connection against the proposed PSU--Anti-Twin exchange law.

It is a finite combinatorial certificate. It is **not** a derivation of a
physical gauge field, a wormhole metric, or an Einstein solution.

## Canonical orientations

Vertices are integers \(0,\ldots,63\). An edge in direction \(i\) is
canonically oriented from \(v\) to \(v\oplus 2^i\) when bit \(i\) of
\(v\) is zero. There are 64 vertices, 192 edges and 240 square faces.

The antipode is \(A(v)=63-v\). It maps vertices to vertices, but reverses
the canonical orientation of every edge. Thus its edge action \(P_1\) is a
**signed** permutation. It reverses both coordinate directions of each
square, so its square-face action \(P_2\) preserves the 2D orientation.

The exact chain identities tested are

\[
P_0D_0=D_0P_1,\qquad P_1D_1^T=D_1^TP_2,
\]

together with \(P_k^2=I\) for \(k=0,1,2\).

## Concrete candidate connection

The tested one-cochain is

\[
a_-(v,i)=
\begin{cases}
(-1)^{v_1+v_2},&i=0,\\
0,&i\ne0.
\end{cases}
\]

The plus-sheet representative is set to the same coefficient array,
\(a_+=a_-\), and the gauge parameter is fixed to \(\chi=0\).
The pullback is computed as \(A^*a=P_1^Ta\). The exact test is

\[
a_+ + A^*a_-=0.
\]

This is a test of one explicit candidate, not a universal result for
arbitrary PSU connections.

## Important curvature sign correction

The proposed connection law is

\[
a_+=-A^*a_-+d\chi.
\]

Taking the discrete exterior derivative and using \(d^2=0\) gives

\[
\boxed{F_+=-A^*F_-},\qquad F=da.
\]

Therefore the earlier unsigned curvature relation
\(F_+=A^*F_-\) is not compatible with the stated connection law in
general. The script explicitly checks the **minus** sign.

For this candidate, the pullback of the curvature is odd under the
antipodal action, so the connection and curvature laws are simultaneously
satisfied in the zero-gauge representative.

## Reproduction

Run:

\`\`\`bash
python scripts/audits/q6_psu_antitwin_connection_audit.py
pytest -q tests/test_q6_psu_antitwin_connection_audit.py
\`\`\`

The script writes
\`docs/research/Q6_PSU_ANTITWIN_CONNECTION_AUDIT.json\`.

## Epistemic status

- **EXACT_FINITE_INTEGER_CERTIFICATE**: chain maps, signed antipodal
  involutions, and the stated candidate connection/curvature identities,
  once the script and tests execute successfully.
- **OPEN**: physical derivation of the connection from PSU dynamics,
  identification of the discrete connection with a spacetime connection,
  metric compatibility of the internal bundle, and Einstein field equations.
