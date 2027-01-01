# GEOM-NARESSI-34 — Pin/Clifford lifts of the three-channel exchange and the fermion-parity obstruction

## 1. The orthogonal transformation

Let \(\gamma_1,\ldots,\gamma_6\) be Hermitian Clifford generators,
\[
\gamma_a\gamma_b+\gamma_b\gamma_a=2\delta_{ab}I.
\]
Consider the proposed channel exchange
\[
O:\quad \gamma_j\longmapsto\gamma_{j+3},\qquad
\gamma_{j+3}\longmapsto\gamma_j,\qquad j=1,2,3.
\]
As a real orthogonal transformation this is the product of three disjoint transpositions, so
\[
O^2=I_6,\qquad \det O=(-1)^3=-1.
\]
It is therefore outside \(SO(6)\) and has no lift to \(\mathrm{Spin}(6)\) under the standard double cover \(\mathrm{Spin}(6)\to SO(6)\).

## 2. Two distinct Clifford/Pin actions

Define the orthonormal Clifford vectors
\[
v_j=\frac{\gamma_j+\gamma_{j+3}}{\sqrt2},\qquad
w_j=\frac{\gamma_j-\gamma_{j+3}}{\sqrt2}.
\]
The \(v_j\)'s span the +1 eigenspace of \(O\), and the \(w_j\)'s span its −1 eigenspace.

There are two related but distinct constructions.

**Ordinary Clifford conjugation.** Put
\[
p=v_1v_2v_3.
\]
Then \(p\) is a product of three unit vectors and \(p^2=-I\). Ordinary conjugation by \(p\) fixes each \(v_j\) and negates each \(w_j\). Consequently
\[
p\gamma_jp^{-1}=\gamma_{j+3},\qquad
p\gamma_{j+3}p^{-1}=\gamma_j.
\]
Thus \(p\) is an exact odd Clifford implementer of the requested exchange under ordinary operator conjugation.

**Standard Pin covering action.** The standard projection \(\mathrm{Pin}(6)\to O(6)\) uses the *twisted adjoint*
\[
\widetilde{\mathrm{Ad}}_q(x)=\alpha(q)xq^{-1},
\]
where \(\alpha\) is the grade involution. With
\[
q=w_1w_2w_3,\qquad q^2=-I,
\]
the twisted adjoint is exactly \(O\). This is the standard Pin lift of the orientation-reversing orthogonal map. Since \(q\) is odd, its ordinary adjoint is instead \(-O\). This distinction must not be suppressed.

For a Hermitian involution implementing the exchange by ordinary operator conjugation, use
\[
S=ip.
\]
It satisfies \(S^\dagger=S\), \(S^2=I\), and has the same ordinary conjugation action as \(p\). The phase \(i\) is essential: the real Pin representative \(p\) itself squares to \(-I\).

## 3. Fermion-parity obstruction

Let
\[
P_f=(-1)^N
\]
be the chirality/fermion-parity operator in the chosen three-mode Fock representation. It anticommutes with every odd Clifford vector. Since \(p\), \(q\), and \(S\) are odd Clifford operators,
\[
S P_f S^{-1}=-P_f.
\]
Therefore the ordinary-adjoint exchange implementer \(S\) exchanges the even and odd fermion-parity sectors. In particular it cannot preserve a logical fibre defined by a fixed fermion-parity eigenvalue.

This is not repaired by multiplying \(S\) by a scalar phase: scalar normalization does not change its parity. Nor can an even Spin operator implement \(O\), because every Spin-induced vector transformation has determinant +1. Hence:

- **EXACT_CERTIFICATE:** \(\det O=-1\); explicit standard Pin lift \(q=w_1w_2w_3\) under twisted adjoint; explicit ordinary-adjoint implementer \(p=v_1v_2v_3\); Hermitian involution \(S=ip\); exact parity reversal.
- **PROVED:** no Spin(6) implementer exists for this orientation-reversing exchange.
- **NO-GO (fixed-parity logical sector):** the ordinary-adjoint exchange implementer cannot preserve the PR #2013 fixed-parity doublet.
- **OPEN:** a different even transformation, a doubled construction with an additional compensating parity-odd factor, or a bundle-level exchange that is not this bare Clifford automorphism may still preserve the physical logical sector.

## 4. Relation to Möbius and the earlier dossiers

GEOM-NARESSI-32/33 concern a projective half-turn and its Spin lift \(\pm\gamma_3\gamma_4\), which is even and parity-preserving. The present three-pair channel swap is a different orthogonal transformation: it has determinant −1 and requires an odd Pin lift. They must not be identified.

The useful conclusion is a clean separation:
1. the Möbius half-turn can have an even Spin lift on the selected plane;
2. the full three-pair channel swap is orientation-reversing and its ordinary-adjoint implementer is parity-odd;
3. a physical binocular exchange compatible with a fixed-parity Majorana logical sector must therefore include additional geometric structure or be represented by a different even action.

## 5. Reproducibility

Run:
- `python scripts/audit_geom_naressi_34_pin_channel_exchange.py`
- `python -m unittest tests.test_geom_naressi_34_pin_channel_exchange -v`

The audit uses exact SymPy matrices in the fixed three-mode Jordan–Wigner representation. It verifies all Clifford anticommutators, both exchange identities, the standard twisted-adjoint Pin lift, \(S^2=I\), Hermiticity, and parity reversal.
