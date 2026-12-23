# T316 — obstruction to a cubical (GL(3,2)) realization

**Status:** EXACT_LAGRANGE_OBSTRUCTION.

## Result

The abstract rational (GL(3,2))-extension of the 111-dimensional Q6 second homology found in the character audit cannot be realized by a subgroup of the cubical automorphism group of the standard 6-cube.

The full cubical automorphism group is
\[
\operatorname{Aut}(Q_6)\cong (\mathbb Z/2\mathbb Z)^6\rtimes S_6,
\qquad |\operatorname{Aut}(Q_6)|=2^6\,6!=46080.
\]
The Fano linear group has
\[
|GL(3,2)|=(2^3-1)(2^3-2)(2^3-2^2)=7\cdot6\cdot4=168.
\]
The prime factorizations are
\[
168=2^3\cdot3\cdot7,
\qquad
46080=2^{10}\cdot3^2\cdot5.
\]
In particular, (7\nmid46080), so (168\nmid46080). By Lagrange's theorem no subgroup of \(\operatorname{Aut}(Q_6)\) can be isomorphic to (GL(3,2)).

The audit independently enumerates the 168 invertible (3\times3) matrices over \(\mathbb F_2\), then checks the exact group-order and prime-factorization obstruction.

## What this rules out

It rules out a faithful action of (GL(3,2)) on the standard Q6 cubical complex **by cubical automorphisms** (coordinate permutations combined with coordinate flips). It also rules out obtaining such an embedding merely by relabelling the six cube coordinates.

## What this does not rule out

It does not rule out:
- an abstract rational representation of (GL(3,2)) on (H_2(Q_6;\mathbb Q));
- non-geometric linear operators on homology;
- chain maps or chain homotopy operators that are not induced by cubical automorphisms;
- an action on a different complex or on an enriched structure carrying additional data.

Thus PR #1740's character-level extension remains compatible with this result: it is an abstract, noncanonical homological action, not a symmetry of the standard cube.

## Reproduction

\`\`\`sh
python3 scripts/audits/t316_cubical_gl32_obstruction.py
python3 -m unittest discover -s tests -p "test_t316_cubical_gl32_obstruction.py" -v
\`\`\`

Only the Python standard library is used.
