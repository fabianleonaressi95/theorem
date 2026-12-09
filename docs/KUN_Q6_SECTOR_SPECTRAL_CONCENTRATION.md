# K'un-referenced Q6 sector decomposition: exact mixed-sector concentration audit

**Status:** exact finite-dimensional result; numerical implementation is an independent reproducibility check. This is a graph-theoretic result, not a physical-dynamics claim.

## 1. Convention and partition

Encode yin by 0 and yang by 1. Write a hexagram as \(x=(L,U)\in\mathbb F_2^3\times\mathbb F_2^3\), with lower trigram \(L\) and upper trigram \(U\). K'un (坤), six yin lines, is \(K=(000,000)\). Let \(T^*=\mathbb F_2^3\setminus\{000\}\). Define
\[
\mathcal C=\{(0,0)\},\quad
\mathcal L=T^*\times\{0\},\quad
\mathcal U=\{0\}\times T^*,\quad
\mathcal M=T^*\times T^*.
\]
Then \(\mathbb F_2^6=\mathcal C\sqcup\mathcal L\sqcup\mathcal U\sqcup\mathcal M\) and \(64=1+7+7+49\). Single-line flips give \(Q_6=Q_3\square Q_3\), with 64 vertices, degree 6 and 192 edges.

## 2. Global eigenspaces and compression

The adjacency eigenvalues are \(\lambda_k=6-2k\), with multiplicity \(m_k=\binom6k\), for \(k=0,\ldots,6\). The combinatorial Laplacian \(6I-A\) has eigenvalues \(2k\).

For each \(k\), normalized Walsh characters
\[
q_S(x)=\frac{(-1)^{\sum_{i\in S}x_i}}{8},\qquad |S|=k
\]
form an orthonormal basis of the \(\lambda_k\)-eigenspace. Let \(Q_k\) contain these columns and let \(D_M\) be the coordinate projector onto the 49 mixed vertices. The compressed operator is
\[
C_{M,k}=Q_k^T D_M Q_k,
\]
representing \(P_kP_MP_k\) on the global eigenspace. Its eigenvalues lie in \([0,1]\).

## 3. Exact compressed spectra

Multiplicities are in parentheses.

| k | dimension | Spectrum of \(C_{M,k}\) |
|---:|---:|---|
| 0, 6 | 1 | \(49/64\) (1) |
| 1, 5 | 6 | \(1/2\) (1), \(19/32\) (1), \(7/8\) (4) |
| 2, 4 | 15 | \(1/2\) (1), \(1\) (4), \(7/8\) (4), \(5/8\) (4), \((63-\sqrt{385})/128\) (1), \((63+\sqrt{385})/128\) (1) |
| 3 | 20 | \(1/4\) (1), \(1/2\) (1), \(3/4\) (1), \(13/16\) (1), \(5/8\) (8), \(1\) (8) |

Each row's multiplicities sum to \(\binom6k\). The \(k\) and \(6-k\) spectra agree by bit-complement symmetry.

## 4. Exact moments, rank and IPR

Vertex transitivity gives
\[
\operatorname{Tr}(C_{M,k})=\frac{49}{64}\binom6k.
\]
The second moments, ranks and normalized concentration index
\[
\mathrm{IPR}_{M,k}=\frac{\operatorname{Tr}(C_{M,k}^2)}
{\operatorname{Tr}(C_{M,k})}
\]
are:

| k | rank | Tr(C) | Tr(C²) | IPR |
|---:|---:|---:|---:|---:|
| 0, 6 | 1 | 49/64 | 2401/4096 | 49/64 |
| 1, 5 | 6 | 147/32 | 3753/1024 | 1251/1568 |
| 2, 4 | 15 | 735/64 | 38529/4096 | 12843/15680 |
| 3 | 20 | 245/16 | 3241/256 | 463/560 |

All compressed operators have full rank. The IPR is a summary of the compressed eigenvalue distribution, not a probability and not evidence of physical localization.

## 5. Interpretation and limits

1. The first-moment sector weight is uniform per vertex: \(\operatorname{Tr}(P_\alpha P_k)=n_\alpha\binom6k/64\). This follows from vertex transitivity.
2. The compressed spectra contain information not visible in the trace. Some global eigenspace directions have mixed-sector weight exactly 1: multiplicity 4 for \(k=2,4\), and multiplicity 8 for \(k=3\).
3. The mixed sector is not invariant under the full adjacency operator; edges connect it to lower and upper sectors.
4. These are concentration weights of global adjacency eigenspaces relative to a coordinate subset. Any physical, informational, financial or biological interpretation requires a separately specified generator, state, observable and validation.

## 6. Reproduction

Run:
    python audits/kun_q6_mixed_compression.py
    pytest -q tests/test_kun_q6_mixed_compression.py

The script uses NumPy for symmetric eigensolvers and exact rational arithmetic for the first two moments. The symbolic spectra above are checked numerically to tolerance \(10^{-8}\).
