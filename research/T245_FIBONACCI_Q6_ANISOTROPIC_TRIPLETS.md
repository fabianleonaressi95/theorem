# T245 — Fibonacci compositions, Q6 hexagrams, and archived anisotropic triplets

**Status:** `EXACT_CERTIFICATE` for the finite combinatorial layer; `OPEN` for the archive transporter result until the two hash-identified bundles are replayed with the command below. This note deliberately separates a combinatorial involution from a physical or group-theoretic Anti-Twin symmetry.

## 1. Compositions by 1 and 2

Let \(\mathcal C_n\) be the ordered compositions of \(n\) with parts 1 and 2. Then
\[
|\mathcal C_n|=|\mathcal C_{n-1}|+|\mathcal C_{n-2}|=F_{n+1},
\]
with \(|\mathcal C_1|=1\), \(|\mathcal C_2|=2\). For \(1\le n\le13\), the counts are
\[
1,2,3,5,8,13,21,34,55,89,144,233,377.
\]

A composition is encoded by a length-`n-1` boundary word: bit 1 marks a cut, bit 0 means that the adjacent unit cells remain in the same part of length 2. The condition is that no two zeros are adjacent.

## 2. The exact (n=7) identification with 21 hexagrams

For $n=7$, the boundary word has six bits. Thus
\[
\mathcal C_7 \longleftrightarrow
\{b\in\{0,1\}^6: b_i b_{i+1}\ne00\},
\qquad |\mathcal C_7|=21.
\]
This is a bijection, not merely a count coincidence. Splitting \(b=(A_1A_2A_3\mid B_1B_2B_3)\) yields two trigram blocks. The interface condition is also required: \(A_3,B_1\) cannot both be zero.

## 3. Reversal involution

Define \(\iota(b_1,\ldots,b_6)=(b_6,\ldots,b_1)\). It preserves the no-`00` condition and satisfies \(\iota^2=1\). Direct enumeration gives three fixed words:
\[
011110,\quad101101,\quad111111.
\]
Burnside therefore gives
\[
|\mathcal C_7/\langle\iota\rangle|=(21+3)/2=12.
\]
The 12 orbits are emitted by the executable certificate.

In trigram notation,
\[
(A,B)\mapsto(\operatorname{rev}(B),\operatorname{rev}(A)).
\]
For \(P=\begin{psmallmatrix}0&0&1\0&1&0\1&0&0\end{psmallmatrix}\), the discrete sign tensors
\[
v_A=2A-\mathbf1,\quad v_B=2B-\mathbf1,
\]
\[
D_A=v_Av_A^T-I,\quad D_B=v_Bv_B^T-I,\quad C_{AB}=v_Av_B^T
\]
obey
\[
D_A(\iota b)=PD_B(b)P^T,\quad
D_B(\iota b)=PD_A(b)P^T,\quad
C_{AB}(\iota b)=PC_{AB}(b)^TP^T.
\]
There are 20 distinct ordered tensor signatures among the 21 words; the sole collision is `010101` and `101010`, caused by simultaneous sign reversal of both trigram vectors. Five words have a tensor signature fixed by reversal (this is not the same as being a fixed word).

## 4. Application to the actual archived Q6 triplets

The repository already contains an exact stabilizer certificate for the archive-defined frames:
- \(J_A,J_B\in\mathbb R^{188\times3}\);
- \(Z_A=Q_tJ_A, Z_B=Q_tJ_B\) are nodal displacement frames;
- the corrected edge frames are \(Y_s=B_1Z_s\), where
\[
(B_1u)_e=\tfrac12(u_i+u_j)\cdot(X_j-X_i).
\]
- the induced Q6-adjacency-preserving subgroup has order 16 and is isomorphic to \(D_8\times C_2\);
- the exact stabilizers of \(Z_A,Z_B,[Z_A|Z_B],Y_A,Y_B,[Y_A|Y_B]\) are all trivial for the stored binary64 arrays interpreted as exact dyadic rationals.

The already committed source-level archive audit reports
\\[
\\operatorname{spec}(J_A^TK_0J_A)=(0.5,0.6,0.7),\\qquad
\\operatorname{spec}(J_B^TK_0J_B)=(0.8,0.9,1.0).
\\]
For both restrictions, the traceless anisotropy has
\\(\\operatorname{tr}(D^2)\\simeq0.02\\) and determinant numerically near zero. The source cross-energy block has Frobenius norm about \\(5.70\\times10^{-16}\\) in the historical archive audit. These are source-`K0` diagnostics only; the old FEEC values in that historical report are explicitly superseded because of the former nodal/edge identification error.

A trivial stabilizer does **not** answer whether some group element maps \(V_A\) to \(V_B\). T245 therefore adds a separate exact transporter test for all 16 group elements, in both directions and in both nodal and corrected edge representations. It solves
\[
D_g Z_A=Z_B R_g
\quad\text{or}\quad
T_g Y_A=Y_B R_g
\]
over the rationals, and checks the full matrix residual exactly. The reverse directions are tested independently. The coefficient matrices \(R_g\), if any, are recorded.

The physical archive tensors are also computed directly from the actual matrices:
\[
H_A=J_A^TK_0J_A,\quad H_B=J_B^TK_0J_B,
\quad C_{AB}^{(K_0)}=J_A^TK_0J_B.
\]
Their traceless parts, eigenvalues, \(\operatorname{tr}(D^2)\), determinants, and cross-energy block are emitted. No arbitrary identification of the six-bit sign tensors with the archived physical tensors is imposed.

## 5. Reproduction

The archive-backed run requires the same two input bundles used by the existing exact stabilizer audit:

```bash
python scripts/audit_t245_fibonacci_q6_triplets.py \
  --rgs-bundle 188D_FINAL_BUNDLE.zip \
  --a13-bundle A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip \
  --output reports/T245_FIBONACCI_Q6_TRIPLETS_2026-12-10.json
```

The combinatorial certificate can be run without archives:

```bash
python scripts/audit_t245_fibonacci_q6_triplets.py
```

**Epistemic boundary:** the six-bit involution is an exact combinatorial symmetry. It becomes a symmetry of the archived anisotropic triplets only if the exact transporter sets are nonempty. Even then, it is a finite (O_h^{16}) representation statement, not by itself a physical PSU/Anti-Twin theorem or continuum result.
