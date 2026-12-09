# Q6 to E0: finite selectors, Cantor-space limit, and the Borel obstruction

**Date:** 2026-11-30  
**Status:** finite selector identities are exhaustively checked; the infinite non-smoothness theorem is proved mathematically below; no claim that finite computation proves the infinite theorem.

## 1. The finite systems

Let
\[
Q_n=\{0,1\}^n,\qquad G_n=(\mathbb Z/2\mathbb Z)^n.
\]
The group acts by coordinatewise XOR. The action is transitive, and the lexicographically least representative is the zero word. Thus
\[
s_n(x)=0^n
\]
is a selector on the finite orbit space. More generally, when the first n coordinates of a Cantor-space point are acted on and its tail is fixed, define
\[
s_n(x)=0^n\,x_{n+1}x_{n+2}\cdots.
\]
For every n, this is in the same orbit as x under the finite subgroup G_n. The finite selector is continuous: it depends continuously on the unchanged tail and replaces a finite prefix by zero.

The audit script audits/q6_e0_limit.py exhaustively checks the finite-cube selector and finite-cylinder invariance identities. These are exact finite checks, not a proof of the continuum theorem.

## 2. The limit relation E0

Let
\[
X=2^{\mathbb N},\qquad
G_{\rm fin}=\bigoplus_{k\in\mathbb N}\mathbb Z/2\mathbb Z.
\]
The group acts by flipping finitely many coordinates. Its orbit equivalence relation is
\[
x\ E_0\ y
\quad\Longleftrightarrow\quad
\exists N\ \forall k\geq N,\ x_k=y_k.
\]
This is eventual equality. The group is countable and locally finite (the union of its increasing finite subgroups G_n), hence amenable.

## 3. A finite-selector sequence whose limit is not a selector

For each n, s_n(x)=0^n x_{>n} belongs to [x]_{E_0}. In the product topology,
\[
s_n(x)\longrightarrow 0^\infty
\]
for every x: every fixed coordinate is zero once n reaches that coordinate.

But for every x with infinitely many 1s,
\[
x\not E_0 0^\infty.
\]
Under fair product Bernoulli measure, the set of sequences with infinitely many 1s has measure one (indeed, the complementary event of eventually all zeros is countable and null). Therefore the pointwise limit of these continuous finite-stage selectors fails to be an E0 selector almost surely.

This is the Escher-type obstruction in a precise form: membership in the orbit is preserved at every finite stage, but not by this pointwise limit. It does not say that every conceivable sequence of finite selectors must fail; it exhibits a concrete non-commutation of limit and orbit membership.

## 4. No Borel transversal: direct invariant-measure proof

Assume for contradiction that T is a Borel transversal for E0: it contains exactly one point from each orbit.

For each g in G_fin, let gT={g·t:t in T}. Since the action is free and T meets each orbit exactly once, the sets gT are pairwise disjoint and their countable union is X.

Let μ be the fair Bernoulli product probability measure on 2^N. Every finite-coordinate flip preserves μ, so μ(gT)=μ(T) for every g. Since G_fin is countably infinite and the translates partition X, countable additivity gives
\[
1=\mu(X)=\sum_{g\in G_{\rm fin}}\mu(gT)
=\sum_{g\in G_{\rm fin}}\mu(T).
\]
If μ(T)=0, the sum is zero; if μ(T)>0, the sum is infinite. Both contradict 1. Thus no Borel transversal exists.

A Borel selector would yield a Borel transversal: if r:X→X is Borel, r(x) E0 x and r is constant on E0 classes, then
\[
T=\{x:r(x)=x\}
\]
is Borel and contains exactly one point of each class. Hence no Borel selector exists either.

This proof uses the countable additivity and invariance of the Bernoulli probability measure. It is not a consequence of nonamenability: G_fin is amenable. It demonstrates that amenability and an invariant probability measure do not imply smoothness or a Borel selector.

## 5. Relation to the existing Q6 laws

The existing Q6 filtration
\[
E_j^2=E_j=E_j^*,\qquad E_jE_k=E_{\min(j,k)}
\]
is a finite conditional-expectation filtration on 64 states. It motivates the finite-prefix approximation but is not itself the infinite Cantor-space action. The extension from Q6 to the sequence Q_n must be stated explicitly; no unproved identification between the stored Anti-Twin action, the D4 orbit action, and G_fin is made.

The Bernoulli edge cumulants already present in the repository concern the uniform arclength parameter on a finite edge. They are distinct from the fair Bernoulli product measure on Cantor space used in the transversal argument. The common word “Bernoulli” does not identify these measures.

## 6. Epistemic status

| Statement | Status |
|---|---|
| Finite-prefix selector s_n is continuous and stays in the G_n orbit | EXACT (definition/proof); finite audit |
| s_n(x) converges to 0^infinity for every x | PROVED (product topology) |
| The limit is outside [x]_{E0} for x with infinitely many 1s | PROVED |
| This failure occurs μ-almost surely | PROVED |
| G_fin is countable, locally finite and amenable | PROVED |
| No Borel transversal or Borel selector for E0 | PROVED by invariant-measure contradiction |
| This establishes a general Q6 continuum regularity theorem | NOT CLAIMED |
| This resolves Vitali or Banach–Tarski | NOT CLAIMED |

## 7. Reproduction

Run:
python -m unittest tests.test_q6_e0_limit -v
python audits/q6_e0_limit.py

## 8. References

- A. S. Kechris, Classical Descriptive Set Theory, Graduate Texts in Mathematics 156, Springer, 1995.
- S. Gao, Invariant Descriptive Set Theory, CRC Press, 2009.
- A. S. Kechris and B. D. Miller, Topics in Orbit Equivalence, Lecture Notes in Mathematics 1852, Springer, 2004.
- P. R. Halmos, Measure Theory, Springer, 1950.
