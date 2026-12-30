# Teodoro spiral and the exterior torsion operator: exact Q6 audit

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Date:** 26 December 2026  
**Status:** exact finite-dimensional audit of one explicit model; the previously proposed target spectrum is not derived by this model.

## 1. Geometric source: the first two radii of the Theodorus spiral

Let the initial right triangle have legs of length one. If (r_n) is the hypotenuse after (n-1) successive unit perpendicular extensions, then

[
r_1=1,qquad r_{n+1}^2=r_n^2+1.
]

Induction gives

[
r_n^2=n,qquad r_n=sqrt n.
]

In particular,

[
r_1=1,qquad r_2=sqrt2.
]

This proves the geometric origin of the two scalars (1) and (sqrt2). It does not, by itself, determine a differential form, a torsion tensor, or an operator on an exterior algebra. Such a transfer requires an additional construction.

## 2. A transparent first transfer to (Lambda^*(mathbb R^6))

Fix an orthonormal basis (e_1,ldots,e_6), and split

[
mathbb R^6=V_Loplus V_R,quad
V_L=langle e_1,e_2,e_3angle,quad
V_R=langle e_4,e_5,e_6angle.
]

Use the first two Theodorus radii as coefficients in the explicitly chosen 3-form

[
H_	au=e_{123}+sqrt2,e_{456},
qquad e_{ijk}=e_iwedge e_jwedge e_k.
]

Define

[
K_T=arepsilon(H_	au)+arepsilon(H_	au)^*.
]

Writing

[
A=arepsilon(e_{123})+arepsilon(e_{123})^*,qquad
B=arepsilon(e_{456})+arepsilon(e_{456})^*,
]

we have (K_T=A+sqrt2 B). The two odd operators anticommute because their supports are disjoint:

[
AB+BA=0.
]

On the 8-dimensional exterior algebra of each 3-space, the corresponding single-block operator has eigenvalues (+1,-1), each once, and zero with multiplicity six. The active two-dimensional subspace is spanned by the degree-zero and degree-three basis vectors.

Using the graded tensor decomposition
(Lambda^*(V_Loplus V_R)congLambda^*V_LwidehatotimesLambda^*V_R), the joint active subspace has dimension four. On it, (A^2=B^2=I) and (AB+BA=0), so
[
(A+sqrt2B)^2=3I,
]
giving (+sqrt3,-sqrt3), each with multiplicity two.

If only the left block is active, the eigenvalues are (+1,-1), each with multiplicity six. If only the right block is active, they are (+sqrt2,-sqrt2), each with multiplicity six. If neither is active, the operator vanishes on a 36-dimensional subspace.

Therefore the exact spectrum of this particular model is

| Eigenvalue | Multiplicity |
|---|---:|
| (+sqrt3), (-sqrt3) | 2 each |
| (+1), (-1) | 6 each |
| (+sqrt2), (-sqrt2) | 6 each |
| (0) | 36 |

Consequently,

[
operatorname{rank}K_T=28,
qquad
operatorname{Tr}(K_T^2)
=2(3)+12(1)+12(2)=48.
]

Equivalently, its characteristic polynomial is

[
chi_{K_T}(x)=x^{36}(x^2-3)^2(x^2-1)^6(x^2-2)^6.
]

This is an exact derivation, not a numerical fit.

## 3. Self-adjointness and involutions

By construction,

[
K_T^*=K_T.
]

The total exterior-degree parity operator
[
Gamma(omega)=(-1)^{degomega}omega
]
anticommutes with every odd-degree creation-plus-annihilation operator, hence

[
Gamma K_TGamma^{-1}=-K_T.
]

This explains the spectral symmetry about zero.

However, the plain left-right block exchange sends (A) to (B) and (B) to (A), so it sends
[
A+sqrt2Blongmapsto B+sqrt2A,
]
which is not (-K_T). Thus the asserted anticommutation with the sector exchange is **not** established by this first transfer. It must be separately derived from the actual exchange action and the actual torsion form.

## 4. Comparison with the previously stated target spectrum

The target previously recorded in the research discussion was

[
(pmsqrt2)^{(2)},qquad
(pm1)^{(12)},qquad
0^{(36)}.
]

It would imply

[
operatorname{rank}K_T=28,qquad
operatorname{Tr}(K_T^2)=4cdot2+24cdot1=32.
]

The present explicit Teodoro two-block model has the same rank but a different characteristic polynomial and trace square (48, not 32). It therefore **does not prove** the target spectrum. The target must not be copied into a theorem statement or described as a consequence of the Theodorus spiral until a different, independently specified torsion construction produces it.

## 5. Reproducibility

The companion standard-library Python audit constructs the (64\times64) matrix in the ordered exterior basis (e_I), (I\subseteq\{1,\ldots,6\}), using exact pairs (a+b\sqrt2). It checks symmetry, exact rank over (mathbb Q(\sqrt2)), the trace square, and the characteristic-polynomial factorization predicted by the invariant block decomposition.

Run:

```bash
python scripts/audits/theodorus_torsion_exterior_audit.py
```

Expected terminal summary:

```text
dimension: 64
rank: 28
trace(K^2): 48
characteristic polynomial: x^36 (x^2-3)^2 (x^2-1)^6 (x^2-2)^6
self-adjoint: PASS
total-degree parity anticommutation: PASS
```

## 6. Open proof obligation

To obtain the target trace (32) and multiplicities (2,12,36), the next construction must specify, before computing its spectrum:

1. the actual six-dimensional torsion 3-form (or the precise alternative degree of the torsion form);
2. the Q6/trigram basis and its identification with the exterior basis;
3. the sector-exchange involution (S), including its signs on exterior basis elements;
4. the geometric rule by which the two Theodorus radii enter the coefficients.

Only then can (S K_T S^{-1}=-K_T), the target characteristic polynomial, and the trace identity be tested as consequences rather than imposed conditions.

**Epistemic label:** the spiral radii and the spectrum of the displayed two-block model are **PROVED / EXACT_CERTIFICATE**; identification with the BBGN torsion and derivation of the target spectrum are **OPEN**.
