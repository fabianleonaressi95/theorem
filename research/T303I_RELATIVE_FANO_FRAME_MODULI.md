# T303i — Relative moduli of two independently framed Fano planes

## Purpose

T303f–T303h establish the abstract product action
\[
G_L\times G_R=GL(3,2)_L\times GL(3,2)_R
\]
on two tagged Fano coordinate spaces and on
\(Q_6=\mathbb F_2^3\times\mathbb F_2^3\). The shared Jitterbug normal quotient, however, identifies the two Fano point sets pointwise and therefore has diagonal stabilizer.

T303i makes the missing datum explicit: a *relative frame identification* between the two copies.

## Relative-frame action

Let \(M\in GL(3,2)\) encode an isomorphism from the left Fano coordinates to the right Fano coordinates. The product group acts by
\[
(g_L,g_R)\cdot M=g_R M g_L^{-1}.
\]

The orbit of the identity identification is all of \(GL(3,2)\), hence contains 168 relative identifications. The stabilizer of \(M=I\) is
\[
\{(g,g):g\in GL(3,2)\},
\]
the diagonal subgroup of order 168. More generally, the stabilizer of any \(M\) is the conjugate graph
\[
\{(g_L,g_R):g_R=M g_L M^{-1}\},
\]
also of order 168. Orbit–stabilizer gives \(28224/168=168\).

Thus there is no contradiction: a fixed shared normal matching reduces the product to a diagonal subgroup, while allowing the relative matching to vary restores a transitive orbit of 168 alignments.

## Geometric interpretation and limitation

This identifies the precise extra variable that a geometric extension would need: a second independently varying Fano frame, or an equivalent relative-frame datum. The calculation does **not** show that the existing Jitterbug panel-frame field supplies this variable, nor that all 168 alignments are connected by a continuous path in its configuration space. The 168-element orbit is finite algebra, not a physical motion or spin result.

The result also does not identify the two parity tetrahedra with two independent Fano planes automatically. The two copies here are explicitly tagged coordinate copies, as in T303g–T303h.

## Epistemic status

- **EXACT_FINITE_CERTIFICATE:** product action on the 168 relative frame identifications.
- **EXACT_FINITE_CERTIFICATE:** diagonal stabilizer of a fixed matching, and conjugate-diagonal stabilizers for all matchings.
- **EXACT_FINITE_CERTIFICATE:** orbit–stabilizer count \(28224/168=168\).
- **OPEN:** realization of the relative-frame variable by the continuous Jitterbug geometry.
- **OPEN:** physical spin/dynamical interpretation.

## Reproduction

\`\`\`bash
python -m unittest tests.test_t303i_relative_fano_frame_moduli -v
python scripts/audit_t303i_relative_fano_frame_moduli.py
\`\`\`
