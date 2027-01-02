# GEOM-NARESSI-30 — Alternating Fano channel and ordered Green tensor

## 1. Question

GEOM-NARESSI-29 established the symmetric cubic response obtained after contraction of the ordered third-order Green tensor with the commuting parameters \(\epsilon_i\). The resulting polynomial is invariant under \(S_3\), so its elementary invariant \(e_3=\eta_0\eta_1\eta_2\) is not an orientation pseudoscalar.

The sharper question is whether the **ordered** tensor retains an alternating component which disappears when contracted with \(\epsilon_i\epsilon_j\epsilon_k\).

## 2. Representation-theoretic test

For the three-dimensional permutation module \(U=\mathbb R^3\),
\[
U\cong \mathbf1\oplus \mathrm{Std}.
\]
Its third tensor power contains the sign representation, represented by the one-dimensional alternating subspace \(\Lambda^3 U\). The alternating projection of an ordered tensor is
\[
T_{[ijk]}=\frac1{6}\sum_{\sigma\in S_3}
\operatorname{sgn}(\sigma)T_{\sigma(i)\sigma(j)\sigma(k)}.
\]
In particular, its coefficient on the oriented volume basis is
\[
\omega(T)=\frac16(
T_{012}+T_{120}+T_{201}
-T_{021}-T_{210}-T_{102}).
\]

The commuting-parameter cubic polynomial sees only the fully symmetrized tensor. It cannot detect \(\omega(T)\), because every contraction with \(\eta_i\eta_j\eta_k\) annihilates the alternating component.

## 3. Exact computational test

The audit imports the exact rational ordered tensor construction from GEOM-NARESSI-29, evaluates the canonical representative \(p_A=000\), and computes \(\omega(T)\) with fractions. It also checks the sign-twist law for the alternating projection under the 32 antipodal-pair representatives:
\[
\omega(T^{(p)})=(-1)^{p_0+p_1+p_2}\omega(T^{(000)}).
\]
Because the chosen representatives have even A-parity, this factor is +1.

This test distinguishes three logically different outcomes:
- \(\omega(T)=0\): the ordered Green tensor itself has no alternating channel; this is the observed exact outcome.
- \(\omega(T)\ne0\): a candidate orientation-sensitive response exists at ordered level, invisible to the scalar cubic polynomial;
- a non-covariant result: the proposed orientation channel is not compatible with the selected axis action.

## 4. Fano interpretation and limitation

GEOM-NARESSI-19/20 identify an orientation line in the bridge between the proper Majorana triplet and the natural coframe triplet. This dossier tests whether the Green tensor supplies a compatible alternating coefficient. It does **not** identify a Fano line or mark an oriented Fano flag by itself. Even a nonzero \(\omega(T)\) would still need to be paired with the independently specified Fano orientation line and checked under the relevant stabilizer action.

## 5. Epistemic status

- **PROVED:** the symmetric scalar cubic response cannot detect the sign representation of \(S_3\).
- **EXACT_CERTIFICATE:** the alternating projection is exactly zero for the canonical representative and for all four distinct even-parity A-triple classes: \(000,011,101,110\). In each case the six ordered entries entering \(\omega\) equal \(1/20\), so \(\omega(T)=0\).
- **OPEN:** identification of a nonzero ordered alternating component with the geometrically marked Fano orientation, if such a component exists.
- **OPEN:** derivation from full Fano/Majorana transport rather than the specified weighted Q6 Green family.

## 6. Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_30_ordered_alternating_green.py
\`\`\`


## 7. Exact result and interpretation

The exact rational audit returns
\[
\boxed{\omega(T)=0.}
\]
For the canonical representative, and for each of the four distinct even-parity A-triple classes, the six ordered entries are individually equal to \(1/20\):
\[
T_{012}=T_{120}=T_{201}=T_{021}=T_{210}=T_{102}=\frac1{20}.
\]
Thus the alternating projection vanishes before contraction with commuting parameters. This is stronger than the observation that the scalar cubic polynomial is symmetric: the ordered Green tensor itself has no sign-representation component in this channel. The Q6 Green response therefore does not supply the desired orientation pseudoscalar. The Fano orientation line in GEOM-NARESSI-19/20 must enter through additional transport/coframe data, not through this alternating Green coefficient.

The audit evaluates one representative for each distinct A-triple class; the B-coordinate independence is the exact structural property audited in GEOM-NARESSI-29. It does not recompute all 32 pairs in this script.
