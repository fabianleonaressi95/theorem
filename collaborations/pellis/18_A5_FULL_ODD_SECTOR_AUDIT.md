# Full antipodal-odd Q6 module: character obstruction and general search criterion

**Date:** 26 December 2026  
**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Related:** Pellis/Q6 notes 15–17  
**Status:** exact no-go for the natural (A_5\le S_5\le S_6) coordinate action, now on the *entire* 32-dimensional antipodal-odd module. General embeddings (A_5\to GL(6,2)) remain open.

## 1. Why the earlier weight-space check was not enough

The Q6 antipodal translation is (j=(1,1,1,1,1,1)\in V=(\mathbb F_2)^6). Walsh characters are indexed by covectors (a\in V^*\):
\[
\chi_a(v)=(-1)^{a(v)}.
\]
The antipodal involution acts by
\[
\chi_a(v+j)=(-1)^{a(j)}\chi_a(v).
\]
Thus the full antipodally odd sector is indexed by the affine hyperplane
\[
\mathcal A_j=\{a\in V^*:a(j)=1\},\qquad |\mathcal A_j|=32.
\]
It is necessary to test the full permutation module on these 32 characters, not just weights 1 and 5.

## 2. Character of the 32-point affine action for the natural (A_5) action

Let (A_5) permute the first five coordinates and fix the sixth. This action fixes (j), so it preserves (mathcal A_j). The character of the resulting permutation representation is the number of odd covectors fixed by each group element.

For a coordinate permutation with cycle lengths (c_1,\ldots,c_r), a fixed covector is constant on each cycle. It belongs to (mathcal A_j) exactly when the sum of the lengths of the selected cycles is odd. This gives:

| (A_5) class | Representative cycle type on six labels | Class size | Fixed points in (mathcal A_j) |
|---|---:|---:|---:|
| (1A) | (1^6) | 1 | 32 |
| (2A) | (2^2 1^2) | 15 | 8 |
| (3A) | (3,1^3) | 20 | 8 |
| (5A) | (5,1) | 12 | 2 |
| (5B) | (5,1) | 12 | 2 |

Therefore the permutation character on the full odd sector is
\[
\chi_{Q^-}=(32,8,8,2,2).
\]

The two real three-dimensional irreducible characters of (A_5) are
\[
\chi_3=(3,-1,0,\varphi,\varphi'),
\qquad
\chi_{3'}=(3,-1,0,\varphi',\varphi),
\]
where (\varphi+\varphi'=1). Their multiplicities in (Q^-) are equal:
\[
\begin{aligned}
\langle\chi_{Q^-},\chi_3\rangle
&=\frac1{60}\left(32\cdot3+15\cdot8\cdot(-1)
+20\cdot8\cdot0+12\cdot2(\varphi+\varphi')\right)\\
&=\frac{96-120+24}{60}=0.
\end{aligned}
\]
The same calculation holds for (\chi_{3'}). Hence
\[
\boxed{\operatorname{Hom}_{A_5}(\mathbf3\oplus\mathbf3',Q^-)=0.}
\]

**Strengthened NO-GO.** For the natural (A_5) action permuting five coordinates and fixing one, the full 32-dimensional antipodally odd Q6 function module contains neither icosahedral three-dimensional irreducible. This closes the loophole left by checking only Walsh weights 1 and 5.

## 3. General criterion for a different linear action

Now let (\rho:A_5\to GL(V)), (V=\mathbb F_2^6), be any linear action satisfying (\rho(g)j=j) for all (g\in A_5). The dual action preserves \(\mathcal A_j\). For each (g\), its fixed odd covectors are
\[
\operatorname{Fix}(\rho(g)^*)\cap\mathcal A_j.
\]
The number is either zero or (2^{d_g-1}), where (d_g=\dim_{\mathbb F_2}\operatorname{Fix}(\rho(g)^*)); it is zero precisely when every invariant covector annihilates (j). Thus the permutation character of (A_5) on the 32 odd characters can be computed from the fixed-space data of the dual matrices together with this evaluation condition.

A candidate action can support an icosahedral intertwiner only if the resulting character has positive inner product with **both** (\chi_3) and (\chi_{3'}). This gives a finite, exact screening criterion for candidate homomorphisms into (GL(6,2)).

Important: fixing (j) is necessary if the action is to commute with the specified antipodal translation (v\mapsto v+j). A general linear action not fixing (j) does not preserve this particular antipodal decomposition and is not a candidate for the present problem without changing the model.

## 4. What remains open

1. Enumerate conjugacy classes of embeddings (A_5\to GL(6,2)) with a common nonzero fixed vector (j).
2. For each candidate, compute the fixed-space dimensions and whether invariant covectors evaluate nontrivially on (j).
3. Compute the full odd-sector permutation character and test multiplicities of (mathbf3,mathbf3').
4. If both occur, compute explicit intertwiner spaces and test compatibility with the chosen Q6 operator, not merely equality of two eigenvalues.

The natural coordinate-permutation embedding fails this stronger test. No conclusion is asserted for all other embeddings into (GL(6,2)).

## 5. Epistemic status

| Statement | Status |
|---|---|
| Full odd sector has 32 Walsh characters | PROVED |
| Character ((32,8,8,2,2)) for natural (5+1) action | EXACT_CERTIFICATE |
| Multiplicities of (mathbf3,mathbf3') are both zero | PROVED |
| General fixed-space screening criterion | PROVED |
| Classification of (A_5\to GL(6,2)) fixing (j) | OPEN |
| Existence of an alternative equivariant intertwiner | OPEN |

No physical interpretation or derivation of the Pellis expression follows from this finite representation audit.
