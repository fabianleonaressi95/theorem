# T298 — Exact orientation of the period-7 / period-5 rank-one channel

## Result

This note resolves the orientation left open in T296. For the fixed T277/T278 operators, the one-dimensional phase-1 eigenspace is on the **period-7 source side**. It is exactly the constant line

\[
E_{U_7}(1)=\ker C_7=\mathbb C\mathbf 1_7.
\]

The period-5 phase-1 eigenspaces are the target kernels \(\ker A_q\), for \(q=1,2\). T278 reports their dimensions as 72 and 174 **numerically**. T298 does not upgrade those multiplicities to exact certificates.

## Exact period-7 certificate

Write \(a=a_7\), where

\[
a^3+2a^2-a-1=0,\qquad a=\frac1{2\cos(2\pi/7)}>0,
\]

and

\[
C_7=\sum_{j=0}^6c_jP^j,\quad
c=(0,1,-(1+a),-a,a,1+a,-1).
\]

The coefficient sum is zero, so \(C_7\mathbf1_7=0\). Delete the last row and column of \(C_7\). The determinant of the resulting \(6\times6\) minor is

\[
\left(a^3-5a^2-8a-1\right)^2.
\]

Reducing modulo the minimal polynomial gives

\[
\left(a^3-5a^2-8a-1\right)^2
\equiv 49a(2a+1)\ne0.
\]

The last inequality follows from \(a>0\). Hence \(\operatorname{rank}C_7\ge6\); since its row sums vanish, its rank is exactly six and its kernel is exactly the constant line.

For the real skew-symmetric \(C_7\), \(I-C_7/2\) is invertible and

\[
U_7-I=(I-C_7/2)^{-1}C_7.
\]

Thus \(\ker(U_7-I)=\ker C_7=\mathbb C\mathbf1_7\), an exact result independent of numerical eigensolvers.

## Period-5 side and the intertwiner family

For the T278 period-5 Cayley convention,

\[
U_5^{(q)}=(I+i\kappa_5A_q)(I-i\kappa_5A_q)^{-1},
\]

where \(A_q\) is the real symmetric class average of the 90 \((4,1,1)\)-cycles in \(S_6\). Since \(\kappa_5\ne0\),

\[
U_5^{(q)}-I=(I-i\kappa_5A_q)^{-1}(2i\kappa_5A_q),
\]

so

\[
E_{U_5^{(q)}}(1)=\ker A_q.
\]

T278's numerical audit reports \(\dim\ker A_1=72\) and \(\dim\ker A_2=174\). These dimensions remain **NUMERICALLY REPORTED** until exact rational ranks of the integer class-average numerators are certified.

Because the period-7 phase has simple spectrum in the T278 numerical audit and the only common phase is 1, each intertwiner is supported on the constant source line. With \(u=\mathbf1_7/\sqrt7\), every intertwiner has the form

\[
T_q=v u^*,\qquad v\in\ker A_q.
\]

Consequently the intertwiner space is naturally identified with \(\ker A_q\), and every nonzero intertwiner has rank one. The **source line is canonical**; the target vector \(v\) is not selected by the spectral comparison.

## Equivariance test still required

The constant vector is fixed by every permutation action on the seven source labels. If the chosen additional group action on the source fixes this line trivially, an equivariant rank-one map requires its target vector to be invariant in \(\ker A_q\). The next concrete test is therefore

\[
\dim (\ker A_q)^{H_3}
\quad\text{and, where appropriate,}\quad
\dim (\ker A_q)^{A_5}.
\]

These invariant dimensions have **not** been computed here. Nor does T298 claim that the standard Singer \(C_7\) embeds in the existing cubical automorphism group.

## Epistemic status

- **EXACT_CERTIFICATE:** \(\ker C_7=\mathbb C\mathbf1_7\), via the nonzero reduced minor.
- **EXACT_IDENTITY:** the phase-1 kernels of the Cayley transforms equal \(\ker C_7\) and \(\ker A_q\), respectively.
- **NUMERICALLY REPORTED (inherited from T278):** period-7 simple spectrum; target nullities 72 and 174; common-eigenvalue/intertwiner dimensions.
- **OPEN:** exact rational ranks/nullities of \(A_1,A_2\); H3/A5-invariant vectors in those kernels; a canonical target vector; an equivariant map; any D5-IV or physical coupling interpretation.
- **NOT CLAIMED:** a derivation of \(\alpha_{em}\).

## Reproduction

\`\`\`bash
python -m audits.t298_dh7_dh5_channel_orientation
python -m unittest tests.test_t298_dh7_dh5_channel_orientation -v
\`\`\`
