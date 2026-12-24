# T354 — Q6/Q3 split-Hodge transfer

## Statement

Let
\[
p_k:C_k(Q_6^{(2)})\to C_k(Q_3^{(2)}),\qquad
s_k:C_k(Q_3^{(2)})\to C_k(Q_6^{(2)})
\]
be the signed cubical quotient and the coordinate section \(y=0\).
The existing cellular audit establishes that both are chain maps and
\[
p_ks_k=I.
\]

On cochains set \(P_k=p_k^{\mathsf T}\) and
\(R_k=s_k^{\mathsf T}\). Then
\[
R_kP_k=I,\qquad
E_k=P_kR_k,\qquad E_k^2=E_k.
\]
Because both maps are cochain maps, \(E\) commutes with the coboundary.
Thus
\[
C^k(Q_6)=\operatorname{im}P_k\oplus\ker R_k
\]
is a direct-sum decomposition by subcomplexes.

## Adapted inner product

For each degree and every real \(\lambda>0\), define
\[
\boxed{
\langle u,v\rangle_{k,\lambda}
=
\langle R_ku,R_kv\rangle_{Q_3}
+
\lambda\langle (I-E_k)u,(I-E_k)v\rangle_{Q_6}.
}
\]
This is positive definite: if \(u\ne0\), either \(R_ku\ne0\), or
\(R_ku=0\) and then \((I-E_k)u=u\ne0\).
The two summands make \(\operatorname{im}P_k\) and \(\ker R_k\)
orthogonal. Since \(R_kP_k=I\),
\[
\langle P_ka,P_kb\rangle_{k,\lambda}
=\langle a,b\rangle_{Q_3}.
\]
In particular, \(P_k\) is an isometry and its adjoint is
\[
P_k^*=R_k.
\]

In standard Q6 cell coordinates the Gram matrix is
\[
G_{k,\lambda}
=R_k^{\mathsf T}R_k+
\lambda(I-P_kR_k)^{\mathsf T}(I-P_kR_k).
\]
It is symmetric positive definite and satisfies
\[
G_{k,\lambda}P_k=R_k^{\mathsf T}.
\]

## Hodge intertwining theorem

Both \(P\) and \(R\) commute with coboundary:
\[
d_6P_k=P_{k+1}d_3,\qquad
d_3R_k=R_{k+1}d_6.
\]
For \(a\in C^{k+1}(Q_3)\) and \(u\in C^k(Q_6)\), the adjoint
identity follows directly:
\[
\begin{aligned}
\langle d_6^*P_{k+1}a,u\rangle_{k,\lambda}
&=\langle P_{k+1}a,d_6u\rangle_{k+1,\lambda}\\
&=\langle a,R_{k+1}d_6u\rangle_{Q_3}\\
&=\langle a,d_3R_ku\rangle_{Q_3}\\
&=\langle d_3^*a,R_ku\rangle_{Q_3}\\
&=\langle P_kd_3^*a,u\rangle_{k,\lambda}.
\end{aligned}
\]
Therefore
\[
d_6^*P_{k+1}=P_kd_3^*.
\]
Combining this with \(d_6P_k=P_{k+1}d_3\) gives the exact
Hodge-Laplacian intertwining
\[
\boxed{
\mathcal L^{Q_6,\lambda}_kP_k
=P_k\mathcal L^{Q_3}_k,
\qquad k=0,1,2.
}
\]
At the ends of the 2-skeleton, nonexistent coboundary terms are omitted.

## What is and is not established

- **PROVED (algebraic):** the adapted inner product is positive definite for
  every \(\lambda>0\), makes \(P\) an isometry, and gives \(P^*=R\).
- **EXACT_CERTIFICATE:** at \(\lambda=1\), sparse integer matrix checks
  verify \(RP=I\), \(E^2=E\), cochain compatibility of \(P,R,E\),
  metric symmetry, \(GP=R^{\mathsf T}\), and the weak-form weighted
  adjoint intertwining in degrees 0 and 1.
- **PROVED (consequence):** the weighted Hodge Laplacians intertwine in
  degrees 0, 1, and 2.
- **NOT CLAIMED:** the adapted metric is diagonal, local, canonical, or
  induced by a geometric metric on the cube. It is generally non-diagonal
  in the standard cubical cell basis; the audit records its off-diagonal
  support.
- **NOT CLAIMED:** any map to the heptagonal bipyramid sheaf, any
  Fano/sheaf Laplacian intertwining, or any Bochner--Weitzenböck
  curvature inequality.

This resolves the standard-inner-product obstruction by changing the
inner product in a controlled, section-dependent way. It does not erase
the earlier standard-metric residuals; those remain valid.

## Reproduction

Run:
python -m unittest discover -s research/fano_heptagonal_bipyramid -v
python research/fano_heptagonal_bipyramid/q6_split_hodge_transfer.py
