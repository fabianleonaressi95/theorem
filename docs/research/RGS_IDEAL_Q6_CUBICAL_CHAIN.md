# Q6 antipodal map: cubical-chain lift

**Status:** exact finite chain-level result, using the canonical increasing-coordinate orientation.

A cubical cell is specified by its free-coordinate set \(F\subseteq\{1,\ldots,6\}\) and the fixed bits on its complement. Its dimension is \(|F|\). The total number of k-cells is
\[
N_k=\binom{6}{k}2^{6-k},
\]
giving \((64,192,240,160,60,12,1)\) in dimensions 0 through 6.

The antipodal map complements every fixed bit and leaves the free-coordinate set unchanged. Since it reverses each free coordinate, its action on the canonically oriented k-cell is
\[
J_k(c)=(-1)^k J(c)_{\rm unoriented}.
\]
With the standard cubical boundary convention, the exact chain-map identity is
\[
\boxed{\partial_k J_k=J_{k-1}\partial_k.}
\]
Thus the antipodal symmetry lifts from the Q6 graph to the entire cubical chain complex, not merely its 1-skeleton. With the standard orthonormal cellular inner products, the induced signed permutation is orthogonal; consequently it commutes with the corresponding cellular Hodge Laplacians.

Run:
\[
\texttt{python audits/rgs\_ideal\_q6\_cubical\_chain.py}
\]
and
\[
\texttt{python -m pytest tests/test\_rgs\_ideal\_q6\_cubical\_chain.py -q}.
\]

This is an exact combinatorial/topological symmetry statement. It does not by itself prove a PSU–Anti-Twin physical interpretation, a gauge connection, or a continuum limit.
