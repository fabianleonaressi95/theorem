# T316 — Fano, nonzero trigrams, and the seven sign copies in Q6

**Status:** exact finite incidence certificate plus reuse of the existing exact Q6 character certificate. A canonical identification of the two seven-element structures is not established.

## 1. Fano plane as the seven nonzero binary trigrams

Let
\[
\mathbb F_8=\mathbb F_2[\alpha]/(\alpha^3+\alpha+1).
\]
Since \(\alpha^3=\alpha+1\), the powers \(1,\alpha,\ldots,\alpha^6\) are the seven nonzero vectors of the three-dimensional binary vector space, in the basis \((1,\alpha,\alpha^2)\).

Using bit masks (bit 0 = coefficient of 1, bit 1 = coefficient of \(\alpha\), bit 2 = coefficient of \(\alpha^2\)), the cyclic order is
\[
(1,2,4,3,6,7,5),
\]
or, as three-bit words,
\[
001,010,100,011,110,111,101.
\]

The relation \(1+\alpha+\alpha^3=0\) shows that the difference set \(D=\{0,1,3\}\subset\mathbb Z/7\mathbb Z\) defines a Fano line. Its seven translates
\[
D+k=\{k,k+1,k+3\}\pmod 7
\]
are the seven lines. The audit checks that every line is a zero-sum triple in \(\mathbb F_2^3\), each point occurs on three lines, and every pair of distinct points occurs on exactly one line. Thus the Fano incidence structure is explicitly realized on the seven nonzero trigrams. This is an incidence/bijection, not a field isomorphism \(\mathbb F_7\cong\mathbb F_2^3\).

## 2. The Q6 sign sector

The preceding exact T316 character audit gives
\[
\dim_{\mathbb Q}\operatorname{Hom}_{S_4}
(\operatorname{sgn},H_2(Q_6^{(2)};\mathbb Q))=7,
\qquad \dim H_2=111.
\]
This bridge audit imports and reruns that existing certificate rather than duplicating its character calculation.

Write the sign-isotypic component as
\[
H_2(Q_6^{(2)};\mathbb Q)_{\rm sgn}
\cong \operatorname{sgn}\otimes M,
\qquad \dim_{\mathbb Q}M=7.
\]
Here \(M=\operatorname{Hom}_{S_4}(\operatorname{sgn},H_2)\) is the multiplicity space.

## 3. What is and is not identified

On the entire sign-isotypic component, every \(g\in S_4\) acts as
\[
g\cdot(v\otimes m)=\operatorname{sgn}(g)v\otimes m.
\]
Therefore the given \(S_4\)-action acts trivially on the multiplicity space \(M\). It does not select seven distinguished lines, an ordering of those lines, or a Fano incidence relation among them. Every rational line in \(M\) is \(S_4\)-stable. The commutant on \(M\) contains \(\operatorname{GL}(M)\), so a basis can be changed without changing the \(S_4\)-module structure.

Consequently:
- **PROVED / EXACT_CERTIFICATE:** seven nonzero trigram vectors form the seven Fano points, with the cyclic difference-set incidence.
- **EXACT_CERTIFICATE:** the Q6 rational second homology contains seven copies of the sign representation.
- **NOT PROVED:** a canonical bijection between Fano points and the seven sign copies.
- **NOT PROVED:** the seven Fano lines act as relations among the seven sign copies.
- **OPEN:** find additional structure (a compatible larger symmetry action, a natural operator algebra, or geometrically defined cycles/projectors) that acts nontrivially on \(M\) and could select a Fano structure.

The existing tetrahedral-boundary chain map gives one explicit nonzero sign line. It does not by itself canonically produce the other six lines or Fano incidence.

## 4. Reproducibility

From the repository root, run:
- python3 scripts/audits/t316_fano_trigram_sign_seven_bridge.py
- python3 -m unittest discover -s tests -p "test_t316_fano_trigram_sign_seven_bridge.py" -v

Only the Python standard library is used. The existing Q6 multiplicity audit is rerun as a dependency.
