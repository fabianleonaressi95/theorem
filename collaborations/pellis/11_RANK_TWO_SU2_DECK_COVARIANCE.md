# Rank-two SU(2) connection: deck covariance and exact sector reduction

**Date:** 3 December 2026  
**Status:** PROVED — finite-dimensional algebraic criterion; EXACT_CERTIFICATE — explicit rational rank-two Q6 link field; NUMERICALLY VERIFIED — full two-sheet embedding residuals.  
**Scope:** a rank-two internal fibre on the Q6 graph and a two-sheet scalar-sheet bundle. This is not a continuum gauge theory or a physical identification of PSU.

## 1. Hilbert spaces and link variables

Let (V=(\mathbb Z_2)^6), with antipode (j=(1,1,1,1,1,1)). Put
\[
\mathcal H_0=\ell^2(V;\mathbb C^2),\qquad
\mathcal H_2=\mathcal H_0\otimes\mathbb C^2_{\rm sheet}.
\]
For each positively labelled cube edge ((v,v+e_i)), choose a link
(A_i(v)\in SU(2)), with the reverse link defined by
(A_i(v+e_i)=A_i(v)^\dagger). The covariant graph Laplacian is
\[
(L_A f)(v)=6f(v)-\sum_{i=1}^6 A_i(v)f(v+e_i).
\]
Because (e_i) is addition modulo two, the reverse-orientation condition makes (L_A) Hermitian.

Fix the fibre involution (R=\sigma_x), and define
\[
(J_R f)(v)=R f(v+j).
\]
The necessary deck-covariance condition on the link field is
\[
\boxed{A_i(v+j)=R A_i(v)R^{-1}\quad\text{for all }v,i.}
\tag{C}
\]
For a unitary (R=R^{-1}), this condition is equivalent to
([L_A,J_R]=0). It is a condition on every oriented edge transporter, not merely on the vertex permutation.

## 2. Rank-two intertwining theorem

Let (\tau=\sigma_x\) exchange the two sheet labels, and set
\[
S=J\otimes\tau\otimes R
\]
on (\mathcal H_2), where (Jf(v)=f(v+j)). Let
(L_2=L_A\otimes I_{\rm sheet}), with the tensor ordering understood as base, sheet, fibre. Define
\[
(U_R f)(v,0)=2^{-1/2}f(v),\qquad
(U_R f)(v,1)=2^{-1/2}R f(v+j).
\]
Then, under (C):

1. (U_R^*U_R=I_{\mathcal H_0});
2. (S U_R=U_R), and \(\operatorname{Ran}U_R=\ker(S-I)\);
3. \(L_2U_R=U_RL_A\);
4. \(\operatorname{Ran}U_R\) is reducing for (L_2).

**Proof.** The two sheet supports are orthogonal, and (R^*R=I), giving the isometry. The formula for (U_R), together with (R^2=I), gives (SU_R=U_R). Conversely, a vector fixed by (S) has its sheet-1 component determined by its sheet-0 component through (R) and the antipode, so the fixed space has exactly (2\cdot64=128) dimensions and equals the image. Condition (C) gives ([L_A,J_R]=0); applying this identity to the two components yields (L_2U_R=U_RL_A). Since (L_2) is Hermitian, an invariant subspace is reducing. \(\square\)

Thus the 256-dimensional doubled rank-two space has an exactly selected 128-dimensional sector unitarily equivalent to the rank-two covariant Q6 operator. Without (C), the displayed embedding need not intertwine: the link data, not just the graph, controls the result.

## 3. Explicit non-Abelian finite example

The audit constructs six links from
\[
Q_i=\frac35 I+\frac{4i}{5}\,\sigma_{a_i},\qquad
a_i=\begin{cases}z&i\text{ even},\\y&i\text{ odd},\end{cases}
\]
and
\[
A_i(v)=\begin{cases}Q_i&v_i=0,\\Q_i^\dagger&v_i=1.\end{cases}
\]
Each (Q_i\) lies in SU(2), (R Q_iR^{-1}=Q_i^\dagger), and antipoding flips every bit, so (C) holds. The (y)- and (z)-axis generators do not all commute; this is not merely a scalar or common-Abelian-phase test.

Run:
```bash
python audits/rgs_ideal_q6_rank2_connection.py
python -m pytest tests/test_rgs_ideal_q6_rank2_connection.py -q
```

The audit checks link unitarity and determinant, Hermiticity, deck covariance, isometry, invariance, and the operator intertwining residual. It also deliberately perturbs one edge and verifies that deck covariance fails. The script uses floating-point matrix residuals; the theorem above is algebraic and does not depend on the numerical test.

## 4. What is still open

- General classification of SU(2) link fields satisfying (C), modulo vertex gauge transformations.
- Whether a geometrically motivated RGS/PRISM connection from Q6 face data satisfies (C), rather than being chosen to do so.
- Curvature from plaquette holonomy and torsion from a discrete coframe/connection pair; neither is derived by this Laplacian theorem.
- A discrete Cartan action with independent coframe and connection variations.
- A Pellis transfer/resonance operator and its neck domain on this rank-two bundle.
- Refinement, Mosco/resolvent convergence, spinorial continuum limit, and any Lorentzian or physical PSU interpretation.

The immediate research task is now concrete: compute the actual Q6 edge transporters proposed by the RGS–PRISM construction, test (C) edge by edge, and record any obstruction before attempting a continuum limit.


## 5. Exact rational certificate and distinction from the homogeneous Sp(1) example

The new audit `audits/q6_rank2_su2_exact_deck_covariance.py` removes floating-point arithmetic from the link-level checks. It represents every entry in \(\mathbb Q(i)\) by a pair of rational numbers and verifies exactly:

- \(Q_i^*Q_i=I\) and \(\det Q_i=1\) for all six generators;
- \(R Q_iR^{-1}=Q_i^*\), with \(R=\sigma_x=R^{-1}\);
- edge reversal \(A_i(v+e_i)=A_i(v)^*\);
- deck covariance \(A_i(v+j)=R A_i(v)R^{-1}\) for all \(64\cdot6=384\) oriented link slots;
- noncommutation of the alternating \(z\)- and \(y\)-axis generators.

The exact commutator of the first two generators is nonzero (its off-diagonal entries are \(32i/25\)), so the example is genuinely non-Abelian. By the theorem in Section 2, the edgewise certificate implies \([L_A,J_R]=0\) exactly. The full 256-by-128 sheet embedding and its residual checks remain in the earlier floating-point audit; this new certificate does not relabel those numerical residuals as exact.

This construction must be distinguished from the separate homogeneous quaternionic assignment \(q_1=i,q_2=j,q_3=\cdots=q_6=1\). That older assignment has its own central plaquette-flux result, but it does not satisfy the present noncentral deck covariance with \(R=\sigma_x\). The two link fields solve different finite problems and must not be conflated.

Reproduce the exact link certificate with:

\`\`\`bash
python audits/q6_rank2_su2_exact_deck_covariance.py
python -m pytest tests/test_q6_rank2_su2_exact_deck_covariance.py -q
\`\`\`

The rational audit certifies the finite link algebra only. It does not derive these links from the RGS/PRISM coframe, a continuum spin connection, a PSU physical field, or a refinement limit.
