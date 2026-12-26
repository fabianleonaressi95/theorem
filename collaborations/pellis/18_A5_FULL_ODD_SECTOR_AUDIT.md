# Full antipodal-odd Q6 module: A5 character obstruction

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Related:** `collaborations/pellis/15`–`17`  
**Status:** exact no-go for the natural coordinate action (A_5\le S_5\le S_6); other linear actions remain OPEN.

## 1. The full odd sector

Let (V=\mathbb F_2^6), (j=(1,1,1,1,1,1)), and let Walsh characters be
\[
\chi_a(v)=(-1)^{a(v)},\qquad a\in V^*.
\]
Translation by (j) acts on (chi_a) with eigenvalue ((-1)^{a(j)}). Thus the full antipodally odd sector is indexed by
\[
\mathcal A_j=\{a\in V^*:a(j)=1\},\qquad |\mathcal A_j|=32.
\]
This is an affine hyperplane, not merely the sum of weight-one and weight-five spaces.

## 2. Natural (A_5) coordinate action

Let (A_5) permute five coordinate labels and fix the sixth. It fixes (j) and acts on (mathcal A_j). For a coordinate permutation, an invariant covector is constant on each cycle. It is odd precisely when the total length of the selected cycles is odd.

| Class | Cycle type on six labels | Class size | Fixed odd covectors |
|---|---:|---:|---:|
| (1A) | (1^6) | 1 | 32 |
| (2A) | (2^2 1^2) | 15 | 8 |
| (3A) | (3,1^3) | 20 | 8 |
| (5A) | (5,1) | 12 | 2 |
| (5B) | (5,1) | 12 | 2 |

The permutation character on the 32 odd characters is therefore
\[
\chi_{Q^-}=(32,8,8,2,2).
\]

The two real 3D irreducible characters of (A_5) are
\[
\chi_3=(3,-1,0,\varphi,\varphi'),\quad
\chi_{3'}=(3,-1,0,\varphi',\varphi),
\]
with (\varphi+\varphi'=1). Their inner products with (\chi_{Q^-}) are both
\[
\frac{1}{60}\left(32\cdot3+15\cdot8(-1)+20\cdot8\cdot0
+12\cdot2(\varphi+\varphi')+12\cdot2(\varphi+\varphi')\right)
=\frac{96-120+24}{60}=0.
\]
Consequently,
\[
\boxed{\operatorname{Hom}_{A_5}(\mathbf3\oplus\mathbf3',Q^-)=0.}
\]

This strengthens the earlier weight-one/weight-five check: the obstruction holds in the *entire* 32-dimensional antipodal-odd function module for this coordinate action.

## 3. Criterion for alternative linear actions

Let (\rho:A_5\to GL(V)) be another linear action with (\rho(g)j=j) for every (g). This fixed-vector condition is necessary for commuting with the specified antipodal translation. The dual action preserves \(\mathcal A_j\).

For each (g), compute
\[
F_g=\operatorname{Fix}(\rho(g)^*)\cap\mathcal A_j.
\]
Its cardinality is either zero or (2^{d_g-1}), where (d_g=\dim\operatorname{Fix}(\rho(g)^*)); it is zero exactly when all invariant covectors annihilate (j). The numbers (|F_g|) give the permutation character on the 32 odd characters. A candidate can contain the desired icosahedral modules only if its character inner products with **both** (chi_3) and (chi_{3'}) are positive.

This is an exact screening criterion for candidate homomorphisms into (GL(6,2)).

## 4. Next finite computation

1. Enumerate conjugacy classes of embeddings (A_5\to GL(6,2)) with a common nonzero fixed vector (j).
2. For each, compute the dual fixed spaces and their evaluation on (j).
3. Compute the character on (mathcal A_j) and multiplicities of (mathbf3,mathbf3').
4. Only if both occur, compute explicit intertwiner spaces and test compatibility with the Q6 operator.

## 5. Epistemic status

| Statement | Status |
|---|---|
| (|\mathcal A_j|=32) | PROVED |
| Character ((32,8,8,2,2)) for natural (5+1) action | EXACT_CERTIFICATE |
| Multiplicities of (mathbf3,mathbf3') are zero | PROVED |
| Fixed-space screening criterion | PROVED |
| Classification of all (A_5\to GL(6,2)) fixing (j) | OPEN |
| Alternative equivariant intertwiner | OPEN |

No physical derivation of the Pellis expression follows from this finite representation audit.
