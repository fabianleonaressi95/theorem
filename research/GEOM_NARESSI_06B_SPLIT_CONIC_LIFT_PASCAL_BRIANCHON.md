# GEOM-NARESSI-06B — Split lift of the fixed conic and Pascal–Brianchon incidence

**Parent:** GEOM-NARESSI-06, PR #2028.  
**Status:** exact real-projective/topological statement plus exact rational incidence regression.  
**No physical interpretation is assumed.**

## 1. Main theorem: the real conic lift splits

Let
\[
C=\{[X:Y:Z]\in\mathbb{RP}^2:XZ-Y^2=0\}
\]
and let
\[
\pi:S^2\to\mathbb{RP}^2,\qquad (X,Y,Z)\mapsto[X:Y:Z]
\]
be the antipodal quotient, where \(S^2\subset\mathbb R^3\) is the unit sphere.

Define, for \([s:t]\in\mathbb{RP}^1\),
\[
v_\pm([s:t])=
\pm\frac{(s^2,st,t^2)}
{\sqrt{s^4+s^2t^2+t^4}}.
\]
These maps are well-defined under rescaling \((s,t)\mapsto(\lambda s,\lambda t)\), because numerator and denominator both scale by \(\lambda^2\) for real nonzero \(\lambda\).

Then:
1. \(v_\pm([s:t])\in S^2\) and satisfy \(XZ-Y^2=0\).
2. Each \(v_\pm\) is an embedding of \(\mathbb{RP}^1\cong S^1\) into \(S^2\).
3. Their images are disjoint: on the plus branch \(X,Z\geq0\), and on the minus branch \(X,Z\leq0\); equality of a point from both branches would force \(s=t=0\), which is excluded.
4. Every point of \(\pi^{-1}(C)\) belongs to one of these branches, since every nonzero real solution of \(XZ=Y^2\) is proportional to \((s^2,st,t^2)\) with either an overall positive or negative scalar.

Therefore
\[
\boxed{\pi^{-1}(C)=C_+\sqcup C_-\cong S^1\sqcup S^1.}
\]
The restriction of \(\pi\) to either component is a homeomorphism onto \(C\). This is the split lift of a real nondegenerate conic. It is not the lift of a projective line: the preimage of a projective line is one great circle, mapping two-to-one onto that line.

## 2. Tangent conic and dual split

At \(v([s:t])=(s^2,st,t^2)\), the tangent line to \(C\) has coefficients
\[
\ell([s:t])=(t^2,-2st,s^2).
\]
It satisfies the dual-conic equation
\[
B^2-4AC=0
\]
in dual coordinates \([A:B:C]\). Its normalized lifts likewise split into two antipodal circles in the dual unit sphere. Thus the point-conic and its dual tangent conic have matching two-branch descriptions.

## 3. Pascal incidence on the lifted conic

Choose six distinct parameters \\([s_i:t_i]\\) on one fixed branch \\(C_+\\), and use their projective images as the vertices of a hexagon. In the affine chart \\([s_i:t_i]=[1:r_i]\\), the chord through parameters \\(r_i,r_j\\) has the exact line-coordinate vector
\\[
L(r_i,r_j)=(r_ir_j,-(r_i+r_j),1).
\\]
The three opposite-side intersections are collinear by Pascal's theorem. The covering map sends every projective line to its full preimage, a great circle in \(S^2\). Hence the three intersection points have lifts lying on the great circle over the Pascal line. Each intersection point has two antipodal lifts; the incidence lift is set-valued until a sign convention for those derived intersection points is chosen.

The conic branch supplies a consistent choice for the six vertices, but does **not** by itself choose signs for every constructed intersection. This distinction prevents an unjustified claim of a globally canonical signed Pascal line.

## 4. Brianchon incidence in the dual sphere

Choose six distinct tangent lines on one branch of the dual conic. Their six dual points form a hexagon inscribed in that dual conic. Pascal in the dual plane is exactly Brianchon in the primal plane: the three diagonals joining opposite vertices of the circumscribed hexagon are concurrent. The dual-sphere lift has the same antipodal two-branch structure. As above, the incidence is exact, while a signed lift of the constructed concurrency point requires an additional sign convention.

## 5. What the fixed deformation does and does not imply

For
\[
Q_u:XZ-Y^2-uW^2=0,
\]
the restriction to \(W=0\) is the same conic \(C\) for every \(u\). Therefore any fixed six points on \(C\), their six joining chords, the Pascal line, and the corresponding dual tangent/Brianchon configuration are independent of \(u\) as projective boundary data.

This is a precise boundary-invariance statement. It does **not** prove that interior points, tangent planes, or a transport connection on the varying quadrics preserve a chosen signed lift. Such a transport theorem remains OPEN.

## 6. Exact rational incidence regression

The companion script uses rational arithmetic to check one nondegenerate six-point Pascal configuration and its dual Brianchon configuration. These tests are regression certificates for the formulas, not substitutes for the general theorems.

- Pascal: for six distinct rational parameters, compute the six chord lines, three opposite-side intersections, and their determinant.
- Brianchon: compute six tangent lines, the six consecutive vertices, three opposite-vertex diagonals, and the determinant of their line-coordinate vectors.

The determinants must vanish exactly over \(\mathbb Q\).

## 7. Epistemic register

- **PROVED:** the lifted conic is exactly two disjoint circles; each maps homeomorphically to the projective conic.
- **PROVED (classical projective theorem):** Pascal and dual Brianchon incidence; their incidence lifts to great-circle incidence under \(S^2\to\mathbb{RP}^2\).
- **EXACT_CERTIFICATE:** rational-arithmetic regression for one generic six-parameter configuration; fixedness of the conic under the family \(Q_u\).
- **OPEN:** canonical sign selection for Pascal intersections and Brianchon concurrency; canonical transport of signed data through the interior of \(Q_u\); compatibility with Q6, Fano fibres, Majorana sectors and binocular interpretation.

## 8. Literature anchors

- Encyclopedia of Mathematics, “Pascal theorem”: opposite-side intersections of a conic hexagon are collinear; Brianchon is its dual.
- Projective geometry text, “The Pascal and Brianchon Theorems” (Polish Academy of Sciences digital repository): explicit dual formulation.
- Standard real projective geometry: the antipodal cover \(S^2\to\mathbb{RP}^2\); the split is established here by the explicit degree-two parametrization above.

The key new structural fact is the split real lift of this oval conic. The further Naressi claim is not that Pascal's theorem changes, but that its fixed projective boundary data admits two distinct, globally coherent *vertex* branches. Signed derived incidences still require extra orientation data.


## 9. Global sheet exchange: incidence is even, orientation is odd

Let six ordered conic lifts be \(v_i^+=(1,r_i,r_i^2)\) in the affine parameter chart, and let \(v_i^-=-v_i^+\) denote the opposite branch.

For every pair,
\[
v_i^-\times v_j^-=(-v_i^+)\times(-v_j^+)=v_i^+\times v_j^+.
\]
Thus every chord line, every opposite-side intersection, and the Pascal line obtained from these cross products is unchanged by a simultaneous global sheet exchange. The dual tangent points
\[
\ell_i^+=(r_i^2,-2r_i,1),\qquad \ell_i^-=-\ell_i^+
\]
have the same property: all dual joining lines are unchanged, so the Brianchon concurrency configuration is also blind to the global branch swap.

By contrast, the oriented point chirotope
\[
\chi(i,j,k)=\operatorname{sgn}\det(v_i,v_j,v_k)
\]
changes sign:
\[
\det(v_i^-,v_j^-,v_k^-)=-\det(v_i^+,v_j^+,v_k^+).
\]
For \(v(r)=(1,r,r^2)\) and \(r_i<r_j<r_k\), the determinant is the Vandermonde product
\[
(r_j-r_i)(r_k-r_i)(r_k-r_j)>0.
\]
Therefore the two conic branches have opposite oriented-matroid chirotopes even though all ordinary Pascal/Brianchon incidences coincide.

**Interpretation boundary:** this is a precise separation between projective incidence (even under global sign reversal) and oriented-matroid data (odd under it). It does not yet identify the branch with positive/negative energy, time direction or an eye. The ordered orientation of the parameter circle and the ambient E–N–Z orientation must be fixed before using the chirotope as a canonical signed invariant.

This is the key reason to retain both data layers:
- the conic branch label / chirotope records orientation;
- Pascal and Brianchon record projective incidence and cannot by themselves recover that label.
