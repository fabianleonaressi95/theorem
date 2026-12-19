# Q6 permutohedral AHK degree-five Chow vector: exact 126-coordinate certificate

**Status:** EXACT_CERTIFICATE — the full \(S_6\)-invariant degree-five AHK functional is computed by exact integer recursion.

## 1. Object and basis

Let \(\Sigma_{A_5}\) be the braid fan with rays indexed by nonempty proper subsets \(F\subsetneq[6]\), and let
\[
P=\mathbb Z[x_F:\varnothing\ne F\subsetneq[6]]
\big/\langle x_Fx_G:F,G\text{ incomparable}\rangle.
\]
The AHK Chow ring is the quotient of \(P\) by the five independent linear relations
\[
\sum_{F\ni i}x_F-\sum_{F\ni j}x_F=0.
\]
The degree map on the quotient induces an \(S_6\)-invariant functional
\[
T:P^5\longrightarrow\mathbb Z.
\]

A degree-five Stanley–Reisner monomial has support a strict chain
\[
F_1\subsetneq\cdots\subsetneq F_s,\qquad
a_1+\cdots+a_s=5,\quad a_i>0.
\]
Its \(S_6\)-orbit is determined by the exponent composition
\(a=(a_1,\ldots,a_s)\) of 5 and the ordered block-size composition
\(b=(b_1,\ldots,b_{s+1})\) of 6. The orbit has size
\[
o_b=\frac{6!}{b_1!\cdots b_{s+1}!}.
\]
The orbit sums \(B_{a,b}\) form a basis of \((P^5)^{S_6}\), with exactly 126 basis elements, spanning 19,502 monomials.

## 2. Exact reduction recurrence

For a chain-supported monomial with a repeated ray \(F=F_j\), let \(F_-\) and \(F_+\) be its predecessor and successor in the support, with \(F_-=\varnothing\) or \(F_+=[6]\) at the ends. Choose
\[
i\in F\setminus F_-,\qquad j_0\in F_+\setminus F.
\]
The linear relation
\[
\sum_{S\ni i}x_S-\sum_{S\ni j_0}x_S=0
\]
has coefficient \(+1\) on \(x_F\) and coefficient zero on every other ray already in the monomial. After multiplication by the remaining monomial, incomparable terms vanish by the Stanley–Reisner ideal. Hence
\[
x_F^2=
-\sum_{\substack{\varnothing\ne S\subsetneq F\\i\in S}}x_Sx_F
-\sum_{\substack{F\subsetneq S\subsetneq[6]\\j_0\notin S}}x_Sx_F.
\]
Every ray \(S\) on the right is new in the support. Thus each reduction increases the number of distinct rays by one and terminates after at most five steps.

The terminal monomials have five distinct rays. Such a monomial has degree one if the rays form a maximal chain, and zero otherwise, because the braid fan is smooth and every maximal cone has lattice multiplicity one. This defines an exact integer recursion for \(T\).

For each orbit representative, let \(d_{a,b}\) be the recursively computed degree of one monomial. The coordinate of the degree vector in the orbit-sum basis is
\[
\boxed{t_{a,b}=T(B_{a,b})=o_b\,d_{a,b}.}
\]
The complete 126-row vector is committed in both `data/q6_ahk_degree5_chow_vector.csv` (human-readable table) and `data/q6_ahk_degree5_chow_vector.json` (indexed machine-readable record). The JSON records the canonical basis index, both compositions, orbit size, representative degree, and orbit-sum coordinate for every row. The CSV and JSON are regenerated/checked against the exact script, with no floating-point operations:
~~~bash
python scripts/q6_ahk_degree5_chow_vector.py
python -m unittest tests.test_q6_ahk_degree5_chow_vector
~~~

Regression test: `tests/test_q6_ahk_degree5_chow_vector.py`. It compares every committed CSV and JSON coordinate with the exact generator, and checks the metadata and checksums. The indexed vector has 126 entries, represents 19,502 monomials, has coordinate sum −48, 55 nonzero entries (28 negative and 27 positive), and ends with the maximal-chain coordinate 720.

## 3. Independent top-intersection check

The centered standard permutohedron has toric divisor class
\[
D_{\Pi_6}=\sum_{\varnothing\ne S\subsetneq[6]}
\frac{|S|(6-|S|)}2\,x_S.
\]
For the orbit indexed by exponent composition \(a=(a_1,\ldots,a_k)\) and ordered block composition \(b=(b_1,\ldots,b_{k+1})\), put \(s_r=b_1+\cdots+b_r\). The coefficient contributed by the multinomial expansion of \(D_{\Pi_6}^5\) to the representative monomial is
\[
c_{a,b}=\frac{5!}{a_1!\cdots a_k!}
\prod_{r=1}^k\left(\frac{s_r(6-s_r)}2\right)^{a_r}.
\]
Since \(t_{a,b}=o_b d_{a,b}\) is already the **orbit-sum** coordinate, the exact contraction is
\[
\boxed{\deg(D_{\Pi_6}^5)=\sum_{(a,b)}t_{a,b}c_{a,b}
=155520=5!\,6^4.}
\]
The unweighted sum of the 126 coordinates is instead \(\sum t_{a,b}=-48\); it must not be confused with the divisor evaluation. The independent audit writes every one of the 126 rational contributions to `data/q6_ahk_degree5_top_intersection_contributions.csv`, with a machine-readable checksum in `data/q6_ahk_degree5_top_intersection_audit.json`. Its exact subtotals grouped by chain length \(k\) are:
\[
\begin{array}{c|r}
k&\text{contribution to }D_{\Pi_6}^5\\\hline
1&2763885/8\\
2&-93870375/8\\
3&220271325/4\\
4&-82404000\\
5&38880000
\end{array}
\]
Their sum is exactly \(155520\). This agrees with the normalized volume \(6^4\) of the standard permutohedron and the toric degree/volume formula. All operations in the orbit audit use rational arithmetic; no floating-point evaluation is involved.

The computation verifies:
- 126 \(S_6\)-orbit coordinates;
- 19,502 degree-five Stanley–Reisner monomials;
- integral degree coordinates;
- independence of the reduction from choosing the smallest or largest admissible \(i,j_0\);
- the exact top self-intersection \(155520\).

## 4. Scope

This computes the exact AHK degree vector on the invariant orbit-sum basis of degree-five splines. It does not compute the Bergman-spherical Gram matrix or the Riesz coefficients \(c=G^{-1}t\); those remain a separate analytic problem. It also does not by itself identify the AHK ring with Giesler's interior Jacobian module.

## References

- Q6 full Hodge-12 AHK/permutohedral theorem: theorems/Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md.
- Exact orbit-sum basis and Riesz setup: theorems/Q6_AHK_D5_RIESZ_EXPLICIT_BASIS.md.
- A. Postnikov, *Permutohedra, Associahedra, and Beyond*, IMRN 2009, arXiv:math/0507163; standard permutohedron volume formula.
