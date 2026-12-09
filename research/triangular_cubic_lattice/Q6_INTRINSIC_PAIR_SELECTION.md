# Intrinsic selection of the split coordinate plane in Q6

**Status:** exact obstruction. The distinguished pair is not selected by the unadorned Q6 graph or by its full automorphism group.

## Theorem

Let the six coordinate directions of the 6-cube be indexed by \(\{1,\ldots,6\}\). The full automorphism group of the cube graph acts transitively on the 15 unordered pairs of distinct coordinate directions. Consequently, no one such pair is invariant under the full group.

Equivalently, the split form
\[
Q_{ij}(z)=\frac12 z_i z_j
\]
has 15 conjugate placements, one for each unordered pair \(\{i,j\}\). The graph symmetry data alone do not distinguish \(Q_{12}\) from the other 14 forms.

### Proof

The coordinate-permutation subgroup \(S_6\leq B_6\) acts on unordered pairs by
\[
\sigma\cdot\{i,j\}=\{\sigma(i),\sigma(j)\}.
\]
Given any two unordered pairs \(\{i,j\}\) and \(\{k,\ell\}\), a permutation can send \(i\mapsto k\), \(j\mapsto\ell\), and biject the remaining four coordinates. Hence the action is transitive. The orbit therefore has size
\[
\binom 62=15.
\]
A globally invariant pair would have an orbit of size one, contradicting transitivity.

The setwise stabilizer of an unordered pair in \(B_6\) has order
\[
2^6\cdot 2!\cdot4!=3072,
\]
and index 15. The stabilizer of the *quadratic form* \(z_i z_j/2\) is smaller: it additionally requires the product of the two signs on the selected coordinates to be +1, so its order is 1536 and its index is 30. These are different stabilizers and must not be conflated.

## Corollary: no canonical rank-two projector

Suppose a rank-two subspace or projector were selected intrinsically and equivariantly by the unadorned cube, with no extra input. Its image would have to be preserved by the full automorphism group. In particular, if it is required to be a coordinate 2-plane, its index pair would be fixed, which the theorem rules out.

More generally, the commutant of the real signed-permutation representation on \(\mathbb R^6\) consists only of scalar matrices: commuting with all individual sign flips forces off-diagonal entries to vanish, and commuting with all coordinate permutations forces equal diagonal entries. Thus there is no nontrivial orthogonal projector commuting with the full group.

## What additional data can select the plane?

A canonical split plane can only be claimed relative to specified extra structure, for example:

1. a chosen subgroup \(H\leq B_6\) whose action has a distinguished orbit or invariant subspace;
2. a specified tensor, bivector, coloring, orientation-plus-decomposition, or boundary condition that breaks the full symmetry;
3. a separately defined PRISM map whose stabilizer can be computed and shown to preserve the selected plane.

The next test is therefore not to guess a preferred pair, but to state the actual PRISM data and calculate its stabilizer and invariant subspaces. Until then, \(\{1,2\}\) is a convenient gauge/coordinate choice, not a canonical output of Q6.

## Exact orbit audit

Run:

\`python3 audits/q6_intrinsic_pair_selection_audit.py\`

The audit enumerates all 720 coordinate permutations, verifies transitivity on all 15 unordered pairs, checks the pair-stabilizer count 48 in \(S_6\), and derives the corresponding signed-group counts 3072 and 1536.
