# AOV's three indecomposable 6D A5-modules: Q6 odd-sector audit

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Branch:** `research/vesica-triphase-icosahedral-q6`  
**Status:** exact finite audit of three literature-listed modules; global classification of all 6D modules with fixed antipodal vector remains OPEN.

## 1. Literature classification used

Andersen, Oliver and Ventura, *Reduced fusion systems over 2-groups of small order*, Appendix A, Lemma A.8 and the paragraph immediately following it, identify three indecomposable 6-dimensional \\(\\mathbb F_2[A_5]\\)-modules satisfying the lemma's involution-rank hypothesis:

1. the permutation module for the action on (A_5/D_{10});
2. the module of symmetric (2\\times2) matrices over \\(\\mathbb F_4\\), with the canonical (A_5\\cong SL_2(4)) action;
3. the dual of that symmetric-matrix module.

The paper also distinguishes the two 4-dimensional simple modules (W_1,W_2), and explains that the second 4D type is realized by the natural (SL_2(4)) action over \\(\\mathbb F_2\\). See the cited lemma for the precise hypotheses: this is not a classification of every 6D module with a fixed vector.

Source: <https://www.math.univ-paris13.fr/~bobol/aov3.pdf>, Appendix A, especially pp. 49–50 (PDF pp. 49–50).

## 2. Antipodal odd-sector test

For a 6D \\(\\mathbb F_2\\)-module (V) and a nonzero invariant vector (j\\in V), define
\\[
\\mathcal A_j=\\{c\\in V^*:c(j)=1\\},\\qquad |\\mathcal A_j|=32.
\\]
For each (g\\in A_5), let
\\[
\\Theta_j(g)=|\\{c\\in\\mathcal A_j:c\\circ g=c\\}|.
\\]
The multiplicity of either icosahedral 3D character is computed by its ordinary character inner product with \\(\\Theta_j\\). The two 3D characters have values (3,-1,0,\\varphi,\\varphi'\\) and (3,-1,0,\\varphi',\\varphi\\), with (\\varphi+\\varphi'=1\\).

## 3. Exact results

| Module | Identity (1 element) | Order 2 (15) | Order 3 (20) | Order 5 (24 total) |
|---|---:|---:|---:|---:|
| (\\mathbb F_2[A_5/D_{10}]) | 32 | 8 | 2 | 2 |
| (\\operatorname{Sym}_2(\\mathbb F_4)) | 32 | 8 | 2 | 2 |
| (\\operatorname{Sym}_2(\\mathbb F_4)^*) | 32 | 8 | 2 | 2 |

For the coset permutation module, (j=(1,1,1,1,1,1)). The cycle types on the six cosets are:
- identity: (1^6);
- involution: (1^2 2^2);
- order 3: (3^2);
- order 5: (1\,5).

A fixed covector is constant on cycles; its odd parity is the sum of the cycle length times its cycle value. This gives (32,8,2,2): for two 3-cycles, odd parity imposes one nontrivial linear equation on the two cycle values, leaving two solutions.

For the symmetric-matrix module, identify (A_5\cong SL_2(4)) and write a symmetric matrix as
\\[
M=\\begin{pmatrix}a&b\\b&c\\end{pmatrix},\\qquad a,b,c\\in\\mathbb F_4.
\\]
Use the congruence action (M\\mapsto gMg^T). The common fixed subspace is the 2D space (a=c=0), (b\\in\\mathbb F_4). Choose (j) to be the nonzero matrix with (b=1). Direct enumeration of the 60 elements of (SL_2(4)), using \\(\\mathbb F_4=\\mathbb F_2[t]/(t^2+t+1)\\), gives the table above. The dual action gives the same fixed-covector counts for the corresponding invariant (j).

For either 3D character the numerator is
\\[
32\\cdot3-15\\cdot8+12\\cdot2(\\varphi+\\varphi')
=96-120+24=0.
\\]
Thus all three modules have
\\[
\\boxed{m_3=m_{3'}=0.}
\\]

## 4. Interpretation and limits

- **PROVED within these explicit modules:** none of the three AOV indecomposable 6D modules contains either icosahedral 3D representation in its 32-dimensional antipodal odd-covector permutation module.
- This is stronger than testing only the split sums (W_i\\oplus\\mathbb F_2^2): it covers three non-split indecomposable examples singled out in the literature.
- **OPEN:** this does not classify every 6D \\(\\mathbb F_2[A_5]\\)-module with a nonzero fixed vector (j), nor every possible embedding (A_5\\to GL(6,2)) centralizing antipodal translation.
- The AOV list is conditional on \\(\\dim[x,V]=2\\) for involutions (x\\in A_5\\). We must not silently extend it beyond that hypothesis.
- No physical interpretation or canonical icosahedron–Q6 intertwiner is claimed.

## 5. Reproducibility

The accompanying script uses exact finite enumeration:
- all 60 even permutations on five letters and their six cosets modulo (D_{10});
- all 60 matrices in (SL_2(4));
- exact GF(4) arithmetic and bit-vector linear algebra over GF(2);
- no floating-point arithmetic.

Run:
```bash
python3 scripts/audits/q6_a5_aov_three_6d_modules.py
```


## 6. Correction record

The order-three coset count is **2**, not 0. For cycle type 3^2, a fixed covector has one bit on each cycle, and oddness requires their sum to be 1; there are exactly two solutions. The corrected script asserts this value. This correction does not change either 3D multiplicity because both icosahedral characters vanish on the order-three class.
