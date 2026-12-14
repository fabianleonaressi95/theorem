# RGS fourth moment versus the Q6 nonlocal filter

**Status: CONDITIONAL / NUMERIC.** This note couples the hash-checked 64-site RGS seed fourth moment (S.4) to a graph filter through an explicitly declared product labelling. It does not assert that this labelling is the unique physical Q6 embedding.

## 1. The actual fourth moment

The seed coordinates are loaded from `src/rgs_seed_64_reconstruction.py`. The raw moments are
[
M^{(2)}_{ij}=\sum_{n=1}^{64}x_{n,i}x_{n,j}=80\delta_{ij},\qquad
M^{(4)}_{ijkl}=\sum_{n=1}^{64}x_{n,i}x_{n,j}x_{n,k}x_{n,l}.
]
The archived numerical values are
[
M^{(4)}_{xxxx}=195.9872446501,\quad
M^{(4)}_{xxyy}=70.5968663330,\quad c=67.4361954632.
]
The fully symmetric trace-free residual is
[
R_{ijkl}=M^{(4)}_{ijkl}
-c(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}).
]
Its induced operator on (\operatorname{Sym}_0(3)) has eigenvalues
[
-9.48201261\ (2),\qquad +6.32134174\ (3),
]
corresponding to (E_g\oplus T_{2g}).

## 2. A declared 64-site-to-Q6 labelling

The seed loader lists eight orbit representatives and, within each, eight sign triples. We declare
[
n=8i+j,
]
where (i\in\{0,\ldots,7\}) is the representative index and (j\in\{0,\ldots,7\}) is the lexicographic sign index. Both indices are interpreted as 3-bit labels. This makes the 64 sites a product-labelled (Q_3\square Q_3) set. This is a reproducible convention, not a proof that the archived seed ordering is the physically intended Q6 edge adjacency.

The graph Laplacian is (L_6=L_3\otimes I+I\otimes L_3), and the proposed filter is
[
H_\mu=e^{-L_6/\mu^2}\left(I+\frac{L_6}{60\mu^2}+\frac{L_6^2}{120\mu^4}\right).
]
The four product projectors have dimensions (1,7,7,49). Since (H_\mu) is a function of (L_6), it commutes with all four projectors exactly (up to floating-point residual).

## 3. Lift the fourth moment to node functions

Choose a Frobenius-orthonormal basis (Q_a), (a=1,\ldots,5), of (\operatorname{Sym}_0(3)=E_g\oplus T_{2g}). Define the evaluation map
[
B_{na}=x_n^TQ_ax_n\quad (B\in\mathbb R^{64\times5}).
]
This is the explicit bridge from the 3D fourth-moment constitutive sector to scalar functions on the 64 seed sites. The map has rank five and no constant component, since (M^{(2)}=80I).

For the declared ordering and \(\mu=1\), the squared Frobenius norm of the evaluation map is distributed across the product sectors as
[
(0,\ 0.37187856597,\ 0.42662092823,\ 0.20150050580)
]
for dimensions (1,7,7,49), respectively. Thus the five-dimensional sampled STF space is not itself one of the (1+7+7+49) blocks.

## 4. Invariance fails, but the compressed intertwining survives

The full node filter does **not** preserve \(\operatorname{im}B\). The relative leakage
[
\frac{\|(I-P_B)H_1P_B\|_F}{\|H_1P_B\|_F}
=0.44044538897
]
is substantial. Therefore it would be incorrect to claim that the 5D fourth-moment evaluation space is an invariant Q6 subspace.

The metric/Galerkin compression
[
C=(B^TB)^{-1}B^TH_1B
]
is symmetric in the chosen orthonormal STF coordinates. Its eigenvalues are
[
0.0155281961,\ 0.0155281961,\ 0.0157346688,\
0.0487758,\ 0.13723133
]
(the last two form the (E_g) block; the first three form (T_{2g}), subject to the basis ordering). More importantly, for the seed anisotropy operator (A_R(Q)=R:Q),
[
\frac{\|CA_R-A_RC\|_F}{\|C\|_F\|A_R\|_F}
\simeq 1.27\times10^{-15}.
]
The compressed filter respects the (E_g\oplus T_{2g}) splitting, but this commutation does not repair the 44% leakage of the full 64-node operator.

## 5. Interpretation and limits

- **NUMERICALLY VERIFIED:** seed fourth-moment tensor decomposition and its (E_g/T_{2g}) operator spectrum, as recorded in S.4.
- **NUMERICALLY VERIFIED under the declared labelling:** Q6 product filter, its (1+7+7+49) invariant projectors, sampled STF evaluation rank, leakage, and compressed commutator.
- **CONDITIONAL:** the chosen identification of the seed's orbit/sign ordering with the two Q3 factors.
- **OPEN:** prove the product labelling is geometrically/canonically compatible with the user's Q6 embedding; derive the filter from the Frolov field operator rather than treating it as a graph-level ansatz; identify the compressed map with a physical PSU/Anti-Twin constitutive law; continuum and Lorentzian field equations.

Companion implementation: `scripts/audit_rgs_q6_fourth_moment_filter.py`; test: `tests/test_rgs_q6_fourth_moment_filter.py`.
