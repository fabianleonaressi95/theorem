# GEOM-NARESSI-33 — Möbius-to-cylinder map, projective holonomy, and the Spin obstruction

## 1. Explicit map and fundamental groups

Let the punctured-cylinder side belt be C=S^1×[0,1]. Define
\[
f:C\to\mathbb{RP}^2,\qquad f(e^{2\pi i s},t)=[\cos(\pi s):\sin(\pi s):0].
\]
This is well-defined because s↦s+1 changes the vector to its antipode, which is the same projective point. On fundamental groups,
\[
f_*:\pi_1(C)=\mathbb Z\to\pi_1(\mathbb{RP}^2)=\mathbb Z_2,
\qquad f_*(n)=n\bmod2.
\]
The map is surjective and has kernel 2Z. The two fundamental groups are not isomorphic.

## 2. Pullback Möbius bundle

Let L→RP² be the tautological real line. The pullback f*L has Möbius transition −1 around the cylinder generator. Hence f*(L⊕L) has transition −I₂=R(π), exactly the vector-plane transition of GEOM-NARESSI-32. The local connection can be zero in a lifted frame; the nontriviality is the endpoint/deck transition.

## 3. Logical holonomy: SU(2) versus projective

On the PR #2013 logical doublet the selected Spin element is
\[
U=\gamma_3\gamma_4|_{\mathcal H_{log}}=iZ_M,\qquad U^2=-I_2.
\]
The cylinder representation is ρ(n)=Uⁿ. It does not factor through Z₂ as an SU(2) representation because U²≠I₂. Its projectivization does:
\[
\bar\rho(n)=[U]^n=[Z_M]^{n\bmod2}.
\]
Thus the projective logical action is compatible with f*. The central sign retained by the Spin lift is extra information and matters for spin transport/interference.

## 4. Global Spin obstruction over RP²

For the oriented rank-two plane bundle C=L⊕L,
\[
w(C)=w(L)^2=(1+a)^2=1+a^2,
\]
where a=w₁(L) generates H¹(RP²;F₂), and H*(RP²;F₂)=F₂[a]/(a³). Therefore
\[
w_1(C)=0,\qquad w_2(C)=a^2\ne0.
\]
So C is orientable but is **not Spin over all of RP²**. There is no global Spin lift of this entire plane bundle over RP².

This does not prevent choosing a Spin lift along the selected cylinder loop: H²(Cylinder;F₂)=0. Along that loop the lift is U=±γ₃γ₄ and U²=−I. It cannot be promoted to a global Spin structure over the full RP² without changing the base/bundle or adding structure that cancels the obstruction.

## 5. Reflection boundary

GEOM-NARESSI-29 has the algebraic relation X_M U X_M⁻¹=U⁻¹. The map above identifies the generator class modulo two and its projective holonomy. It does not construct a bundle map over the spectator reflection that induces X_M. The spectator coordinate swap and active logical exchange must not be conflated.

## 6. Epistemic status

- **EXACT_CERTIFICATE:** explicit f; f*(n)=n mod 2; kernel 2Z; pullback Möbius transition −I₂; U²=−I₂; projective representation factors through Z₂; w₂(L⊕L)=a²≠0.
- **PROVED:** cylinder and projective-plane generators are related by a surjective homomorphism, not an isomorphism; L⊕L→RP² has no global Spin structure; a Spin lift along the cylinder loop is not obstructed by this w₂.
- **CONDITIONAL:** interpreting U as physical parallel transport requires a derived connection and a bundle intertwiner to the Majorana logical plane.
- **OPEN:** geometric realization of spectator reflection as X_M; global resolution of the Spin obstruction if the full RP² is required; device-level gap, parity protection, and braid protocol.

## Reproducible audit
- `python scripts/audit_geom_naressi_33_projective_cylinder_spin_obstruction.py`
- `python -m unittest tests.test_geom_naressi_33_projective_cylinder_spin_obstruction -v`
