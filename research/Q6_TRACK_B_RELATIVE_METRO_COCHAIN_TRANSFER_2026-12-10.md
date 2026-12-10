# Q6 Track B — exact cochain transfer into the relative métro

**Status: EXACT_COCHAIN_MAP from the cubical Q6 two-skeleton through the face-centre fan and into \(T_U\). The archive displacement-to-edge line-integral map is implemented; archive-backed prefix ranks, metric/Hodge values and prefix manifold/SDR claims remain OPEN.**

## 1. Factor the transfer

Let \(C^\bullet(Q_6^{(2)})\) be the oriented cubical cochain complex of the 64-vertex, 192-edge, 240-square two-skeleton. Let \(\Gamma\) be its face-centre fan triangulation, and let \(T_U\) be the relative staircase triangulation constructed in Q6_TRACK_B_RELATIVE_METRO_STAIRCASE_2026-12-10.md.

There are two explicit cochain maps:
\[
C^\bullet(Q_6^{(2)})\xrightarrow{E_\bullet}
C^\bullet(\Gamma)\xrightarrow{r^*}C^\bullet(T_U),
\qquad I_\bullet=r^*E_\bullet.
\]
The simplicial map \(r:T_U\to\Gamma\) fixes each original republic vertex and sends the midpoint \(m_{ab}\) of a cross-edge, \(a\in\Gamma\), \(b\notin\Gamma\), to \(a\). Every staircase simplex maps to a subset of its parent republic triangle, so \(r\) is simplicial. Its cochain pullback is therefore an exact cochain map.

## 2. Whitney extension on one square

Orient a square by \(v_0=v_{00},v_1=v_{10},v_2=v_{11},v_3=v_{01}\). Write the four positively axis-oriented boundary edge values as
\[
\alpha_0=y(v_0v_1),\quad \alpha_1=y(v_3v_2),\quad
\beta_0=y(v_0v_3),\quad \beta_1=y(v_1v_2).
\]
The tensor-product Whitney 1-form is
\[
\omega=((1-y)\alpha_0+y\alpha_1)\,dx
+((1-x)\beta_0+x\beta_1)\,dy.
\]
Its exact integrals along the four radial edges, oriented from the square centre \(c\) to \(v_0,v_1,v_2,v_3\), are
\[
\begin{aligned}
r_0&=-(3\alpha_0+\alpha_1+3\beta_0+\beta_1)/8,\\
r_1&=(3\alpha_0+\alpha_1-\beta_0-3\beta_1)/8,\\
r_2&=(\alpha_0+3\alpha_1+\beta_0+3\beta_1)/8,\\
r_3&=(-\alpha_0-3\alpha_1+3\beta_0+\beta_1)/8.
\end{aligned}
\]
The degree-zero extension assigns the centre the average of its four corner values. The degree-two extension assigns one quarter of the square 2-cochain to each oriented fan triangle \((c,v_i,v_{i+1})\). Stokes' theorem on each quarter-square gives
\[
d_\Gamma^0E_0=E_1d_{Q_6}^0,\qquad
d_\Gamma^1E_1=E_2d_{Q_6}^1.
\]
The implementation constructs the full \(304\times64\), \(1152\times192\), and \(960\times240\) matrices and checks both identities with zero floating-point defect; all coefficients are dyadic rationals.

## 3. Prefix restriction

The edge set of a staircase triangulation of \(\Delta^2\times\Delta^4\) consists exactly of comparable pairs of grid vertices. The exporter unions these 75 local edges over all 46,080 ambient cells and assigns each global edge the minimum birth rank of a parent cell containing it. Thus the degree-one cochain space of \(N_r\) is the coordinate subspace on
\[
E_r=\{e:\operatorname{birth}(e)<r\}.
\]
The restriction \(\rho_{1,r}\) is literal coordinate restriction, and the transported frame is
\[
Y_{s,r}=(I_1Y_s)|_{E_r},\qquad s=A,B.
\]
This gives one common transfer and a nested 305-stage edge filtration. It does not assert that the \(N_r\) are manifolds or that the restriction pieces have the required homology.

## 4. Application to the archived RGS modes

Once the hash-identified archive arrays are loaded, first interpret \(Q_{\rm tangent}J_A,Q_{\rm tangent}J_B\) as 64 vertex-major Cartesian nodal displacement fields. They are not edge cochains. Apply the oriented-edge line-integral map
\[
(\mathcal B_1u)_{(v,w)}=\tfrac12(u_v+u_w)\cdot(x_w-x_v)
\]
using the reconstructed point cloud and the archived edge orientation/order. This produces \(Y_A=\mathcal B_1Q_{\rm tangent}J_A\) and \(Y_B=\mathcal B_1Q_{\rm tangent}J_B\) in the 192-dimensional Q6 edge-cochain space. The actual métro frames are then \(I_1Y_A\) and \(I_1Y_B\), with no replacement by arbitrary three-planes or selected eigenvectors. The corrected nodal-to-edge map is implemented in scripts/audit_rgs_q6_anisotropic_triplets.py.

**No metric-isometry claim:** \(E_\bullet\) is a cochain prolongation, not an asserted mass isometry. The exact FEEC excess identity from the intrinsic Q6 refinement cannot be transplanted to \(T_U\) without separately assembling and checking the relevant masses and commuting projections.

## 5. Scope

**Exact:** the cubical-to-fan Whitney cochain map; the simplicial retraction pullback; the composite cochain map \(I_\bullet\); the nested prefix edge restrictions.

**Still OPEN:** actual archive-backed numerical \(Y_{A,r},Y_{B,r}\) reports; metric/Hodge assembly on \(T_U,N_r\); rank and anisotropy survival; \(N_r\) PL manifold recognition and collapse to \(\Gamma[W_r]\); boundary trace, terminal links, and \(H^0,H^1\) inclusion certificates. No proof of Adiprasito Theorem 9.2 is claimed.
