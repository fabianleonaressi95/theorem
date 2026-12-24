# T253 — Cartan torsion and Singer anisotropy

**Status:** exact finite control experiment; geometric torsion mechanism remains OPEN.

## 1. Question

Does the anisotropy of a Singer action necessarily arise from Cartan torsion?

The answer is **no in general**. A Singer transformation can fail to preserve a chosen metric or quadratic weight even when the underlying affine connection is flat and torsion-free. Therefore torsion cannot be inferred from anisotropy alone.

This does not rule out a torsion contribution in a richer Q6 binocular model. It requires separating at least three sources:

1. metric anisotropy: the Singer action is not an isometry of the selected quadratic/Hamming form;
2. connection effects: curvature/holonomy and the choice of connection;
3. torsion effects: the covariant exterior derivative of the coframe.

## 2. Exact Singer control over F₂

Use the companion matrix of the irreducible polynomial (X^3+X+1):

[
S=
egin{pmatrix}
0&0&1\\
1&0&1\\
0&1&0
end{pmatrix}
quad	ext{over }\mathbb F_2.
]

It has order seven and permutes the seven nonzero vectors of \(\mathbb F_2^3\), hence the seven points of the Fano plane.

But for the third standard basis vector,

[
e_3=(0,0,1),\qquad Se_3=(1,1,0).
]

Thus the Hamming weight changes:

[
\operatorname{wt}(e_3)=1,\qquad
\operatorname{wt}(Se_3)=2.
]

The same witness embeds in one factor of \(Q_6=\mathbb F_2^3\times\mathbb F_2^3\), taking the other factor to be zero.

The accompanying Python audit checks the matrix order, the permutation of all seven nonzero vectors, and the weight change by exact integer arithmetic modulo two.

## 3. Torsion-free geometric control

Take the standard affine space with global coframe

[
\theta^i=dx^i
]

and connection coefficients \(\omega^i{}_j=0\). Then

[
T^i=d\theta^i+\omega^i{}_j\wedge\theta^j=0,
\qquad R^i{}_j=0.
]

The constant linear map \(S\) preserves this flat affine connection, but it is not orthogonal for the standard Euclidean metric, nor does it preserve the coordinate Hamming weight. Hence the observed weight anisotropy does not require torsion.

This is a control model, not yet a claim that the full Q6 cubical Hodge structure is represented by this 3-dimensional metric.

## 4. Corrected research target

For a fixed connection/coframe and a Singer action, measure separately:

[
\mathcal A_g(z)=g(Sz)-g(z),
\]

[
\mathcal T_S=\|S^*T-T\|^2,
\qquad
\mathcal R_S=\|S^*R-R\|^2.
]

Here \(g\) is the chosen quadratic form; norms require a separately specified inner product. Do not identify \(\mathcal A_g\) with \(\mathcal T_S\) by definition.

The next theorem should be conditional and model-specific: under explicit equivariance and metric-compatibility hypotheses, determine whether the torsion-odd component contributes to the left-right antisymmetric channel.

## 5. Left-right exchange test

Let \(J(V_L,V_R)=(V_R,V_L)\), and define

[
V_+=(V_L+V_R)/2,\qquad V_-=(V_R-V_L)/2.
]

A candidate torsion mechanism should specify its transformation under orientation reversal and prove how it couples to \(V_-\). In particular, test whether reversing the torsion changes the sign of the antisymmetric response while leaving the symmetric response unchanged. This is a falsifiable prediction, not an established theorem.

## 6. Epistemic status

- **EXACT_CERTIFICATE:** order-seven matrix action and explicit Hamming-weight witness.
- **PROVED (model):** flat affine control has zero torsion and zero curvature.
- **OPEN:** torsion contribution to Q6 Singer anisotropy.
- **OPEN:** connection of that contribution to binocular disparity and the Panum/Vieth–Müller geometry.

## 7. Existing results kept separate

The VPF Singer cohomology work (PR #1924) and the Singer Lean/CI work (PR #1930) concern algebraic/cohomological actions and their verification. They do not establish that the action is an isometry of the 64-state cubical Hodge metric, nor that its anisotropy is torsional.
