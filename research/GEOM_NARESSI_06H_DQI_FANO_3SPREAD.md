# GEOM-NARESSI-06H — DQI field, Fano difference set D={0,1,3} and the 585-plane spread

**Central result.** The 12-bit DQI field contains a canonical GF(8) subfield whose seven nonzero elements form the Fano plane. Under the standard cyclic labeling of those seven points, the line is exactly the user's Fano difference set (D=\{0,1,3\}\). The 4095 DQI evaluation points partition into 585 copies of this Fano plane, forming the Desarguesian 3-spread of (PG(11,2)).

This is an exact finite-field incidence bridge. It is not yet a physical identification of the 192-edge Q6 CSS code or the real Möbiuson.

## 1. The DQI target set is exactly a two-channel Q6 bilinear relation

The DQI paper defines, for \\(n=2k\\), the Maiorana–McFarland target
\[
S_k=\{(x,y)\in\mathbb F_2^k\times\mathbb F_2^k:
\langle x,y\rangle=1\}.
\]
For the challenge instance \\(k=6\\). Each channel is therefore a six-bit vector, i.e. one of the 64 states of the Q6 vertex set (V=\mathbb F_2^6). The base target is exactly
\[
S_6=\{(x_L,x_R)\in V_L\times V_R:
x_L\cdot x_R=1\}.
\]
For every nonzero \\(x_L\\), exactly 32 of the 64 right-channel states have odd dot product, while \\(x_L=0\\) contributes none. Hence
\[
|S_6|=(64-1)\cdot32=2016=r.
\]
This is the actual meaning of \\(r=2016\\), not the set of unordered pairs counted by \(\binom{64}{2}\), despite the numerical equality.

Equivalently, on the 12-dimensional binary label space define
\[
q(x_L,x_R)=x_L\cdot x_R.
\]
This is a hyperbolic quadratic form; its polar form is the standard symplectic pairing
\[
\omega((x,z),(x',z'))=x\cdot z'+x'\cdot z.
\]
Under the standard six-qubit Pauli-label convention \(X^{x}Z^{z}\), \\(q(x,z)\\) is the parity of the number of Y factors. Thus \\(S_6\\) is the odd-Y-parity subset of the six-qubit Pauli-label space. This is an algebraic label-space interpretation, not a claim that the DQI circuit is physically a six-qubit Q6 code.

The paper's Twisted Bent Target OPI construction uses invertible linear images of this base set for the individual constraints. Our nested tower basis below is a concrete choice of the 12-bit \(\phi\) coordinates in which the two six-bit channels are explicit. The actual per-evaluation-point linear maps can scramble the fixed Fano spread; their exact input data must be recovered before asserting that every transformed target preserves the same incidence.

## 2. The GF(8) subfield and the Fano line

Use the benchmark field
\[
F=\mathbb F_2[z]/(z^{12}+z^6+z^4+z+1),
\]
with \(p_{12}=0x1053\) and primitive element \(\alpha=z\). Define
\[
\beta=\alpha^{65},\qquad
\gamma=\beta^9=\alpha^{585}.
\]
Then:
- \(\beta\) has order 63 and generates the unique \(\mathbb F_{64}^{\times}\);
- \(\gamma\) has order 7 and generates the unique \(\mathbb F_8^{\times}\);
- \(\gamma^3+\gamma+1=0\), hence \(\gamma^3=\gamma+1\).

Label the seven Fano points by exponents
\[
P_j=\gamma^j,\qquad j\in\mathbb Z/7.
\]
The triple
\[
\{P_0,P_1,P_3\}=\{1,\gamma,\gamma^3\}
\]
is a line because \(1+\gamma=\gamma^3\). Its exponent set is exactly
\[
D=\{0,1,3\}.
\]
The seven cyclic translates
\[
D+k=\{k,k+1,k+3\}\pmod 7
\]
are the seven lines of the Fano plane. Every unordered pair of points occurs in exactly one translate. Thus the cyclic \((7,3,1)\) difference set used in the Naressi Fano incidence is realized literally by the multiplicative group of the DQI subfield GF(8), under the standard exponent labeling.

## 3. Nested tower and four Fano coordinates per DQI symbol

The field tower is
\[
\mathbb F_2
\subset \mathbb F_8
\subset \mathbb F_{64}
\subset \mathbb F_{4096}.
\]
A concrete nested basis is obtained as follows.

Let
\[
\delta=\frac{\beta}{\beta+\beta^8},\qquad
\nu=\delta^9=1+\gamma+\gamma^2.
\]
Exact arithmetic gives
\[
\delta+\delta^8=1,\qquad
\delta^2+\delta+\nu=0,\qquad
\beta=\nu\delta.
\]
Hence \(\mathbb F_{64}=\mathbb F_8(\delta)\). From GEOM-NARESSI-06G, let
\[
\theta=\frac{\alpha}{\alpha+\alpha^{64}},
\qquad
\theta^2+\theta+\beta^4=0.
\]
Then \(F=\mathbb F_{64}(\theta)\), and every DQI field element has a unique expression
\[
x=(a+b\delta)+(c+d\delta)\theta,
\qquad a,b,c,d\in\mathbb F_8.
\]
Each of \(a,b,c,d\) is a 3-bit word. Thus a 12-bit field symbol is four Fano coordinates, or equivalently two 6-bit Q6 labels:
\[
(a,b)\in\mathbb F_8^2\cong\mathbb F_{64},
\qquad
(c,d)\in\mathbb F_8^2\cong\mathbb F_{64}.
\]
This is the exact additive decomposition into two Q6-sized channels. Field multiplication is the nested tower multiplication, not componentwise multiplication.

In the 12-bit polynomial basis, the columns of the nested basis
\[
(1,\gamma,\gamma^2,\delta,\delta\gamma,\delta\gamma^2,
\theta,\theta\gamma,\theta\gamma^2,
\theta\delta,\theta\delta\gamma,\theta\delta\gamma^2)
\]
are
\[
(001,3a9,4ae,3ef,46a,609,290,08e,6da,9d0,6d8,54c)_{16}.
\]
They have binary rank 12. A verified Gaussian-elimination decomposition gives a 63-CNOT network mapping each 12-bit polynomial-basis word to its four 3-bit GF(8) coordinates. Applying it to the 70 syndrome registers costs 4410 CNOTs for this one-way basis conversion. This is a concrete reversible encoding change, not a compilation of the nonlinear decoder.

## 4. The 4095 evaluation points are 585 Fano planes

The DQI Reed–Solomon evaluation domain is
\[
F^*=\{\alpha^j:0\le j<4095\}.
\]
Since \(\gamma=\alpha^{585}\), partition the points by
\[
\Pi_r=\{\alpha^{r+585k}:0\le k<7\},
\qquad 0\le r<585.
\]
Each block is
\[
\Pi_r=\alpha^r\{1,\gamma,\gamma^2,\ldots,\gamma^6\},
\]
the seven nonzero points of the 3-dimensional binary subspace \(\alpha^r\mathbb F_8\). Multiplication by \(\alpha^r\) is \(\mathbb F_2\)-linear, so it preserves the Fano line triples:
\[
\{\alpha^r\gamma^k,
\alpha^r\gamma^{k+1},
\alpha^r\gamma^{k+3}\},
\qquad k\in\mathbb Z/7.
\]
These are precisely the seven translates of D in each block.

There are
\[
\frac{2^{12}-1}{2^3-1}=\frac{4095}{7}=585
\]
blocks, and they are pairwise disjoint away from zero. Equivalently, the blocks are the points of \(\mathbb P^3(\mathbb F_8)\), whose cardinality is 585. The quotient
\[
\mathbb F_{4096}^{\times}/\mathbb F_8^{\times}
\]
is cyclic of order 585, generated by the class of \(\alpha\): this is a Singer cycle on \(\mathbb P^3(\mathbb F_8)\). Therefore the DQI evaluation domain is a Desarguesian 3-spread of \(PG(11,2)\) into 585 Fano planes.

For the base Q6 target set (S_6), the nested coordinates write
\\[
q(a,b,c,d)=a\\cdot c+b\\cdot d,
\\]
where each of (a,b,c,d) is a 3-bit word. Its intersection with the 585 Fano planes has the exact distribution
\\[
N_0=45,\\quad N_2=180,\\quad N_4=252,\\quad N_6=108,
\\]
where (N_j) counts Fano planes containing exactly j points of (S_6). The weighted sum is (0\\cdot45+2\\cdot180+4\\cdot252+6\\cdot108=2016). Among the 252 planes with four points in (S_6), the three complementary q=0 points form a Fano line in 60 cases and a non-collinear triple in 192 cases. This intersection statistic is exact for the displayed nested basis and the base set (S_6); the per-constraint random linear maps in TBT-OPI can change it relative to the fixed spread.

The earlier 65-point \(\mathbb P^1(\mathbb F_{64})\) description is the coarser level: each of its 65 directions contains 9 Fano planes, since \(63/7=9\). Thus
\[
4095=65\cdot9\cdot7.
\]

## 5. What is now genuinely connected

- The DQI field symbol \(\mathbb F_{2^{12}}\) is exactly two 6-bit Q6 state labels.
- Each 6-bit Q6 label is exactly two 3-bit GF(8) coordinates.
- The seven nonzero GF(8) values are the seven points of a Fano plane.
- The user's cyclic Fano difference set \(D=\{0,1,3\}\) is the line \(\{1,\gamma,\gamma^3\}\).
- The 4095 DQI evaluation points partition into 585 such Fano planes, and the primitive field element generates their Singer cycle.

This is substantially stronger than a numerical count match: it is an explicit field embedding, basis change, incidence structure and projective orbit.

## 6. Boundaries that remain open

1. **Q6 physical identification:** map the four GF(8) coordinate blocks to the user's two geometric channels and their Fano fibres, including the exact E–N–Z orientation convention.
2. **CSS/DQI gate intertwiner:** the existing 192-edge Pauli \(S_4Z_L\) remains to be embedded into the 893-wire DQI circuit. The 63-CNOT basis transform only re-encodes each 12-bit field symbol.
3. **Möbiusons:** the finite projective Singer cycle on \(PG(3,8)\) is not automatically the real \(\mathbb{RP}^2\) director monodromy.
4. **DQI parameters:** (n=70=2t) is the RS syndrome length; (r=2016) is the OPI allowed-set size. Although \(2016=\binom{64}{2}\), no pair-incidence interpretation has been proved.

## 7. Exact audit and epistemic ledger

The standard-library audit is `scripts/audit_geom_naressi_06h_dqi_fano_3spread.py`. It verifies:
- the GF(8) subfield and \(\gamma^3+\gamma+1=0\);
- the cyclic difference-set lines \(D+k\), all seven line sums, and all 21 point-pairs;
- the nested GF(8)/GF(64)/GF(4096) tower and rank-12 basis;
- the 63-CNOT basis conversion on all 4096 field elements;
- the partition of the 4095 evaluation points into 585 Fano planes and all line incidences;
- the order-585 Singer quotient.

Status:
- **EXACT_CERTIFICATE:** the DQI field's GF(8) subfield realizes the Fano difference set D={0,1,3}; the 4095 evaluation points form the 585-plane Fano spread.
- **EXACT_CERTIFICATE (basis-dependent):** the four 3-bit coordinates and the 63-CNOT change of basis for polynomial (0x1053).
- **OPEN:** the physical Q6 channel identification, the Q6 CSS-to-DQI gate intertwiner, and any identification with real Möbiuson monodromy.

## References

- T. Khattar et al., [Verifiable Quantum Advantage via Optimized DQI Circuits](https://arxiv.org/abs/2510.10967).
- K. Zhou, [The Reed–Solomon Decoder Inside DQI](https://kuanzhou.online/blog/dqi-reed-solomon-decoder/), for the (0x1053) benchmark field convention.
- GEOM-NARESSI-06G for the intermediate GF(64) tower and 65-point Singer spread.
