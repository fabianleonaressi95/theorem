# T316 — GL(3,2) extension obstruction for the seven Q6 sign copies

**Status:** EXACT_FINITE_GROUP_OBSTRUCTION.

## 1. The six Q6 axes sit inside the seven-point Fano action

The Q6 six coordinate axes are labelled by the six 2-subsets of {0,1,2,3}. The natural action of GL(3,2) on the seven nonzero vectors of F_2^3 is transitive. The stabilizer of one point has order 168/7=24, and is isomorphic to S4.

Fix vector 001. The six remaining nonzero vectors can be identified with the six Q6 axis labels by
\[
01\mapsto010,\quad 02\mapsto100,\quad 03\mapsto110,\quad
12\mapsto111,\quad 13\mapsto101,\quad 23\mapsto011.
\]
The audit verifies that every permutation of the four tetrahedral labels induces a linear map on F_2^3 fixing 001, and that these 24 maps exhaust the point stabilizer. Thus the S4 action on Q6's six axes is exactly the point-stabilizer action on the six other Fano points.

## 2. The precise representation-theoretic obstruction

Let
\[
M=\operatorname{Hom}_{S_4}(\operatorname{sgn},H_2(Q_6^{(2)};\mathbb Q)),
\qquad \dim_{\mathbb Q}M=7.
\]
This is the multiplicity space. The S4 action on M itself is **trivial**. The seven-dimensional sign-isotypic subspace is
\[
V_{\rm sgn}\cong \operatorname{sgn}\otimes M,
\]
and S4 acts on V_sgn by the scalar character:
\[
s|_{V_{\rm sgn}}=\operatorname{sgn}(s)I_{V_{\rm sgn}}.
\]

Suppose a representation
\[
\rho:GL(3,2)\longrightarrow GL(V_{\rm sgn})
\]
extended this scalar-sign action on the point-stabilizer S4. Then A4, the index-two subgroup of S4, would lie in ker(rho). The kernel is normal in GL(3,2). The normal closure of this nontrivial A4 subgroup is all of GL(3,2), so rho would be trivial on all of GL(3,2). But an odd permutation in the point stabilizer must act as -I, a contradiction over Q.

Thus **no GL(3,2) action on the seven-dimensional sign-isotypic subspace can extend its given scalar-sign S4 action**.

There is a related statement on the multiplicity space M itself. Since S4 acts trivially on M, any GL(3,2) action on M extending that action would have the whole S4 in its kernel. Its normal closure is GL(3,2), so the only such extension is the trivial representation. In particular, the natural nontrivial seven-point permutation action of GL(3,2) cannot be the action on M.

The script enumerates all 168 elements of GL(3,2), the 24-element point stabilizer, the 12-element A4, and the normal closure of A4, which has order 168.

## 3. Scope: what this does not rule out

This obstruction does not rule out:
- a larger symmetry acting on the full H2(Q6^(2);Q) and moving the S4-sign isotypic subspace into other S4-isotypic components;
- an action of a different group on M;
- a Fano incidence structure selected by additional geometric operators or cycles.

It rules out the naive proposal that the seven sign copies themselves carry the natural seven-point GL(3,2) action compatibly with the already established Q6 S4 action. A viable next route is to search for a larger action on the full homology, or for extra operators that distinguish seven geometric lines without demanding an extending GL(3,2) representation on this sign sector.

## 4. Reproducibility

Run:
- python3 scripts/audits/t316_gl32_extension_obstruction.py
- python3 -m unittest discover -s tests -p "test_t316_gl32_extension_obstruction.py" -v

Only the Python standard library is used.
