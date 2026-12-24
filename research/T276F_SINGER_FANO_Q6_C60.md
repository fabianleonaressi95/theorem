# T276-F-Singer — Singer cycle, Fano plane, Q6 and C60

**Branch:** research/t276f-singer-q6-c60 (draft PR based on T276-D0/F #1621).  
**Scope:** exact finite-field and permutation audit; no merge.

## 1. Singer cycle over GF(8)

Use K = F2[x]/(x^3+x+1), with alpha=x. In the basis (1,alpha,alpha^2), multiplication by alpha is represented by

\[
S=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix}.
\]

The polynomial is primitive: alpha^7=1 and its seven nonzero powers are distinct. Hence S in GL(3,2) has order 7 and acts regularly on the seven nonzero vectors. This is the Singer cycle.

## 2. Fano difference set

The seven 2-dimensional subspaces of F2^3 give the seven lines {u,v,u+v}. Under exponent labels alpha^i <-> i in Z7, the line through 1,alpha is {0,1,3}. Its seven translates are exactly the Fano lines. The audit checks the Steiner axioms, not just the line count.

## 3. The degree-seven GL(3,2) action

The script enumerates all 3x3 invertible binary matrices, checks the faithful permutation action on the seven nonzero vectors, and verifies transitivity on the 42 ordered pairs of distinct points. Thus the degree-seven action is 2-transitive and has group order 168. This is the standard exceptional degree-seven action of GL(3,2) ~= PSL(3,2) ~= PSL(2,7).

**Correction preserved:** the eight trigrams and P1(F7) can be put in bijection as sets, but this is not an equivariant identification of actions. A linear action on F2^3 fixes zero; the degree-seven action is on nonzero vectors.

## 4. Q6 orbit decomposition

For Q6 = F2^3 direct-sum F2^3, independent Singer cycles act as C7 x C7. The exact orbit sizes are

\[
1+7+7+49=64.
\]

This realizes the zero / left-only / right-only / mixed partition. It does not assert that these transformations preserve the Hamming edges: linear GL(3,2) actions on a 3-bit block are not generally Hamming isometries.

## 5. C60 and the icosahedral group: a useful obstruction

The rotational group of C60 is A5, of order 60. Its element orders are 1,2,3,5; in particular it contains no element of order 7. Therefore a Singer C7 cannot embed in the rotational symmetry group of C60. This is a proved obstruction to identifying the Singer cycle with a C60 rotation.

The binary icosahedral group 2I in SU(2) covers A5 with kernel {+/-1}. This spinorial lift does not create an order-7 subgroup mapping to a Singer rotation. The already identified common A4 subgroup is a different bridge and must be studied through explicit representations/intertwiners.

## 6. Epistemic status

- EXACT_CERTIFICATE: GF(8) multiplication matrix and order; Fano lines and difference set; enumeration/order/action of GL(3,2); Q6 orbit partition.
- PROVED: no order-7 element in A5, hence no Singer C7 embeds in A5.
- OPEN: an explicit intertwiner connecting the degree-seven Singer/Fano module to C60/A5, or a geometrically meaningful map through a common subgroup.

## Reproduction

Run:
- PYTHONPATH=. python3 scripts/audits/t276f_singer_q6_c60.py
- PYTHONPATH=. python3 -m unittest tests.test_t276f_singer_q6_c60 -v
