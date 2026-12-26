# Two inequivalent 6D modular A5 actions: exact odd-sector audit

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Related:** Pellis/Q6 notes 15–18  
**Status:** exact certificates for two split module types; non-split module classification remains OPEN.

## 1. Why there is a second candidate

In characteristic two, (A_5) has three irreducible modules over (mathbb F_2): the trivial module and two non-isomorphic modules of dimension four. One 4D module is the augmentation component of the five-letter permutation module; the other is obtained from the natural (SL_2(mathbb F_4)) representation by restriction of scalars. The latter is not equivalent to the five-letter permutation component. See G. Nebe, *A5-invariant self-dual codes*, §7.1, and Peter Webb's GAP reps tutorial. <https://www.math.rwth-aachen.de/~Gabriele.Nebe/diss/guenther.pdf> <https://www-users.cse.umn.edu/~webb/GAPfiles/grouprepstutorial.html>

Besides the already tested coordinate-permutation module, test
\[
V_T=T\oplus\mathbb F_2^2,
\]
where (T) is the second 4D simple module. Choose (j=e_5) in the two-dimensional trivial summand. Then (j\ne0) and every group element fixes (j), so the antipodal translation is preserved.

## 2. Explicit generator matrices

Use generators (a=(1\,2\,3)), (b=(3\,4\,5)) of (A_5). The two matrix pairs below are the explicit (S,T) modules listed in Nebe §7.1. Matrices are over (mathbb F_2).

For the first module (S):
\[
S(a)=\begin{pmatrix}0&0&1&0\\1&0&0&0\\0&1&0&0\\0&0&0&1\end{pmatrix},
\quad
S(b)=\begin{pmatrix}1&0&0&0\\0&1&0&0\\1&1&1&1\\0&0&1&0\end{pmatrix}.
\]
For the second module (T):
\[
T(a)=\begin{pmatrix}1&1&1&1\\1&0&1&0\\0&0&0&1\\0&0&1&1\end{pmatrix},
\quad
T(b)=\begin{pmatrix}0&1&0&0\\1&1&0&0\\1&0&1&1\\0&1&1&0\end{pmatrix}.
\]
Both pairs generate a group of order 60. The 6D candidates are obtained by adjoining a (2\times2) identity block.

## 3. Exact computation on the full odd sector

For each candidate, enumerate the 60 group matrices and their conjugacy classes. A covector (c\in V^*) is antipodally odd exactly when (c(j)=1), here (c_5=1). The character value at (g) is
\[
\Theta(g)=\#\{c\in V^*:c_5=1,\;c g=c\}.
\]
The exact counts are:

| Class | Size | (S\oplus1^2) | (T\oplus1^2) |
|---|---:|---:|---:|
| identity | 1 | 32 | 32 |
| order 2 | 15 | 8 | 8 |
| order 3 | 20 | 8 | 2 |
| order 5, class A | 12 | 2 | 2 |
| order 5, class B | 12 | 2 | 2 |

The two order-five class values agree. The two icosahedral 3D characters have values (3,-1,0,\varphi,\varphi') and (3,-1,0,\varphi',\varphi), with (\varphi+\varphi'=1). For either character, the inner-product numerator is
\[
32\cdot3-15\cdot8+12\cdot2(\varphi+\varphi')
=96-120+24=0.
\]
Therefore
\[
\boxed{\langle\Theta,\chi_3\rangle
=\langle\Theta,\chi_{3'}\rangle=0}
\]
for both (S\oplus1^2) and (T\oplus1^2).

This is a genuine second test: the 4D module (T) is not the 4D augmentation module arising from the natural five-coordinate permutation action. It too fails to contain either icosahedral 3D representation in the full 32D odd sector.

## 4. What remains

The split candidates (S\oplus1^2) and (T\oplus1^2) are now tested. This does **not** classify all six-dimensional modules with a fixed nonzero vector. In particular, non-split modules with composition factors (1,1,4) must be examined; the principal-block 4D simple can admit extension phenomena that are absent for a projective simple.

Next steps:
1. Construct all relevant extensions of the non-projective 4D simple by trivial modules and vice versa.
2. Retain only modules with a nonzero common fixed vector (j).
3. Compute the 32-point odd-covector character and its two 3D multiplicities.
4. For any surviving candidate, compute explicit intertwiner spaces and test the Q6 operator.

## 5. Epistemic status

| Statement | Status |
|---|---|
| Two inequivalent 4D simple (\mathbb F_2[A_5])-modules exist | LITERATURE-SUPPORTED |
| Explicit generator pairs generate (A_5) | EXACT_COMPUTATION |
| Fixed-odd-covector counts in the table | EXACT_COMPUTATION |
| Both 3D multiplicities vanish for both split candidates | PROVED from exact character counts |
| Classification of non-split 6D modules with fixed (j) | OPEN |
