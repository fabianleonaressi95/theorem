# Classification route: the four 5D quotients and their extension classes

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Related:** Pellis/Q6 notes 19–21  
**Status:** finite reduction proved; explicit H^1 calculations OPEN.

## 1. The key dimension-five observation

Let \(V\) be a faithful 6D \(\mathbb F_2[A_5]\)-module and choose \(0\ne j\in C_V(A_5)\). Put
\[
Q=V/\langle j\rangle,\qquad \dim Q=5.
\]
The only simple \(\mathbb F_2[A_5]\)-modules are \(1,W_1,W_2\), with dimensions \(1,4,4\). Faithfulness forces exactly one 4D composition factor in V, so Q has composition factors \(W_i,1\).

For every involution \(x\in A_5\), the operator \(N=x-I\) on Q satisfies \(N^2=0\). Hence
\[
\operatorname{rank}N\le \lfloor5/2\rfloor=2.
\]
On the 4D composition factor \(W_i\), the rank is 2. Since the induced map on a quotient cannot have rank larger than the original map,
\[
\operatorname{rank}(x-I\mid Q)\ge2.
\]
Therefore
\[
\boxed{\dim[x,Q]=2\quad\text{for every involution }x.}
\]
This is exactly the hypothesis of AOV Lemma A.8, now obtained automatically for the 5D quotient even when it fails on V.

## 2. The four quotient types

AOV Lemma A.8 gives:
- If the 4D factor is \(W_1\), the module splits because \(W_1\) is projective/injective: \(Q\cong W_1\oplus1\).
- If the 4D factor is \(W_2\), a decomposable Q is \(W_2\oplus1\).
- AOV state that there are exactly two isomorphism types of indecomposable 5D modules satisfying the lemma's hypothesis.

Thus every possible quotient Q belongs to at most four isomorphism types:
\[
W_1\oplus1,\quad W_2\oplus1,\quad E_1,\quad E_2,
\]
where \(E_1,E_2\) are the two AOV indecomposable 5D modules. This is a finite reduction of the universal six-dimensional problem, not yet its solution.

## 3. Recovering V from Q

For each quotient type Q, all extensions with fixed kernel the trivial 1D module are classified by
\[
\operatorname{Ext}^1_{\mathbb F_2[A_5]}(Q,1)
\cong H^1(A_5,Q^*).
\]
Choose a vector-space splitting V≅1⊕Q. The action is
\[
\rho(g)=\begin{pmatrix}1&b_g\\0&A_g\end{pmatrix}.
\]
The cocycle equation is
\[
b_{gh}=b_h+b_gA_h.
\]
Changing the splitting changes b by a coboundary. Thus a basis of \(H^1(A_5,Q^*)\) gives all extension classes before quotienting by \(\operatorname{Aut}_{A_5}(Q)\).

For each class:
1. construct the 6D block matrices;
2. check the A5 presentation and generated group order 60;
3. enumerate the 32 odd covectors \(c=(1,x)\);
4. compute \(\Theta_j(g)=|\{x:xA_g+b_g=x\}|\) on all five conjugacy classes;
5. compute \(m_3,m_{3'}\) in \(\mathbb Q(\sqrt5)\);
6. quotient duplicate extensions under module isomorphism.

## 4. Exact character test

Write \(\theta_2=\Theta(2A)\), and let \(\theta_{5a},\theta_{5b}\) be the two order-five class counts. Since \(\Theta(1)=32\),
\[
60m_3=96-15\theta_2
+6(\theta_{5a}+\theta_{5b})
+6\sqrt5(\theta_{5a}-\theta_{5b}),
\]
\[
60m_{3'}=96-15\theta_2
+6(\theta_{5a}+\theta_{5b})
-6\sqrt5(\theta_{5a}-\theta_{5b}).
\]
In particular, both multiplicities are zero exactly when
\[
\theta_{5a}=\theta_{5b},\qquad
96-15\theta_2+12\theta_{5a}=0.
\]
This is an integer-only certificate; no numerical approximation to \(\varphi\) is needed.

## 5. Status

| Claim | Status |
|---|---|
| Every 5D quotient Q satisfies AOV's involution-rank hypothesis | PROVED |
| At most four quotient isomorphism types occur | PROVED from AOV |
| H^1 for split quotients W1+1 and W2+1 | EXACT_COMPUTATIONAL_RESULT: dimensions 0 and 2; see note 23 and script q6_a5_h1_split_quotients.py |
| Four extension representatives over W2+1 constructed and odd-sector audited | EXACT_COMPUTATIONAL_RESULT; see note 24 |
| Isomorphism classification modulo Aut_A5(Q) | OPEN |
| H^1 for indecomposable quotients E1 and E2 | OPEN |
| Universal vanishing/nonvanishing of the icosahedral 3D multiplicities | OPEN |

The exact source is Andersen–Oliver–Ventura, Appendix A, Lemma A.8 and the paragraph immediately following its proof, pp. 49–50. The GAP reps package can supply composition factors, fixed spaces, homomorphism bases, radical/socle series; its documented limitations require independent checks of every resulting classification.
