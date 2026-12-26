# Odd-sector audit of all extension classes over the quotient W2 + 1

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Related:** Pellis/Q6 notes 22–23  
**Status:** EXACT_COMPUTATIONAL_RESULT; repository execution/CI not yet recorded

## 1. Cohomology space

For the second split quotient \(Q=W_2\oplus\mathbf1\), note 23 and script
\`scripts/audits/q6_a5_h1_split_quotients.py\` give
\[
\dim Z^1(A_5,Q^*)=6,\qquad
\dim B^1(A_5,Q^*)=4,
\]
hence
\[
H^1(A_5,Q^*)\cong\mathbb F_2^2.
\]
There are exactly four cohomology classes with the quotient and kernel fixed: zero, two basis classes, and their sum.

The cocycle equations are imposed for every ordered pair \((g,h)\in A_5^2\), using
\[
b(gh)=b(h)+b(g)A_h.
\]
Thus the result is not dependent on choosing a presentation-relator reduction.

## 2. Lift each class to dimension six

For each representative cocycle and each of the two generators \(a,b\) defining the \(W_2\) module, form
\[
\rho(g)=
\begin{pmatrix}
1&b_g\\
0&A_g
\end{pmatrix}.
\]
For all four classes, the generated group has order 60. The odd covectors are \(c=(1,x)\), \(x\in\mathbb F_2^5\), and are fixed exactly when
\[
xA_g+b_g=x.
\]

The four extension classes all have the same fixed-point data on the five conjugacy classes:

| Class of \(A_5\) | Size | Odd covectors fixed |
|---|---:|---:|
| identity | 1 | 32 |
| involutions | 15 | 8 |
| elements of order 3 | 20 | 2 |
| order-5 class A | 12 | 2 |
| order-5 class B | 12 | 2 |

In particular the two order-five values agree.

## 3. Exact icosahedral character test

For either 3D irreducible character, the numerator of the character inner product is
\[
32\cdot3-15\cdot8+12\cdot2(\varphi+\varphi')
=96-120+24=0,
\]
because \(\varphi+\varphi'=1\). Hence
\[
\boxed{m_3=m_{3'}=0}
\]
for each of the four extension classes.

This includes the split class and all three nonzero cohomology classes. Therefore **no extension of the quotient \(W_2\oplus\mathbf1\) contributes either icosahedral 3D representation to the odd sector**.

The \(W_1\oplus\mathbf1\) quotient has \(H^1=0\), so only its split extension occurs; its odd-sector failure is already covered by the earlier split-module audit (note 19).

## 4. Scope and open cases

This closes the extension-class search for the two decomposable 5D quotients. It does not settle the two indecomposable quotients \(E_1,E_2\). Their explicit matrices, cohomology groups, and extension-class odd-sector audits remain OPEN.

It also does not by itself prove a universal theorem for all faithful six-dimensional \(A_5\)-modules with a fixed nonzero vector until the two indecomposable quotient cases are resolved.

## 5. Reproducibility status

The script now computes a basis of \(Z^1\), a basis of \(B^1\), quotient representatives for \(H^1\), and audits all four \(W_2+1\) extension classes. The finite-field calculations and resulting class data were independently reproduced in the working session. No repository CI run is claimed here.
