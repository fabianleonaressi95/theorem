# GEOM-NARESSI-06G — DQI, GF(2^12), two Q6 channels and the Singer spread

**Purpose.** Identify the exact finite-field geometry inside the DQI instance and test whether its 12-bit symbols admit a canonical two-channel Q6 interpretation. This is a field/projective bridge, not yet a gate-level identification of the 192-edge Q6 CSS code with the DQI circuit.

## 1. DQI parameters and their actual meanings

The DQI paper (Khattar et al., arXiv:2510.10967) studies OPI over
\\[
F=\\mathbb F_{2^{12}},\\qquad q=4096,
\\]
with
\\[
m=q-1=4095,\\quad n=70,\\quad r=2016,\\quad t=35.
\\]
The dual code is Reed–Solomon \\(RS(4095,4025)\\), whose 70 syndrome symbols determine error patterns of weight at most 35. Each syndrome symbol is a 12-bit element of F, so the 70 syndrome registers contain 840 input qubits.

Keep the meanings distinct:
- \\(m=4095\\) is the number of nonzero field evaluation points.
- \\(n=70=2t\\) is the syndrome length/redundancy of the RS code.
- \\(r=2016\\) is the cardinality of each OPI allowed target set \\(F_i\\), not a coding-theory dimension.
- Numerically \\(2016=\\binom{64}{2}\\), but the paper defines r as target-set size. No K64 edge interpretation follows from this equality.
- \\(70=64+6\\) is also only a count identity here; the 70 syndrome symbols arise from the RS redundancy and correction radius, not from a proved split into 64 vertices plus six axes.

The exact `hybrid6-guard893` circuit matched to the log5 expected hash is 893 qubits, not 900; its run ledger and hash identity are recorded in GEOM-NARESSI-06E.

## 2. Exact quadratic tower decomposition

Use the published benchmark polynomial convention
\\[
p_{12}(z)=z^{12}+z^6+z^4+z+1
\\]
(encoded as `0x1053`) and primitive element \\(\\alpha=z\\). Let
\\[
\\beta=\\alpha^{65},\\qquad
t_0=\\alpha+\\alpha^{64},\\qquad
\\theta=\\alpha/t_0.
\\]
Exact arithmetic in \\(F=\\mathbb F_2[z]/(p_{12})\\) gives:
- \\(\\alpha\\) has multiplicative order 4095;
- \\(\\beta\\) has order 63 and minimal polynomial \\(x^6+x^5+1\\);
- \\(t_0\\in\\mathbb F_{64}^{\\times}\\);
- \\(\\theta+\\theta^{64}=1\\);
- \\(\\mu=\\theta^{65}=\\beta^4\\);
- \\(\\theta^2+\\theta+\\beta^4=0\\).

Thus
\\[
\\mathbb F_{2^{12}}=\\mathbb F_{64}(\\theta)
=\\{a+b\\theta:a,b\\in\\mathbb F_{64}\\}.
\\]
This is a quadratic extension of \\(\\mathbb F_{64}\\), hence an exact 6+6 bit decomposition of each DQI field symbol.

Choose the polynomial basis \\(1,\\beta,\\ldots,\\beta^5\\) for \\(\\mathbb F_{64}\\). In the benchmark's 12-bit polynomial basis, the 12 columns
\\[
(1,\\beta,\\beta^2,\\beta^3,\\beta^4,\\beta^5,
\\theta,\\theta\\beta,\\theta\\beta^2,\\theta\\beta^3,
\\theta\\beta^4,\\theta\\beta^5)
\\]
are represented by the following hexadecimal field elements:
\\[
\\begin{aligned}
&(001,18c,42c,523,64f,32b,\\
&\\quad 290,a44,f86,e0e,c12,9d2).
\\end{aligned}
\\]
The 12 columns have binary rank 12. They define an invertible linear change of basis, implementable by a CNOT network on each 12-qubit syndrome register.

In the tower coordinates, multiplication is
\\[
(a+b\\theta)(c+d\\theta)
=(ac+\\beta^4bd)+(ad+bc+bd)\\theta,
\\]
where all coefficients and products on the right are in \\(\\mathbb F_{64}\\), represented modulo \\(x^6+x^5+1\\). This is not componentwise multiplication: the cross terms and the \\(\\beta^4bd\\) term are essential.

The primitive element has pair coordinates
\\[
\\alpha=(0,54)_{64},
\\]
where `54` is hexadecimal `0x36` in the \\(\\beta\\)-basis. Multiplication by \\(\\alpha\\) is the explicit invertible matrix
\\[
M_\\alpha=
\\begin{pmatrix}
0&9\\\\
54&54
\\end{pmatrix}
\\in GL(2,64),
\\]
with entries in the \\(\\beta\\)-basis. It is a linear update of the two six-bit channels. Its projective action is the order-65 Singer cycle on \\(\\mathbb P^1(\\mathbb F_{64})\\).

## 3. The 4095 evaluation points form a Singer spread

Since \\(\\alpha\\) is primitive,
\\[
\\{\\alpha^j:0\\le j<4095\\}=\\mathbb F_{2^{12}}^{\\times}.
\\]
Under the tower decomposition this is exactly
\\[
\\mathbb F_{64}^2\\setminus\\{(0,0)\\},
\\]
the set of all nonzero ordered pairs of six-bit field elements. Hence the 4095 DQI evaluation points are not an arbitrary subset: they are all nonzero states of a pair of 64-state channels.

The scalar subgroup \\(\\mathbb F_{64}^{\\times}=\\langle\\beta\\rangle\\) has order 63. Its quotient in the multiplicative group has order
\\[
\\frac{4095}{63}=65.
\\]
The projective directions are the 65 points of
\\[
\\mathbb P^1(\\mathbb F_{64})
=\\{[a:b]:(a,b)\\ne(0,0)\\}.
\\]
There are 64 affine points \\([a:1]\\) and one point at infinity \\([1:0]\\). Every projective direction contains exactly 63 nonzero scalar representatives. The evaluation points partition as
\\[
\\mathbb F_{2^{12}}^{\\times}
=\\bigsqcup_{j=0}^{64}\\alpha^j\\mathbb F_{64}^{\\times}.
\\]
The class of \\(\\alpha\\) in \\(PGL(2,64)\\) has order 65 and acts regularly on \\(\\mathbb P^1(\\mathbb F_{64})\\): this is a Singer cycle. Equivalently, the 12-dimensional binary vector space is partitioned into 65 six-dimensional binary subspaces, each a copy of the 64-state Q6 vector space and each with 63 nonzero vectors. This is the Desarguesian spread of \\(PG(11,2)\\) into 65 copies of \\(PG(5,2)\\).

This is the precise finite-projective geometry hidden in the DQI evaluation domain:
- 64 states per six-bit channel;
- two channels, hence 4096 ordered pairs;
- remove the zero pair, leaving 4095 evaluation points;
- quotient by the 63 nonzero scalars of \\(\\mathbb F_{64}\\), leaving 65 projective directions;
- the multiplicative generator gives the order-65 Singer cycle.

The finite projective line \\(\\mathbb P^1(\\mathbb F_{64})\\) is not the real projective plane \\(\\mathbb{RP}^2\\), and its 65-point Singer orbit is not by itself the Möbiuson director loop or its \\(\\mathbb Z_2\\) monodromy. It is a finite-field projective structure that may be compared with the Naressi projective/infinity construction only after a separate map is defined.

## 4. What this does and does not connect to Q6

**Exact bridge:** every DQI 12-bit field symbol can be reversibly re-encoded as a pair of six-bit Q6 state labels. The 4095 evaluation points form the nonzero part of the two-channel state space, and their projective directions form \\(\\mathbb P^1(\\mathbb F_{64})\\) with its Singer cycle.

**Not yet established:**
1. that the two six-bit channels are the physical left/right channels of the Naressi construction, rather than a chosen finite-field basis;
2. that the 70 syndrome registers should be identified with 64 Q6 vertices plus six axes—their actual code-theoretic role is (n-k=70=2t);
3. that the target sets of size 2016 are the unordered pairs of 64 Q6 states—the numerical equality \\(2016=\\binom{64}{2}\\) does not establish this;
4. that the 192-edge CSS Pauli \\(S_4Z_L\\) from GEOM-NARESSI-06E is implemented by a gate sequence on the 893 DQI wires;
5. that the finite Singer cycle is the same monodromy as the real \\(\\mathbb{RP}^2\\) Möbiuson.

The basis change is linear and exact, so it can be inserted as a CNOT network before and after the field arithmetic. The nonlinear tower multiplication must then be compiled using the displayed formula and checked against the existing DQI field operations. This is a concrete route to a two-channel DQI implementation, but it is not a proof that the published 893-qubit candidate already uses the Q6 basis.

## 5. Exact audit and epistemic ledger

The standard-library audit is `scripts/audit_geom_naressi_06g_dqi_gf64_singer_spread.py`. It verifies:
- primitivity of \\(\\alpha\\), order 63 of \\(\\beta\\), and the two minimal polynomials;
- relative trace, tower constant and quadratic relation;
- rank 12 of the basis-change matrix;
- all 144 bilinear basis-product identities for the tower multiplication;
- the bijection \\(\\mathbb F_{2^{12}}\\leftrightarrow\\mathbb F_{64}^2\\);
- the 4095 nonzero evaluation points, 65 projective directions, 63 scalars per direction, and the order-65 Singer orbit.

Epistemic status:
- **EXACT_CERTIFICATE:** the 6+6 tower decomposition and the Desarguesian/Singer spread, conditional only on the stated benchmark polynomial convention.
- **PROVED from DQI task semantics:** (m=4095), (n=70), (r=2016), (b=12), and (t=35) have the code/OPI meanings stated in Section 1.
- **OPEN:** geometric identification of the two channels, the six-dimensional spread elements with the Naressi Q6 fibres, the 65 projective directions with the real oriented infinity, and the 192-edge CSS-to-DQI gate intertwiner.

## References

- T. Khattar et al., [Verifiable Quantum Advantage via Optimized DQI Circuits](https://arxiv.org/abs/2510.10967), especially the OPI parameters and the role of (r) as allowed-set size.
- K. Zhou, [The Reed–Solomon Decoder Inside DQI](https://kuanzhou.online/blog/dqi-reed-solomon-decoder/), for the benchmark polynomial convention (0x1053) and its finite-field arithmetic.
- Exact hashed DQI run ledgers are linked from GEOM-NARESSI-06E.
