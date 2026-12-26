# Q6 Palatini: cubical pairing between the Cartan 3-cochain and link variations

## Status

**PROPOSED DISCRETE PAIRING — NOT YET IDENTIFIED WITH THE ACTION GRADIENT.**

This note defines a concrete, gauge-covariant candidate pairing for comparing the
3-cochain
\[
(D_A B_h)(c^3),\qquad B_h=E\wedge_h E,
\]
with a link variation \(\delta A\) on each four-dimensional coordinate cube.
It does not claim that the resulting scalar equals the derivative of the
implemented logarithmic-holonomy action. That equality is the next numerical
and analytic test.

## 1. Correct cell dimensions

The action routine **q6_four_cells()** enumerates
\[
\binom64 2^{6-4}=60
\]
oriented coordinate 4-cubes. The covariant coboundary routine
**q6_three_cells()** enumerates
\[
\binom63 2^{6-3}=160
\]
oriented coordinate 3-cubes. The 240 squares are the 2-faces used to build
\(B_h\). These are different cell families and must not be interchanged.

Fix a 4-cube
\[
C=(b; i_0<i_1<i_2<i_3),
\]
with lower vertex \(b\) and ordered free axes
\(I=(i_0,i_1,i_2,i_3)\). Write \(r\in\{0,1,2,3\}\) for a position
in this ordered list and \(m=i_r\) for the corresponding transverse axis.

Its two boundary 3-faces normal to \(m\) are denoted
\(f_{m,0}\) and \(f_{m,1}\). Their oriented tangent axes are the increasing
list \(I\setminus\{m\}\). The cochain value \((D_A B_h)(f_{m,s})\)
is the output of **all_covariant_three_cell_residuals**, with the same base-point
and upper-face transport conventions as that routine.

## 2. Whitney reconstruction of the complementary 1-form

Let \(\alpha_m(e)\in\mathfrak{so}(1,3)\) be the left-trivialized
variation assigned to a positively oriented edge \(e\) parallel to \(m\).
There are eight such edges in \(C\), indexed by the three transverse bits
\(\epsilon\in\{0,1\}^{I\setminus\{m\}}\).

Use the tensor-product lowest-order cubical Whitney reconstruction
\[
\alpha_m(x)=
\sum_{\epsilon\in\{0,1\}^{3}}
\left(\prod_{q\ne r}\lambda_{\epsilon_q}(x_q)\right)
\alpha_m(e_{m,\epsilon}),
\qquad
\lambda_0(t)=1-t,\quad \lambda_1(t)=t.
\]
The normal Whitney shape function of the face at side \(s\) is
\(\lambda_s(x_m)\). Consequently,
\[
\int_{[0,1]^4}
\lambda_s(x_m)
\prod_{q\ne r}\lambda_{\epsilon_q}(x_q)\,d^4x
=\frac12\,\frac18=\frac1{16}.
\]
This fixes the quadrature weight; it is not an adjustable fit parameter.

## 3. Orientation and gauge transport

The orientation sign for moving the ordered 3-form tangent block past the
normal 1-form is
\[
\sigma_r=(-1)^{3-r},
\]
because
\[
dx_{I\setminus\{i_r\}}\wedge dx_{i_r}
=(-1)^{3-r}\,dx_{i_0}\wedge dx_{i_1}
\wedge dx_{i_2}\wedge dx_{i_3}.
\]

All factors in a summand must be expressed in the 4-cube base frame. For each
face, transport its 3-cochain value from the face's lower vertex to \(b\)
using the same canonical monotone path convention as the existing cubical
transport code. For each parallel edge, transport its Lie-algebra variation
from the edge source to \(b\) by the adjoint action of the path transporter.
The path ordering must be identical to **cell_path()** / **_path_to_face()**.

Use the invariant internal epsilon contraction with exactly the same index
raising convention as the Palatini action:
\[
\langle X,Y\rangle_\epsilon
:=\frac12\epsilon_{abcd}X^{ab}Y^{cd},
\]
where the second internal index is raised/lowered using the repository's
\(\eta=(-1,1,1,1)\) convention wherever the stored arrays are mixed-index
rather than fully raised.

## 4. Candidate cell pairing

With \(\operatorname{PT}_{b\leftarrow f}\) and
\(\operatorname{Ad}_{b\leftarrow e}\) denoting the just-specified transports,
define
\[
\boxed{
\mathsf P_C(D_A B_h,\alpha)
=
\sum_{r=0}^{3}\sigma_r\,
\frac1{16}
\sum_{s=0}^{1}
\sum_{\epsilon\in\{0,1\}^{3}}
\left\langle
\operatorname{PT}_{b\leftarrow f_{i_r,s}}
 (D_A B_h)(f_{i_r,s}),
\operatorname{Ad}_{b\leftarrow e_{i_r,\epsilon}}
 \alpha(e_{i_r,\epsilon})
\right\rangle_\epsilon .
}
\]
The global pairing is the sum over the 60 four-cubes:
\[
\mathsf P_{Q_6}(D_A B_h,\alpha)
=\sum_{C\in q6\_four\_cells()}\mathsf P_C(D_A B_h,\alpha).
\]

This is the tensor-product Whitney integral of the reconstructed 3-form
against the complementary reconstructed 1-form, with explicit cubical
orientation, quadrature and base-point transport. Since adjacent 4-cubes share
faces and edges, the global sum intentionally includes each 4-cube's local
contribution; no quotient by incidence multiplicity is applied unless a
separate global assembly convention proves it necessary.

## 5. Comparison target

For a fixed link \(e\) and Lie-algebra generator \(X\), let
\(\alpha^{(e,X)}\) vanish on all other links and equal \(X\) on \(e\).
The two scalar quantities to compare are:

1. the analytic derivative
\[
\mathcal E_{e,X}
=\left.\frac{d}{dt}\right|_{0}
S_{\mathrm{Palatini}}[\exp(tX)U_e, E],
\]
computed by **action_directional_derivative_split(...)[total]**;

2. the candidate weak-form value
\[
\mathcal W_{e,X}
=\mathsf P_{Q_6}(D_A B_h,\alpha^{(e,X)}).
\]

The comparison must be performed for every one of the 192 links and all six
real generators, first on the identity (flat) connection and then on the
existing non-flat connection. Record signed values, absolute and relative
residuals, and the maximum residual. Do not normalize either side after
seeing the result. If the convention inherited from the variation
\(\delta S=\int B\wedge D_A\delta A\) introduces an overall minus sign,
that sign must be fixed in the derivation before examining the numerical
outcome.

## 6. Required checks before any identification claim

- **Gauge covariance:** transform links, coframes and the test variation
  together; the scalar pairing must be invariant.
- **Orientation:** reverse a 4-cube orientation and verify the expected sign.
- **Incidence:** verify that every local face and edge is attached to the
  correct 4-cube and that the 60-cell sum has no accidental duplicate or
  omission.
- **Flat connection:** compare at \(U_e=I\), where the face logarithm
  differential reduces to the holonomy differential at first order.
- **Non-flat connection:** repeat with the existing non-flat links, retaining
  all prefix, inverse-link and base-transport variations.
- **Step-free derivative:** use the analytic forward derivative already
  implemented; finite differences are a secondary independent check only.

## 7. Epistemic boundary

The following are distinct claims:

- **PROVED BY DEFINITION:** the coefficient \(1/16\) is the exact integral
  of the stated tensor-product Whitney shape functions on the unit 4-cube.
- **PROVED BY DEFINITION:** the orientation sign is
  \((-1)^{3-r}\) for the stated ordered coordinate convention.
- **OPEN:** the candidate pairing is gauge covariant under the full implemented
  non-abelian transport convention (must be tested in code).
- **OPEN:** \(\mathcal E_{e,X}=\pm\mathcal W_{e,X}\) for the implemented
  action and all link-generator directions.
- **OPEN:** equality on non-flat backgrounds, a discrete integration-by-parts
  theorem, and any continuum Palatini/Einstein--Cartan limit.

In particular, this construction is a declared comparison map between a
3-cochain and a link-space covector. It does not retroactively identify the
160-component 3-cochain with the 1152-component link covector.


## 8. Sign, boundary term, and action-quadrature caveat (binding correction)

For a degree-two field \(B\), the covariant Leibniz rule gives
\[
D_A(B\wedge\delta A)
=(D_A B)\wedge\delta A+B\wedge D_A\delta A.
\]
Therefore the continuum integration-by-parts identity is
\[
B\wedge D_A\delta A
=d\,\langle B\wedge\delta A\rangle
-(D_A B)\wedge\delta A,
\]
with the invariant internal pairing understood. Thus the **bulk sign is fixed
to minus**, not left as a fit choice:
\[
\delta_A S
=\text{boundary contribution}
-\int (D_A B)\wedge\delta A.
\]
Accordingly, in a discretization that exactly realizes this integration by
parts, the bulk candidate is \(-\mathsf P_{Q_6}\), plus the explicitly
assembled boundary contribution. The earlier wording in Section 5 suggesting
that the sign could be selected after the numerical comparison is superseded
by this derivation.

There is a second, independent obstruction to claiming equality at this
stage. The implemented Palatini action does **not** currently use the same
quadrature object as \(B_h\): it builds cell coframes by averaging eight
transported edge coframes and builds curvature from averages of four
transported face logarithms, then contracts them in a one-point cell action.
By contrast, \(B_h\) in the 3-cochain routine is the exact square integral of
the tensor-product Whitney interpolants. The derivative of the implemented
action therefore cannot be identified with the Whitney weak form merely by
invoking continuum integration by parts.

The 60 selected coordinate 4-cubes also do not yet constitute a demonstrated
closed oriented 4-cycle. Their 3-face boundary contributions must be assembled
with their actual incidence signs and multiplicities. No boundary cancellation
is to be assumed. The correct comparison target is consequently
\[
\mathcal E_{e,X}
\stackrel{?}{=}
-\mathcal W_{e,X}+\mathcal B_{e,X}
+\mathcal Q_{e,X},
\]
where \(\mathcal B_{e,X}\) is the explicitly computed boundary/incidence term
and \(\mathcal Q_{e,X}\) records the difference between the implemented
cell-average action quadrature and the Whitney product quadrature. These terms
must be derived from the discrete definitions, not fitted to the residual.

The implementation plan must therefore proceed in this order:

1. enumerate oriented incidences of every 3-face in the 60 action 4-cubes;
2. derive and compute the boundary/incidence assembly term;
3. derive the action's actual curvature-sector quadrature as a link-linear
   functional, without replacing its cell-average coframes by \(B_h\);
4. compute the Whitney pairing independently;
5. compare the three terms on flat and non-flat backgrounds, with all 192
   links and six generators;
6. only claim an identity if the residual is explained by independently
   derived boundary and quadrature terms.

Until then the pairing is a **well-defined candidate weak-form comparison**,
not a proved discrete Palatini field equation.


## 9. Exact incidence boundary of the 60-cube action chain

The non-closure warning can be sharpened combinatorially. Give every one of
the 60 coordinate 4-cubes its increasing-axis orientation and coefficient
\(+1\), exactly as in the current q6_four_cells() sum. For a 4-cube with
ordered axes \(I=(i_0<i_1<i_2<i_3)\), its cubical boundary is
\[
\partial C
=\sum_{r=0}^{3}(-1)^r
\bigl(C_{r,+}-C_{r,-}\bigr).
\]

Fix any 3-cube with free-axis set \(J\), \(|J|=3\), and fixed bits
\(s_m\in\{0,1\}\) on the three complementary axes \(m\notin J\). It is a
boundary face of exactly three of the selected 4-cubes: for each
\(m\notin J\), free the axis \(m\) and retain the other two fixed bits.
Its coefficient in the total boundary is therefore
\[
c(J,s)=
\sum_{m\notin J}
(-1)^{\,|\{j\in J:j<m\}|}(2s_m-1).
\]
The three summands are independently \(+1\) or \(-1\), since the three fixed
bits vary independently. Hence this coefficient is never zero. For each
fixed \(J\), among its eight choices of fixed bits the distribution is:
one coefficient \(+3\), one coefficient \(-3\), three coefficients \(+1\),
and three coefficients \(-1\). Across all 20 choices of \(J\), the 160
oriented 3-cubes have boundary-coefficient distribution
\[
\#(c=+3)=20,\quad \#(c=-3)=20,\quad
\#(c=+1)=60,\quad \#(c=-1)=60.
\]
Thus the unweighted sum of the 60 positively oriented coordinate 4-cubes is
**not a 4-cycle**, and in fact every one of the 160 3-cubes has nonzero
incidence coefficient. Any integration-by-parts comparison must retain this
boundary chain (and its gauge transports); it cannot discard it as an
unverified cancellation.

This is a chain-level incidence result, independent of the numerical
connection, coframes, logarithm truncation, or floating-point implementation.


## 10. Executable boundary/bulk decomposition

The new audit script at
audits/rgs_q6_cartan_boundary_whitney_decomposition.py computes, for a test
variation on a canonical link and one of the six real generators:

- the exact forward derivative of the implemented action, split into its
  coframe and curvature sectors;
- the 4D tensor-product Whitney bulk pairing of the independently computed
  3-cochain \(D_A B_h\) with the link variation (weight \(1/16\));
- the 3D tensor-product Whitney boundary pairing of \(B_h\) with the link
  variation on the actual boundary chain (weight \(1/8\)), multiplied by
  the exact incidence coefficients from Section 9;
- the signed remainder
  \[
  R_{e,X}=\mathcal E_{e,X}-
  \left(\mathcal B_{e,X}-\mathcal W_{e,X}\right).
  \]

The script evaluates both the identity-link background and the existing
non-flat link background. It supports a --max-links debug option; omitting
that option requests all 192 links and all six generators. The output retains
every signed component and reports the maximum and mean absolute remainder.
The remainder is explicitly named
unexplained_quadrature_assembly_difference: it is a measured discrepancy,
not a correction fitted to force an identity.

The accompanying test
tests/test_rgs_q6_cartan_boundary_whitney_decomposition.py checks the exact
160-face incidence distribution and formula, and checks finiteness of the
boundary, bulk and analytic derivative quantities on one-link samples of
both backgrounds. These tests do not assert that the weak-form identity
holds.

The action derivative includes the connection dependence of the transported
cell coframes as well as that of the face logarithms. This is why the
coframe-sector derivative is retained separately and why the remainder
cannot yet be called a pure curvature quadrature error. A genuine discrete
integration-by-parts theorem would have to account for this transport
dependence and the different cell-average versus Whitney quadratures.


## 11. Internal bivector normalization correction

The executable square cochain face_wedge_coframe stores the raw
antisymmetric tensor
\[
B_{\mathrm{raw}}^{ab}=E_i^aE_j^b-E_i^bE_j^a
\]
with no factor \(1/2\). The action, however, contracts the ordered
directional product \(e_p^a e_r^b\) only for \(p<r\). Since
\[
\epsilon_{abcd}B_{\mathrm{raw}}^{ab}F^{cd}
=2\epsilon_{abcd}e_p^a e_r^bF^{cd},
\]
the comparison pairing must include a factor \(1/2\). The contraction
convention in Sections 3–4 is therefore
\[
\langle B_{\mathrm{raw}},X\rangle_\epsilon
=\frac12\epsilon_{abcd}B_{\mathrm{raw}}^{ab}X^{cd},
\]
with the same \(\eta\)-raising convention as the action. The audit's
epsilon_pair routine now includes this factor. It is fixed algebraically,
not tuned from the comparison output.


## 12. First executed numerical decomposition (one link, one generator)

The focused Actions workflow executed the complete decomposition for the
canonical link \(e=(0,1)\) and generator index \(0\) (the first boost generator)
on both the identity-link background and the existing non-flat background.
This is a one-direction diagnostic, not the full \(192\times6\) covector.

### Flat identity-link background

\[
\begin{aligned}
\mathcal E_{(0,1),0}&=0.500000000000000,\\
\mathcal B_{(0,1),0}&=0.500000000000000,\\
\mathcal W_{(0,1),0}&=0,\\
\mathcal B-\mathcal W&=0.500000000000000,\\
R_{(0,1),0}&=0.
\end{aligned}
\]
The action derivative splits as coframe sector \(0\) and curvature sector
\(0.5\). For this sampled flat direction, the proposed boundary-minus-bulk
decomposition matches exactly at displayed precision.

### Existing non-flat background

\[
\begin{aligned}
\mathcal E_{(0,1),0}&=0.5206975892022434,\\
\mathcal E^{(e)}_{(0,1),0}&=-0.005928654522326908,\\
\mathcal E^{(F)}_{(0,1),0}&=0.5266262437245703,\\
\mathcal B_{(0,1),0}&=0.4869418533311116,\\
\mathcal W_{(0,1),0}&=-0.011252591270369648,\\
\mathcal B-\mathcal W&=0.49819444460148127,\\
R_{(0,1),0}&=0.022503144600762137.
\end{aligned}
\]
The curvature-sector discrepancy is
\[
\mathcal E^{(F)}-(\mathcal B-\mathcal W)
=0.028431799123089074,
\]
and adding the independently computed coframe-sector derivative gives
\[
0.028431799123089074-0.005928654522326908
=0.022503144600762166,
\]
agreeing with the reported total remainder up to floating-point rounding.

### Interpretation

The flat sample supports the sign, incidence and normalization conventions in
this one direction. The non-flat sample **does not satisfy** the proposed
boundary-minus-bulk identity: its residual is nonzero and decomposes into a
curvature/quadrature/transport discrepancy plus the separately computed
coframe-transport derivative. No universal equality is claimed. The next
mathematical task is to derive these two non-flat contributions from the
specific four-cube action quadrature and transport paths, rather than to
calibrate or subtract the measured residual.

The sample and four unit tests passed in GitHub Actions run
51972091961 (workflow “Q6 Cartan boundary Whitney decomposition”). The test
suite verifies finiteness and incidence, while the numerical sample supplies
the explicit values above. The full 192-link by six-generator sweep remains
unexecuted.


## 13. Cellwise isolation of the non-flat remainder

A second audit,
`audits/rgs_q6_cartan_cellwise_discrepancy.py`, now resolves the comparison
on each of the 60 oriented action 4-cubes separately. For a fixed varied link
and Lie-algebra generator, and for each cell (C), it computes

[
R_C=mathcal E_C-
left(mathcal B_C-mathcal W_Cight),
]

where:

- (mathcal E_C) is the analytic derivative of the implemented cell action,
  obtained by restricting `action_directional_derivative_split` to the
  singleton cell ((C));
- (mathcal W_C) is the local four-dimensional Whitney bulk pairing on
  that same cell, with weight (1/16);
- (mathcal B_C) is the boundary pairing over the six oriented 3-faces of
  that cell, using the cell's own incidence coefficient
  ((-1)^r(2s-1)) and the square Whitney weight (1/8).

The local boundary coefficient is deliberately (pm1), before assembly.
Summing local cell boundaries reproduces the global coefficients
(pm1,pm3) from Section 9. This prevents a global incidence multiplicity
from being applied prematurely to an individual cell contribution.

The audit retains all 60 signed rows, the action coframe and curvature
sectors, the ten largest absolute cell remainders, and the sums of every
column. It independently recomputes the original global audit for the same
link/generator and checks that the sums of local action, boundary, bulk and
remainder agree with the global implementation to numerical precision.
No cellwise correction is fitted.

The focused workflow now executes the decomposition for edge ((0,1)),
generator 0, on both the identity-link and existing non-flat backgrounds,
then runs the local/global reconciliation tests. This is still a one-direction
diagnostic: it does not establish a general discrete integration-by-parts
identity, nor does it replace the pending (192\times6) sweep. The cellwise
numerical output must be read from the corresponding Actions run; this section
does not pre-empt its result.


## 14. Executed cellwise and transport-resolved result

The cellwise audit was executed by GitHub Actions run
[\#31](https://github.com/actions/runs/51973011001), job
\`boundary-whitney-tests\`, on the canonical variation
\(e=(0,1)\), generator \(X_0\) (boost index 0). Both the identity and
existing non-flat backgrounds were evaluated over all 60 action 4-cubes.
The workflow completed successfully, including the global and cellwise
unit tests.

The derivative was further resolved analytically into three pieces. Writing
\(P\) for the monotone path transporter from the 4-cube base to a face base,
\(\Omega=\operatorname{Log}_{80}(H)\), and
\(F=P\Omega P^{-1}\), the exact product rule is

\[
\dot F=
\underbrace{\dot P\,\Omega P^{-1}
+P\Omega\,\dot P^{-1}}_{\text{base-transport derivative}}
+
\underbrace{P\dot\Omega P^{-1}}_{\text{face holonomy/log derivative}},
\qquad
\dot P^{-1}=-P^{-1}\dot P P^{-1}.
\]

The audit maps these two matrix contributions separately to the Lorentz
bivector representation and contracts them with the same averaged cell
coframes used by the action. The coframe derivative is separately the
derivative of its eight transported edge coframes. Thus, cellwise,

\[
\mathcal E_C
=\mathcal E_C^{e\text{-transport}}
+\mathcal E_C^{F\text{-base-transport}}
+\mathcal E_C^{F\text{-holonomy/log}}.
\]

The three-sector reconstruction agrees with the existing two-sector
analytic derivative to below \(10^{-10}\) in every cell in both backgrounds.

### Flat identity-link control

All 60 local remainders vanish. The sums are

\[
\mathcal E=0.5,\quad
\mathcal B=0.5,\quad
\mathcal W=0,\quad
\sum_C R_C=0.
\]

The three derivative sectors sum to \(0+0+0.5\), respectively. The
local-to-global reconciliation errors are exactly zero at displayed
precision.

### Existing non-flat background

For the same link and generator, summing the 60 local cells gives

\[
\begin{aligned}
\mathcal E^{e\text{-transport}}&=-0.005928654522326917,\\
\mathcal E^{F\text{-base-transport}}&=+0.027880085311068906,\\
\mathcal E^{F\text{-holonomy/log}}&=+0.49874615841349995,\\
\mathcal E&=+0.5206975892022422.
\end{aligned}
\]

The independent Whitney terms remain

\[
\mathcal B=0.48694185333111195,\qquad
\mathcal W=-0.01125259127036965,
\]
so
\[
\mathcal B-\mathcal W=0.49819444460148155,\qquad
\sum_C R_C=0.022503144600760618.
\]

This yields the analytically resolved identity of measured components

\[
\boxed{
\sum_C R_C
=
\mathcal E^{e\text{-transport}}
+\mathcal E^{F\text{-base-transport}}
+\left(\mathcal E^{F\text{-holonomy/log}}-(\mathcal B-\mathcal W)\right)
}
\]

with the last, non-transport quadrature/log difference equal to

\[
0.49874615841349995-0.49819444460148155
=0.00055171381201840.
\]

Thus the main part of this sampled non-flat remainder is not an unexplained
face-log error: it is the explicit derivative of the base-point transport
paths, with contributions from both the averaged coframe and the based
curvature. The remaining \(5.52\times10^{-4}\) is the mismatch between the
implemented face-log derivative contraction and the independently assembled
Whitney boundary-minus-bulk pairing. This is a decomposition for this
background/direction, not a universal identity.

### Local support of the non-flat remainder

Exactly ten of the 60 cells contribute for the edge \((0,1)\): these are
the ten 4-cubes containing that edge, with free axes
\((0,i,j,k)\), where \(\{i,j,k\}\) ranges over the 3-subsets of
\(\{1,2,3,4,5\}\), and lower base vertex \(0\). The other 50 cells have
zero contribution because they do not contain the varied link.

The ten local remainders, ordered by the cell enumeration, are:

| Cell | Free axes | \(R_C\) |
|---:|:---|---:|
| 0 | (0,1,2,3) | +0.006319137118542373 |
| 4 | (0,1,2,4) | −0.000674766145888537 |
| 8 | (0,1,2,5) | −0.005928626984950669 |
| 12 | (0,1,3,4) | −0.006458691104460015 |
| 16 | (0,1,3,5) | +0.008713753427756654 |
| 20 | (0,1,4,5) | +0.002904656845889698 |
| 24 | (0,2,3,4) | +0.009401973300626698 |
| 28 | (0,2,3,5) | +0.012608921286068608 |
| 32 | (0,2,4,5) | +0.001159725652846222 |
| 36 | (0,3,4,5) | −0.005542938795670416 |

The largest absolute local discrepancy is therefore
\(0.012608921286068608\), at cell 28, axes \((0,2,3,5)\).
The signed cell remainders sum to \(0.022503144600760618\).

### Independent reconciliation

The sums of the cellwise action, boundary, bulk and remainder agree with
the separate global implementation with absolute errors

\[
\begin{aligned}
|\Delta\mathcal E|&=1.22\times10^{-15},\\
|\Delta\mathcal B|&=3.33\times10^{-16},\\
|\Delta\mathcal W|&=1.73\times10^{-18},\\
|\Delta R|&=1.52\times10^{-15}.
\end{aligned}
\]

This validates the cellwise assembly for the tested direction. It does not
validate the proposed discrete integration-by-parts identity: the measured
non-flat remainder remains nonzero. The next extension is to repeat this
transport-resolved analysis over the full \(192\times6\) link-generator
covector, or first over a stratified sample of links that separates edge
position and incidence type.


## 15. Coordinate-axis stratified link/generator sweep

The optimized incident-cell audit was extended to two link positions for each
of the six coordinate directions, with all six Lorentz generators at every
selected link. The reproducible sample is:

| Coordinate axis | Selected links | Directions |
|---:|:---|---:|
| 0 | (0,1), (32,33) | 12 |
| 1 | (0,2), (32,34) | 12 |
| 2 | (0,4), (32,36) | 12 |
| 3 | (0,8), (32,40) | 12 |
| 4 | (0,16), (32,48) | 12 |
| 5 | (0,32), (16,48) | 12 |
| **Total** | **12 links** | **72** |

Every direction was evaluated on its ten incident 4-cubes. The workflow
completed successfully in Actions run
[\#45](https://github.com/actions/runs/51998161810), including the global
boundary/Whitney tests and the cellwise reconciliation tests.

Across the 72 sampled link-generator directions on the existing non-flat
background:

\[
\begin{aligned}
\max |R| &= 0.06553958272081341,\\
\operatorname{mean}|R| &= 0.021470314385979006,\\
\max |\mathcal E^{e\text{-transport}}
+\mathcal E^{F\text{-base-transport}}|
&=0.04939911028313332,\\
\max |\mathcal E^{F\text{-holonomy/log}}-(\mathcal B-\mathcal W)|
&=0.039509092812127555.
\end{aligned}
\]

The axis-resolved mean absolute remainders are:

| Axis | Mean \(|R|\) | Maximum \(|R|\) |
|---:|---:|---:|
| 0 | 0.016672129592400844 | 0.03517156863668085 |
| 1 | 0.02278452443635483 | 0.04296198118025341 |
| 2 | 0.01903695252511988 | 0.044382083830879306 |
| 3 | 0.02554774873069641 | 0.04337960329439399 |
| 4 | 0.016053215730581764 | 0.050297327439402954 |
| 5 | 0.028727315300720316 | 0.06553958272081341 |

The generator-resolved mean absolute remainders are:

| Generator | Mean \(|R|\) | Maximum \(|R|\) |
|---:|---:|---:|
| 0 | 0.02301359728627135 | 0.05303099642740789 |
| 1 | 0.025798988649549773 | 0.050297327439402954 |
| 2 | 0.018839961291045187 | 0.06553958272081341 |
| 3 | 0.02268764600649552 | 0.046277095967401614 |
| 4 | 0.019551720269331455 | 0.032435557038711225 |
| 5 | 0.01892997281318076 | 0.03517156863668085 |

The nonzero remainder persists on every coordinate axis in this sample.
Its decomposition is not uniform: some directions are dominated by the
explicit coframe/base-transport terms, while others retain a substantial
holonomy/log versus Whitney gap. In particular, the maximum sampled
holonomy/Whitney gap is \(0.039509092812127555\), so the small gap observed
for the original link \((0,1)\), generator 0, is not representative of
all directions.

This is a coordinate-axis stratified diagnostic, not the full
\(192\times6=1152\) link-generator covector. It establishes neither a
universal bound nor a discrete integration-by-parts identity. The next
mathematical target is to identify the local algebraic source of the
holonomy/log–Whitney mismatch, now that the explicit transport contribution
has been separated across all six coordinate directions.
