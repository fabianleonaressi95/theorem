# T278 — Period-7 / period-5 intertwiner audit on Q6

**Status:** spectral obstruction for the fixed operators; a rank-one phase-1 channel survives in cochain degrees 1 and 2. This is not a full Fano-to-Q6 intertwiner and not a derivation of the fine-structure constant.

## 1. Existing constructions used — no restart

This audit takes the two operators as already defined:

- **Period 7 / T277:** the Singer/Fano circulant skew generator
  \[
  C_7=\sum_{j=0}^6c_jP^j,\qquad
  c=(0,1,-(1+a_7),-a_7,a_7,1+a_7,-1),
  \]
  with (a_7=1/(2\cos(2\pi/7))), and its real Cayley phase
  \[
  U_7=(I-C_7/2)^{-1}(I+C_7/2).
  \]
- **Period 5 / PR #696:** (A_q) is the central average of the 90 four-cycles of cycle type ((4,1,1)) in (S_6), acting on oriented cubical cochains:
  \[
  A_q=\frac1{90}\sum_{g\in\mathcal C_{(4,1,1)}}\rho_q(g),
  quad q=0,1,2.
  \]
  The period-5 phase is
  \[
  U_5^{(q)}=(I+i\kappa_5A_q)(I-i\kappa_5A_q)^{-1},
  quad
  \kappa_5=\frac{\sqrt{10-2\sqrt5}-2}{\sqrt5-1}.
  \]
  PR #696 verifies the induced actions on (C^0,C^1,C^2), the coboundary relations, Hermiticity and unitarity.

The cochain dimensions are (64,192,240). The two Cayley conventions are intentionally retained as defined in their source audits; no parameter is silently adjusted to force matching.

## 2. Intertwiner equation and spectral test

For a linear map (T_q:\mathbb C^7\to C^q(Q6;\mathbb C)), the desired relation is
\[
U_5^{(q)}T_q=T_qU_7.
\]
Both operators are normal/unitary. Hence a nonzero matrix block of (T_q) can connect only equal eigenvalues. The T277 phase has seven distinct eigenvalues; its eigenvalue (1) comes from the constant vector, since (sum_jc_j=0).

The independently reconstructed PR #696 class averages have the following numerical spectra:

| Degree | Dimension | Eigenvalues of (A_q), with multiplicities | Multiplicity of 0 |
|---|---:|---|---:|
| (q=0) | 64 | (-1/5):(5), (-1/9):(27), (1/5):(25), (1):(7) | 0 |
| (q=1) | 192 | (-1/5):(10), (-1/9):(54), (0):(72), (1/5):(50), (1):(6) | 72 |
| (q=2) | 240 | (-1/5):(5), (-1/9):(27), (0):(174), (1/9):(9), (1/5):(25) | 174 |

These multiplicities are obtained numerically from the real symmetric matrices (A_q); the script records tolerances and residuals. Since (U_5^{(q)}) has eigenvalue (1) precisely on (ker A_q), the spectral comparison gives:

| Target | (dim\operatorname{Hom}_{U}(U_7,U_5^{(q)})) | Maximum possible rank of (T_q) |
|---|---:|---:|
| (C^0) | 0 | 0 |
| (C^1) | 72 | 1 |
| (C^2) | 174 | 1 |

**Conclusion for these fixed phases:** no nonzero intertwiner exists in degree 0; in degrees 1 and 2 only the one-dimensional phase-(1) eigenspace of (U_7) can map, so every intertwiner has rank at most one. A rank-seven intertwiner is therefore ruled out. The surviving rank-one maps are not canonical: choosing a vector in (ker A_1) or (ker A_2) is additional data.

This is a spectral obstruction, not a proof that no other period-7 construction, rescaling, representation, or Q6 extension could work.

## 3. Independent geometric obstruction to a Fano-equivariant lift

The full automorphism group of the six-cube is
\[
\operatorname{Aut}(Q6)=C_2^6\rtimes S_6,
\qquad |\operatorname{Aut}(Q6)|=2^6\,6!=46080.
\]
Its order is not divisible by 7. By Lagrange's theorem it contains no subgroup of order 7, hence no geometric Singer (C_7) action. The existing (H_3=A_5\times C_2) action has order 120, also not divisible by 7.

Thus the standard Singer 7-cycle on the seven nonzero vectors of (\mathbb F_2^3) cannot be realized as a subgroup of the existing cubical automorphism action or of (H_3). This explains why the rank-one phase channel must not be presented as a Fano-equivariant embedding.

## 4. Cartan and (D_5^{IV}) are retained

T278 does not replace or restart the existing Cartan programme.

- The (H_3=A_5\times C_2) regular-module embedding into (C_2(Q6)) is the T279 result (PR #1631): an exact 120-dimensional regular module inside the 240-dimensional square-chain module, with a polar-normalized isometric intertwiner.
- T280 (PR #1632) studies the induced face-energy operator (T^TD_2^TD_2T). The subsequent T281–T284 work develops its full commutant, central projection, rational Wedderburn structure and noncentral Fourier blocks.
- The (D_5^{IV}) bridge retains the existing five-dimensional (A_5)-module (E_{12}^{coex}\cong V_5^{A_5}), with character ((5,1,-1,0,0)), and the chain
  \[
  Q6\to E_{12}^{coex}\to V_5^{A_5}
  \to V_5\oplus V_5^*\to T_0D_5.
  \]
- PR #1648 already contains the (D_5^{IV}) rank-two (B_2) radial operator, its Jacobian
  \[
  J(t_1,t_2)=\sinh(t_1-t_2)\sinh(t_1+t_2)
  (\sinh t_1)^3(\sinh t_2)^3,
  \]
  and a compact weighted Friedrichs/Dirichlet problem on a truncated Weyl chamber. Numerical D5 eigenvalues are not yet claimed.

The next Cartan-facing calculation is not to force the seven-dimensional Singer module into (D_5). It is to restrict the already-defined period-5 central (S_6)-class operator to the existing (H_3) and five-dimensional (A_5) sectors, and compare its scalar/block action with the T281–T284 commutant data. The (D_5^{IV}) radial spectrum remains a separate continuous/compact-truncation spectral problem until a map is constructed.

## 5. What survives and what remains open

- **PROVED by construction:** (C_7) is skew and (U_7) is orthogonal; PR #696 supplies the cochain-compatible unitary period-5 phases.
- **NUMERICALLY VERIFIED:** the spectra and intertwiner dimensions reported above, from independent matrix reconstruction.
- **REFUTED for the fixed pair:** a full-rank 7-dimensional intertwiner between T277 (U_7) and any of the three PR #696 (U_5^{(q)}).
- **OBSTRUCTED:** a geometric Singer (C_7) subgroup inside (operatorname{Aut}(Q6)) or (H_3).
- **OPEN:** a rank-one phase channel with a canonical choice; an alternative Fano-compatible Q6 action; restriction of the q=5 operator to the T279/T284 and (D_5^{IV}) five-dimensional sectors; numerical eigenvalues of the compact (D_5^{IV}) radial problem; any physical coupling map or derivation of (alpha_{em}).

No equality between (a_7), (kappa_5), and (alpha_{em}) is claimed. The golden-ratio Dirichlet shell law remains separate:
\[
d_n=R_0\varphi^{-(n+2)},\qquad
\lambda_{n,r}=\frac{r^2\pi^2\varphi^{2(n+2)}}{R_0^2}.
\]
It is not substituted into the Cartan or Davenport–Heilbronn phases.

## 6. Reproduction

From the repository root:

\`\`\`bash
python -m audits.t278_period7_period5_intertwiner
python -m unittest tests.test_t278_period7_period5_intertwiner -v
\`\`\`

The audit imports the canonical PR #696 implementation, so the q=5 class-average definition is not duplicated or silently altered.
