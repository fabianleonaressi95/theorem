# BGN nonconstant local system and exact obstruction to Fano descent

**Status:** exact algebraic construction and explicit obstruction; CI verification pending.  
**Depends on:** the BGN exterior-fiber certificate and the Q6–Fano–Heawood coefficient bridge.

## 1. The local BGN operator

Use the exterior basis of \(\Lambda^*(\mathbb R^6)^*\), indexed by masks \(m\in\{0,\ldots,63\}\), with
\[
H=e^{012}-e^{345},\qquad K=\varepsilon(H)+\varepsilon(H)^*.
\]
The already established exact annihilator is
\[
K(K^2-I)(K^2-2I)=0.
\]
Since \(K\) is real symmetric, its spectrum is contained in
\[
\{0,\pm1,\pm\sqrt2\}.
\]
Therefore
\[
A=I+2K
\]
is invertible: its possible eigenvalues are \(1,3,-1,1\pm2\sqrt2\), none of which is zero.

## 2. A flat cubical local system

On the standard six-cube, assign the stalk \(V=\mathbb Q^{64}\) to every cell. Give the six positively oriented coordinate directions the transports
\[
A_i=A^i,\qquad i=1,\ldots,6,
\]
and reverse edges the inverse transports. Every \(A_i\) is invertible. Since all are powers of the same operator,
\[
A_iA_j=A_jA_i.
\]
Thus every coordinate square has trivial holonomy:
\[
A_iA_jA_i^{-1}A_j^{-1}=I.
\]
These data define a rank-64 flat local system, equivalently a cellular sheaf with isomorphism restrictions after choosing cellwise trivializations. The associated cubical coboundary satisfies \(\delta^2=0\).

**Important qualification.** The cube is contractible, so this flat local system is gauge-trivial. It is a nonconstant presentation of a flat coefficient system, not a new topological local system with nontrivial monodromy. The BGN operator enters through the chosen parallel transports and hence through the chosen metric/trivialization.

## 3. The decisive obstruction: the BGN operator does not descend through the Fano quotient

Recall
\[
\pi(e_{(x,y)})=
\begin{cases}
e_{x+y},&x+y\ne0,\\
0,&x+y=0.
\end{cases}
\]
For \(K\) to induce an operator \(\bar K\) on the seven-dimensional Fano point module, it is necessary and sufficient that
\[
K(\ker\pi)\subseteq\ker\pi,
\]
equivalently that there exist \(\bar K\) with
\[
\pi K=\bar K\pi.
\]

This condition fails. In bit-mask notation (first block \(x\) in bits 0–2, second block \(y\) in bits 3–5), consider
\[
v=e_{(0,1)}-e_{(2,3)}=e_8-e_{26}.
\]
Both states have \(x+y=1\), so \(\pi(v)=0\). But the exterior operator satisfies
\[
K e_8=e_{15},\qquad K e_{26}=0,
\]
and the output state represented by mask 15 is \((x,y)=(7,1)\), with \(x+y=6\ne0\). Hence
\[
\pi(Kv)=e_6\ne0.
\]
Therefore
\[
\boxed{K(\ker\pi)\not\subseteq\ker\pi}
\]
and no induced BGN operator on the seven Fano point coefficients exists for this quotient.

The same obstruction applies to \(A=I+2K\), and to every transport \(A^i\) that would need to descend compatibly with \(\pi\): already the linear generator \(K\) fails the required kernel-invariance condition. In particular, the constant-sheaf quotient in the previous bridge cannot simply be declared a morphism of BGN local systems.

## 4. Corrected architecture

The valid structure is now a diagram with a controlled defect:
\[
\begin{array}{ccc}
\mathbb Q^{64} & \xrightarrow{K} & \mathbb Q^{64}\\
\downarrow\pi && \downarrow\pi\\
\mathbb Q^7 & \dashrightarrow & \mathbb Q^7
\end{array}
\]
where the dashed arrow is not defined. The defect is the nonzero map
\[
\mathfrak d_K:=\pi K|_{\ker\pi}:
\ker\pi\longrightarrow\mathbb Q^7.
\]
The exact rational audit gives
\[
\operatorname{rank}(\mathfrak d_K)=7,
\]
so the defect is surjective onto the entire seven-dimensional Fano point module, not merely nonzero. The audit also supplies the explicit witness above.

This suggests the next mathematically legitimate bridge: enlarge the seven-point coefficient stalk by precisely the image of the defect, or retain the 57-dimensional kernel as an extension sector, rather than quotienting it away. Any such extension must be specified by actual block matrices and checked for square-flatness.

## 5. Reproducible checks

Run:
\`\`\`bash
python3 scripts/audits/q6_bgn_sheaf_descent_audit.py
python3 -m unittest discover -s tests -p 'test_q6_bgn_sheaf_descent_audit.py' -v
\`\`\`

The audit checks:
- \(\operatorname{rank}\pi=7\) and \(\dim\ker\pi=57\);
- the explicit vector \(e_8-e_{26}\) lies in \(\ker\pi\);
- \(K(e_8-e_{26})=e_{15}\) and \(\pi(e_{15})=e_6\);
- \(I+2K\) is invertible;
- the six transports \(A,A^2,\ldots,A^6\) commute, so every square holonomy is identity;
- the exact rank of \(\mathfrak d_K\) is computed over \(\mathbb Q\), not floating point.

## 6. Literature boundary

Hansen–Ghrist, *Toward a Spectral Theory of Cellular Sheaves* (2019), supplies the correct framework: cellular sheaf coboundaries, Hodge Laplacians, sheaf morphisms, and the condition that a morphism intertwines coboundaries before one can infer a Laplacian relation. Their Proposition 5.9 gives the Laplacian conjugacy under the additional unitary condition on the next cochain degree; Proposition 5.10 gives isospectrality for pushforward along locally injective cellular maps. Neither result bypasses the kernel-invariance obstruction computed here.

Thus the present result is an exact local-system construction plus a no-descent theorem. It is not yet a Q6–Heawood Hodge intertwiner.

## 7. Status

| Statement | Status |
|---|---|
| \(A=I+2K\) is invertible | **PROVED** from the exact BGN annihilator |
| \(A,A^2,\ldots,A^6\) define a flat cubical local system | **PROVED** by commutativity |
| The local system is topologically nontrivial | **FALSE**; the cube is contractible |
| \(K\) descends to the Fano quotient | **DISPROVED** by explicit kernel witness |
| The old constant coefficient quotient is a morphism of BGN local systems | **DISPROVED** |
| Minimal Fano-compatible extension carrying the BGN defect | **OPEN** |
| Cubical/Heawood Hodge-Laplacian intertwining | **OPEN** |
