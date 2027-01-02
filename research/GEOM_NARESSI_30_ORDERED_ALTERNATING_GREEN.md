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
- \(\omega(T)=0\): the ordered Green tensor itself has no alternating channel;
- \(\omega(T)\ne0\): a candidate orientation-sensitive response exists at ordered level, invisible to the scalar cubic polynomial;
- a non-covariant result: the proposed orientation channel is not compatible with the selected axis action.

## 4. Fano interpretation and limitation

GEOM-NARESSI-19/20 identify an orientation line in the bridge between the proper Majorana triplet and the natural coframe triplet. This dossier tests whether the Green tensor supplies a compatible alternating coefficient. It does **not** identify a Fano line or mark an oriented Fano flag by itself. Even a nonzero \(\omega(T)\) would still need to be paired with the independently specified Fano orientation line and checked under the relevant stabilizer action.

## 5. Epistemic status

- **PROVED:** the symmetric scalar cubic response cannot detect the sign representation of \(S_3\).
- **EXACT_CERTIFICATE pending audit:** value of the alternating projection of the ordered Green tensor.
- **OPEN:** identification of a nonzero ordered alternating component with the geometrically marked Fano orientation, if such a component exists.
- **OPEN:** derivation from full Fano/Majorana transport rather than the specified weighted Q6 Green family.

## 6. Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_30_ordered_alternating_green.py
\`\`\`
