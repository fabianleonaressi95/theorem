# T278 — Exact audit of the Q6 plaquette normalization 1/240

## Question

The H3 quadratic filter is
\[
q(L_{H_3})=\frac12 I+\frac1{120}L_{H_3}+\frac1{240}L_{H_3}^2.
\]
Does the denominator 240 have a structural meaning because the six-cube has 240 square faces?

This audit answers in two parts: **yes**, 1/240 is exactly the uniform averaging weight over the 240 Q6 plaquettes; **no**, that fact alone does not derive the H3 quadratic term. In fact, the most direct isometric compression candidate is ruled out by an exact trace obstruction.

## 1. The two exact counts

The H3 flag graph has 120 flags (the order of \(H_3=A_5\times C_2\)). Its Laplacian satisfies
\[
\operatorname{tr}L_{H_3}=360,\qquad
\operatorname{tr}(L_{H_3}^2)=1440.
\]
Consequently the three contributions to the trace of the polynomial are
\[
\operatorname{tr}\left(\frac12I\right)=60,\quad
\operatorname{tr}\left(\frac1{120}L_{H_3}\right)=3,\quad
\operatorname{tr}\left(\frac1{240}L_{H_3}^2\right)=6,
\]
and \(\operatorname{tr}q(L_{H_3})=69\).

For the six-cube,
\[
f_k(Q_6)=\binom6k2^{6-k},\qquad
(f_0,f_1,f_2)=(64,192,240).
\]
Thus
\[
240=\binom62\,2^4=2\cdot120.
\]
Both denominator identifications are exact:
\[
\frac1{120}=\frac1{\#\{\text{H3 flags}\}},\qquad
\frac1{240}=\frac1{\#\{\text{Q6 squares}\}}.
\]
This is a cross-complex count match, not yet a natural pairing of flags with squares. The equality \(240=2\cdot120\) does not by itself construct a two-sheeted covering or a bijection.

## 2. The canonical Q6 plaquette-frame operator

Let \(D_2:C_2(Q_6)\to C_1(Q_6)\) be the oriented square-boundary matrix, with shape \(192\times240\). For each oriented square \(F\), let \(b_F\in\mathbb Z^{192}\) be its four-edge boundary vector. Define
\[
P_{Q_6}:=\frac1{240}D_2D_2^T
=\frac1{240}\sum_{F\in Q_6^{(2)}}b_Fb_F^T.
\]
This is the canonical uniform average of the 240 plaquette boundary rank-one forms. It is positive semidefinite.

Every square has four boundary edges, and every Q6 edge belongs to five squares. Exact incidence gives
\[
\operatorname{tr}(D_2D_2^T)=240\cdot4=960,
\qquad
\boxed{\operatorname{tr}P_{Q_6}=4},
\]
and every diagonal entry of \(P_{Q_6}\) is \(5/240=1/48\).

The exact rank is 129. The nonzero spectrum of \(D_2D_2^T\), derived from the tensor-product cubical Hodge decomposition, is
\[
4^{(15)},\quad6^{(40)},\quad8^{(45)},\quad
10^{(24)},\quad12^{(5)}.
\]
Thus the spectrum of \(P_{Q_6}\) is
\[
(1/60)^{(15)},\quad(1/40)^{(40)},\quad
(1/30)^{(45)},\quad(1/24)^{(24)},\quad
(1/20)^{(5)},\quad0^{(63)}.
\]
The multiplicities sum to 192 and the trace is exactly 4.

## 3. Exact obstruction to the naive H3–Q6 identification

The most direct candidate is an isometric linear embedding
\[
U:\mathbb R^{120}_{\rm flags(H_3)}
\longrightarrow\mathbb R^{192}_{\rm edges(Q_6)}
\]
such that
\[
U^TP_{Q_6}U\stackrel{?}{=}\frac1{240}L_{H_3}^2.
\]
It is impossible.

For every isometry \(U\) and every positive-semidefinite \(P\),
\[
\operatorname{tr}(U^TPU)
=\operatorname{tr}(PUU^T)
\leq\operatorname{tr}P,
\]
because \(UU^T\) is an orthogonal projection. But the two sides required by the proposed identity have traces
\[
\operatorname{tr}P_{Q_6}=4,\qquad
\operatorname{tr}\left(\frac1{240}L_{H_3}^2\right)=6.
\]
Since \(6>4\), the identity cannot hold.

This is a **REFUTED** direct isometric-compression ansatz. It is not a universal obstruction to all H3–Q6 couplings: a non-isometric map, a different Q6 operator, or a separately derived scaling could evade this particular trace bound. Such changes must be specified by geometry or representation theory, not inserted merely to force equality.

## 4. What the coefficient 1/240 means now

The strongest justified statement is:

- \(1/240\) is the uniform per-plaquette weight in \(P_{Q_6}\);
- \(1/240\) is also the coefficient of \(L_{H_3}^2\) in the existing H3 filter;
- the two uses are numerically aligned by the exact cell count;
- the direct isometric compression of the normalized plaquette frame to the H3 quadratic term is impossible by trace.

Therefore the coefficient has a genuine Q6 incidence interpretation, but its appearance in the H3 polynomial is **not yet derived**. The next valid bridge must supply a specified map from H3 flags to Q6 edge or face data, prove the relevant equivariance, and derive its operator identity and normalization.

## 5. Reproducibility

Run:
\`\`\`bash
python -m audits.q6_plaquette_normalization_bridge
python -m unittest tests.test_q6_plaquette_normalization_bridge -v
\`\`\`
Only the Python standard library is used by this new audit. The existing H3 permutation-group enumerator is imported for its exact 120-flag Laplacian data.

## 6. Epistemic ledger

| Statement | Status |
|---|---|
| Q6 has 240 square faces | **PROVED** |
| \(\partial_1\partial_2=0\), \(\operatorname{rank}_{\mathbb Q}D_2=129\) | **EXACT_CERTIFICATE** |
| \(P_{Q_6}=D_2D_2^T/240\) is PSD, trace 4, diagonal \(1/48\) | **PROVED / EXACT_CERTIFICATE** |
| Exact nonzero spectrum of \(D_2D_2^T\) | **PROVED** from cubical tensor-product Hodge decomposition |
| H3 polynomial trace contributions \(60+3+6=69\) | **EXACT_CERTIFICATE** |
| \(1/240\) is the uniform Q6 plaquette averaging weight | **PROVED** |
| \(U^TP_{Q_6}U=L_{H_3}^2/240\) for an isometry \(U\) | **REFUTED** by trace |
| A different geometrically derived H3–Q6 intertwiner or normalization | **OPEN** |
