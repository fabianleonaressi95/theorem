# T279-bis — Period-5 Q6 operator restricted to the H3 degree-five sector

## Objective

Continue the already constructed T279–T288 representation-theoretic chain. The input is the merged PR #696 operator, not a newly selected class or a fitted parameter:

[
S_2=sum_{ginmathcal C_{(4,1,1)}subset S_6}ho_2(g),
qquad |mathcal C_{(4,1,1)}|=90,
]
acting on the 240-dimensional oriented square-cochain space (C^2(Q_6)). The normalized class average is (S_2/90).

T279 supplies an exact orbit intertwiner
[
T:mathbb Z[H_3]longrightarrow C_2(Q_6),qquad
H_3=A_5	imes C_2,quad |H_3|=120,
]
with 240 rows and 120 columns. Its image is an exact copy of the regular H3 module.

## Basis alignment and equivariance

The PR #696 cochain construction orders squares by oriented vertex cycles, whereas T279 orders them by coordinate axes and fixed bits. The audit converts each cycle to the unique ((	ext{axes},	ext{fixed bits})) descriptor and explicitly reorders the 240-dimensional matrix. It does not assume the two enumerations happen to coincide.

For each of the three H3 Coxeter generators, including the simultaneous complement of all six cube bits, it checks
[
P_h^{T}S_2P_h=S_2.
]
It then forms the exact integer Gram-pairing compression
[
M_{m DH}=T^TS_2T.
]

**Important:** (T) is not asserted to be orthonormal. Therefore (M_{m DH}) is a Gram-pairing compression, not an ordinary orthogonal compression and not a claim that the ambient spectrum is preserved.

The audit checks left-H3 invariance and reconstructs every entry from the identity row:
[
(M_{m DH})_{x,y}=c_{m DH}(x^{-1}y),
qquad c_{m DH}(g)=(M_{m DH})_{e,g}.
]
All (120^2) entries are checked exactly.

## The five-dimensional A5 sector

The degree-five irreducible representation is realized as the augmentation subspace of the permutation action of A5 by conjugation on its six Sylow-5 subgroups. The two central (C_2) characters give the (+) and (-) blocks:
[
B^{m DH}_{5,arepsilon}
=sum_{(p,b)in A_5	imes C_2}
c_{m DH}(p,b)(-1)^{arepsilon b}ho_5(p),
qquad arepsilonin{0,1}.
]

The audit compares these two exact (5	imes5) integer matrices with the existing T280 face-energy blocks in the same representation basis. It reports:
- the exact DH block and its trace;
- the central-projection scalar (operatorname{tr}(B)/5);
- whether the full block is scalar (central) or has a noncentral component;
- the exact commutator with the T280 face-energy block;
- modular rank certificates for the commutator, the noncentral residual, and the span of (I,B_{m face},B_{m DH}).

The five-dimensional irreducible representation and its (5	imes5) Fourier/multiplicity-space matrix are different objects. A scalar central projection is not interchangeable with the full noncentral block.

## Computed result

The exact audit and regression tests pass. In the unnormalized integer convention for (S_2), the degree-five blocks have:

| C2 sector | \\(\operatorname{tr} B_{5,\varepsilon}\\) | Central scalar of (S_2/90) | Scalar block? | Rank of (5B-(\operatorname{tr}B)I) mod 1,000,003 | Commutator rank mod 1,000,003 | Span dim \\(\langle I,B_{\rm face},B_{\rm DH}\rangle\\) mod 1,000,003 |
|---|---:|---:|---:|---:|---:|---:|
| (+) | (-801086) | (-400543/225) | no | 5 | 4 | 3 |
| (-) | (-1343278) | (-671639/225) | no | 5 | 4 | 3 |

The residual rank is full (5) modulo the prime, hence the corresponding rational (5\times5) block is rigorously non-scalar. The commutator has modular rank 4, so it is nonzero over \\(\mathbb Q\\); its exact rational rank is at least 4 (not asserted to equal 4). The three matrices (I,B_{\rm face},B_{\rm DH}) are linearly independent over \\(\mathbb Q\\), because their vectorized matrix rank is 3 modulo the prime.

**Interpretation:** the period-5 class-sum compression does not act as a scalar on either degree-five Fourier multiplicity block. Moreover, it does not commute with the T280 face-energy block in either (C_2) sector. The two operators therefore contribute independent directions in the three-dimensional span with the identity. This is the precise algebraic result; it is not yet a Cartan radial eigenvalue or a physical coupling.

The CI run on the PR head completed successfully: both audit scripts and both test modules passed. The earlier failed run was only the missing NumPy dependency; the workflow was corrected to install NumPy before execution.

## What this does not establish

- No identification of this finite Fourier block with the radial spectrum of (D_5^{IV}).
- No claim that the five-dimensional A5 representation is canonically embedded as a single preferred physical sector.
- No PSU–Anti-Twin, particle-mass, or fine-structure-constant interpretation.
- No claim that the compression preserves the ambient q=5 spectrum.

The D5 radial problem remains rank two, with the compact weighted Dirichlet spectrum treated separately. The output here is a finite exact comparison that may later be used to formulate a map to the Cartan problem.

## Reproduction

```bash
python -m pip install numpy
python -m audits.t279bis_dh5_cartan_restriction
python -m unittest tests.test_t279bis_dh5_cartan_restriction -v
```

## Epistemic ledger

| Claim | Status |
|---|---|
| Q6 q=2 class-sum construction | inherited from PR #696 |
| H3 invariance of the ambient class sum | tested by exact integer matrix identities |
| 120-dimensional compression and convolution reconstruction | exact integer certificate if audit passes |
| Degree-five Fourier blocks and T280 comparison | exact integer data if audit passes |
| Cartan (D_5^{IV}) spectral identification | OPEN |
| Physical interpretation | OPEN |
