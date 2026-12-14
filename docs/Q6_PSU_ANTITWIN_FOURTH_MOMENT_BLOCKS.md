# Q6 fourth-moment blocks: Anti-Twin throat identification

**Status: NUMERIC / CONDITIONAL.** Finite 64-site RGS seed calculation under a declared product ordering.

## Sector convention

We identify the first Q3 factor with the Anti-Twin throat and the second with PSU:
\[
\mathbb R^{64}=1\oplus(7_{AT}\otimes1)\oplus(1\otimes7_{PSU})\oplus(7\otimes7).
\]
The four orthogonal projectors are \(P_0=J\otimes J\), \(P_{AT}=C\otimes J\), \(P_{PSU}=J\otimes C\), and \(P_{mix}=C\otimes C\), where \(J=\mathbf1\mathbf1^T/8\), \(C=I-J\).

## Fourth-moment lift

For a Frobenius-orthonormal basis \(Q_a\) of \(\mathrm{Sym}_0(3)\), set \(B_{na}=x_n^TQ_ax_n\). Let \(A_R\) be the anisotropic fourth-moment operator on \(\mathrm{Sym}_0(3)\). The full STF operator is \(A_4=A_R+2cI_5\), with \(c=67.4361954632\) for this seed. The node-space kernel is \(K_4=BA_4B^T\).

## Numerical findings

- STF evaluation norm-squared weights in \((1,7_{AT},7_{PSU},49)\): \((0,0.3718785660,0.4266209282,0.2015005058)\).
- Relative Frobenius block norms of \(K_4\), normalized by \(\|K_4\|_F\):
\[
\begin{pmatrix}
0&0&0&0\\
0&0.5414074091&0&0\\
0&0&0.5710455885&0.3924531082\\
0&0&0.3924531082&0.2697147920
\end{pmatrix}.
\]
- Thus this lifted fourth-moment kernel has a nonzero Anti-Twin throat diagonal block, but its direct AT–PSU and AT–mixed blocks vanish at numerical precision. The PSU–mixed coupling is nonzero.
- For the anisotropic residual alone, normalized block norms are
\[
\begin{pmatrix}
0&0&0&0\\
0&0.7361502157&0&0\\
0&0&0.4596958296&0.3159275910\\
0&0&0.3159275910&0.2171223586
\end{pmatrix}.
\]

## Interpretation

The user's identification of the first 7-sector with the Anti-Twin throat is implemented explicitly. The 37.19% is the share of the squared Frobenius norm of the five STF evaluation fields projected into that sector; it is not a probability or a measured energy fraction.

Crucially, the computed finite-seed kernel does **not** show direct AT-to-PSU transfer: those off-diagonal blocks vanish for this construction. It does show PSU–49 coupling. This does not rule out throat-mediated dynamical exchange. That question requires a separately derived Frolov–Zelnikov Green operator, radial matching conditions at the throat, and a justified map from the continuum field to the 64-site basis.

Do not relabel the zero AT–PSU block as a numerical failure or silently insert a coupling. The next physical operator must be tested against this block structure.
