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

## 2. Why the seven-dimensional sign multiplicity space cannot carry an extending GL(3,2) action

Let
\[
M=\operatorname{Hom}_{S_4}(\operatorname{sgn},H_2(Q_6^{(2)};\mathbb Q)),
\qquad \dim_{\mathbb Q}M=7.
\]
On the corresponding isotypic component, the given S4 action is
\[
\rho(s)=\operatorname{sgn}(s)I_M.
\]

Suppose there were a representation
\[
\widetilde\rho:GL(3,2)\longrightarrow GL(M)
\]
whose restriction to this point-stabilizer S4 were the given scalar-sign action.

Then every element of A4 normal in S4 would lie in ker(\widetilde\rho). The kernel is normal in GL(3,2). The group GL(3,2) is simple; equivalently, the normal closure of this nontrivial A4 subgroup is all of GL(3,2). Hence \widetilde\rho would be trivial on all of GL(3,2). But an odd permutation in the point stabilizer must act as -I_M, a contradiction over Q.

Therefore no GL(3,2) action on M can extend the given scalar-sign S4 action.

The script independently enumerates all 168 elements of GL(3,2), the 24-element point stabilizer, the 12-element A4, and the normal closure of A4, which has order 168.

## 3. Scope: what this does not rule out

This obstruction rules out a GL(3,2)-representation on the seven-dimensional multiplicity space whose restriction to the Q6 point-stabilizer S4 is the already computed scalar-sign action.

It does not rule out:
- a larger symmetry acting on the full H2(Q6^(2);Q) and moving the S4-sign isotypic subspace into other S4-isotypic components;
- a different group action on the seven-dimensional space that is not an extension of this particular S4 action;
- a Fano incidence structure selected by additional geometric operators or cycles.

Thus the naive proposal that the seven sign copies themselves form the natural seven-point GL(3,2)-set is incompatible with the known S4 action. The next viable route is to search for a larger action on the full homology, or for extra operators that distinguish seven geometric lines without requiring an extending GL(3,2) representation on M.

## 4. Reproducibility

Run:
- python3 scripts/audits/t316_gl32_extension_obstruction.py
- python3 -m unittest discover -s tests -p "test_t316_gl32_extension_obstruction.py" -v

Only the Python standard library is used.
