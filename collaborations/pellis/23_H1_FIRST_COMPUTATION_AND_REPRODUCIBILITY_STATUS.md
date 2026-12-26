# First H^1(A5,Q*) computation: split quotients

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Related:** Pellis/Q6 notes 21–22 and 24  
**Target:** PR #1973, branch \`research/vesica-triphase-icosahedral-q6\`  
**Status:** SPLIT-QUOTIENT COHOMOLOGY AND ALL W2+1 EXTENSION ODD-SECTOR COUNTS COMPUTED; INDECOMPOSABLE QUOTIENTS OPEN

## 1. Extension problem

For a five-dimensional quotient Q, extensions
\[
0\longrightarrow\mathbf1\longrightarrow V\longrightarrow Q\longrightarrow0
\]
with fixed kernel and quotient are classified by
\[
\operatorname{Ext}^1_{\mathbb F_2[A_5]}(Q,\mathbf1)
\cong H^1(A_5,Q^*).
\]

Use row covectors and block matrices
\[
\rho(g)=\begin{pmatrix}1&b_g\\0&A_g\end{pmatrix},
\qquad
b_{gh}=b_h+b_gA_h.
\]
For the dual quotient module, a cocycle is a function \(b:A_5\to Q^*\) satisfying
\[
b(gh)=b(h)+b(g)A_h.
\]
Coboundaries have the form \(\delta w(g)=wA_g-w\).

## 2. Exact full-group computation for the two split quotients

The new standalone script
\`scripts/audits/q6_a5_h1_split_quotients.py\`
uses the explicit generator matrices already recorded in
\`q6_a5_two_four_dimensional_modules.py\`. It generates all 60 group elements, checks the element-order distribution and conjugacy-class sizes, and imposes the cocycle identity for every ordered pair \((g,h)\in A_5^2\). All row reduction is over \(\mathbb F_2\), using integer bitsets; no floating-point arithmetic or external packages are used.

| Quotient Q | \(\dim Z^1(A_5,Q^*)\) | \(\dim B^1(A_5,Q^*)\) | \(\dim H^1(A_5,Q^*)\) |
|---|---:|---:|---:|
| \(W_1\oplus\mathbf1\) | 4 | 4 | **0** |
| \(W_2\oplus\mathbf1\) | 6 | 4 | **2** |

The linear-system ranks are respectively 296 and 294 in the 300-dimensional space of all functions \(A_5\to Q^*\). The coboundary ranks are both 4.

The computation is performed on the dual 5D modules \(W_i^*\oplus\mathbf1\), as required by the extension group. The labels are fixed by an explicit Sylow-\(V_4\) restriction check: the S module restricts regularly (hence is projective), while T does not. Thus S is the AOV projective module \(W_1\), and T is \(W_2\). The script now includes this check.

For \(W_2\oplus\mathbf1\), the two-dimensional cohomology space contains four classes before quotienting by \(\operatorname{Aut}_{A_5}(Q)\). These four classes need not give four non-isomorphic six-dimensional modules.

## 3. Reproducibility and limits

The script checks:
- generated group order 60;
- element orders \(1^1,2^{15},3^{20},5^{24}\);
- conjugacy-class sizes \(1,15,20,12,12\);
- full-group cocycle equations for all 3600 ordered pairs;
- \(\dim Z^1,\dim B^1,\dim H^1\), with \(B^1\subseteq Z^1\).

The script has been added to the research branch. The mathematical linear-algebra calculation has been independently reproduced in the working session. A repository-side execution/CI result has not yet been recorded; do not label this a CI-verified test.

Still required:
1. explicit cocycle representatives for a basis of \(H^1\);
2. construction and odd-sector audit of all extension classes;
3. quotient by \(\operatorname{Aut}_{A_5}(Q)\);
4. explicit constructions of the two indecomposable 5D quotients \(E_1,E_2\), followed by their \(H^1\) calculations.

## 4. Epistemic status

| Statement | Status |
|---|---|
| Extension classes with fixed kernel and quotient are parametrized by \(H^1(A_5,Q^*)\) | PROVED |
| Split-quotient dimensions \(H^1(A_5,(W_1\oplus1)^*)=0\), \(H^1(A_5,(W_2\oplus1)^*)\cong\mathbb F_2^2\) | EXACT_COMPUTATIONAL_RESULT; repository execution pending |
| Isomorphism classification of the non-split extensions | OPEN |
| \(H^1(A_5,E_1^*)\), \(H^1(A_5,E_2^*)\) | OPEN |
| Universal conclusion for all faithful six-dimensional actions fixing \(j\) | OPEN |

## 5. Reference

K. K. S. Andersen, B. Oliver, J. Ventura, *Reduced fusion systems over 2-groups of small order*, Appendix A, especially Lemma A.8 and the discussion immediately following its proof. The two indecomposable five-dimensional quotient types and their role in the reduction are recorded in note 22.


## 6. Follow-up: all classes over W2 + 1

The H^1 basis has now been used to construct all four cohomology classes for \(Q=W_2\oplus\mathbf1\). Each lifted six-dimensional representation generates a group of order 60 and has odd-sector fixed-point data
\[
(32,8,2,2,2)
\]
on the identity, involution, order-three, and two order-five classes. Thus both icosahedral 3D multiplicities vanish for all four extension classes. See note 24 for the full table and exact character calculation.

The indecomposable quotient cases \(E_1,E_2\) remain OPEN. The script has not yet been reported as executed by repository CI.
