# Analytic assembly lemma for the Q6 cubical 2+2 / Palatini comparison

## Status

**PROVED (finite-dimensional algebraic identity for the implemented action and its 80-term logarithm polynomial).** This is an identity of the definitions and the product rule. It is not an independent discrete Stokes theorem, nor a statement about the untruncated principal matrix logarithm.

The numerical factorial audit in CI run #18 (PR #734) is an implementation cross-check of this lemma on 144 link-generator cases for each placement convention. The proof below explains why the matched corner is the one that must agree.

## 1. Cell variables

Fix an oriented coordinate 4-cell (C=(b; i_1,i_2,i_3,i_4)), with its ordered free directions denoted (f_0,f_1,f_2,f_3).

For each free direction (f_p), the action defines the cell coframe by averaging the eight parallel-transported directional edge coframes:
[
 e_p^a(C)=\frac18\sum_{\epsilon\in\{0,1\}^3}
 \left[\operatorname{Ad}_{P_{b\to s_\epsilon}}
 E_{(s_\epsilon,s_\epsilon+e_{f_p})}\right]^a.
]
Here (s_\epsilon) ranges over the eight vertices of the three-dimensional transverse cube, and all terms are transported to the cell base (b).

For a complementary pair (k,l), the curvature variable is the average of the four parallel-transported face logarithms:
[
 F_{kl}(C)=\frac14\sum_{\epsilon\in\{0,1\}^2}
 \operatorname{Ad}_{P_{b\to t_\epsilon}}
 \operatorname{Log}_{80}(H_{kl}(t_\epsilon)).
]
The polynomial used in the code is
[
 \operatorname{Log}_{80}(I+Z)
 =\sum_{n=1}^{80}\frac{(-1)^{n+1}}n Z^n.
]
The subscript is essential: this note concerns the implemented polynomial, not an exact principal logarithm unless a separate convergence/branch argument is supplied.

## 2. Action and the 2+2 split

With the orientation and internal-index convention of the implementation, the cell action is
[
 S_C=\sum_{p<r}
 \epsilon_{prkl}\,
 \epsilon_{abcd}\,
 \frac{e_p^a e_r^b F_{kl}^{cd}}{\eta_d},
 \qquad \{k,l\}=\{f_0,f_1,f_2,f_3\}\setminus\{f_p,f_r\}.
]
Define the half-antisymmetrized cell bivector
[
 B_{pr}^{ab}=\frac12(e_p^a e_r^b-e_p^b e_r^a).
]
Since \(\epsilon_{abcd}\) is antisymmetric in (a,b), direct exchange of the dummy indices gives
[
 \epsilon_{abcd}B_{pr}^{ab}F_{kl}^{cd}
 =\epsilon_{abcd}e_p^a e_r^bF_{kl}^{cd}.
]
Thus the code's half-antisymmetrized cell bivector, contracted over all ordered internal index pairs, is exactly the same algebraic factor as the action's (e_p^a e_r^b). There is no extra factor of two.

## 3. First variation

Let (U_e(t)=\exp(tX)U_e) on the varied canonical link, with all other links fixed. Write a dot for (d/dt|_{t=0}). Applying the ordinary product rule to the finite sum defining (S_C) gives
[
\begin{aligned}
\dot S_C
={}&\sum_{p<r}\epsilon_{prkl}\epsilon_{abcd}\eta_d^{-1}
\bigl(
 \dot e_p^a e_r^bF_{kl}^{cd}
 +e_p^a\dot e_r^bF_{kl}^{cd}
 +e_p^ae_r^b\dot F_{kl}^{cd}
\bigr).
\end{aligned}
]
Consequently the split used in the implementation is exact:
[
 \dot S_C=\dot S_C^{(e)}+\dot S_C^{(F)},
]
where
[
 \dot S_C^{(e)}
 =\sum_{p<r}\epsilon_{prkl}\epsilon_{abcd}\eta_d^{-1}
 (\dot e_p^ae_r^b+e_p^a\dot e_r^b)F_{kl}^{cd},
]
and
[
 \dot S_C^{(F)}
 =\sum_{p<r}\epsilon_{prkl}\epsilon_{abcd}\eta_d^{-1}
 e_p^ae_r^b\dot F_{kl}^{cd}.
]

The four-face average is finite and linear, so its derivative is the average of the four face derivatives. For each face, put (P=P_{b\to t}), (Omega=\operatorname{Log}_{80}(H)). Then
[
 F_{\text{face}}=P\Omega P^{-1}
]
and
[
 \dot F_{\text{face}}
 =\dot P\,\Omega P^{-1}
 +P\,\dot\Omega P^{-1}
 +P\Omega\,\frac{d}{dt}(P^{-1}).
]
Differentiating (PP^{-1}=I) yields
[
 \frac{d}{dt}(P^{-1})=-P^{-1}\dot P P^{-1}.
]
The middle term is the derivative of the implemented polynomial. With (Z=H-I), its exact forward recurrence is
[
 D(Z^n)=D(Z^{n-1})Z+Z^{n-1}D(Z),
 \quad D(Z)=\dot H,
]
with (D(Z^0)=0). This is precisely the recurrence implemented by `log_series_and_derivative`.

## 4. Identification with the matched 2+2 contraction

Insert the definition
[
 B_{pr}^{ab}=\tfrac12(e_p^ae_r^b-e_p^be_r^a)
]
and the derivative of the four-face average into
[
 \mathcal P_C
 =\sum_{p<r}\epsilon_{prkl}\epsilon_{abcd}\eta_d^{-1}
 B_{pr}^{ab}\dot F_{kl}^{cd},
]
where the contraction is over all ordered (a,b,c,d). By the antisymmetry identity in Section 2,
[
 \boxed{\mathcal P_C=\dot S_C^{(F)}.}
]
Summing over any selected collection of 4-cells preserves the identity by linearity:
[
 \boxed{\sum_C\mathcal P_C=\sum_C\dot S_C^{(F)}.}
]

This proves the matched assembly identity for the exact definitions used in the repository. It explains the successful factorial corner:
- **four-face sampling** is required because (F_{kl}(C)) in the action is the four-face average;
- **cell-averaged coframe bivector** is required because the action uses the cell coframes (e_p(C),e_r(C)), not a face-local Whitney product;
- **full transport derivative** is required because (F_{kl}(C)) contains (P\Omega P^{-1}), whose derivative has all three terms above.

The placement convention (AW or the symmetrized reverse placement) is not part of this identity once both sides use the same cell-defined (e_p,e_r,F_{kl}). This is consistent with the two 144/144 numerical matched-corner results.

## 5. What is and is not proved

**Proved:** the product-rule split and equality of the matched 2+2 contraction with the curvature-sector derivative of the implemented finite-dimensional action, for any link direction (X), any selected cells, and the same definitions/conventions.

**Numerically cross-checked:** the repository implementation on the 144 representative link-generator cases per placement in CI run #18, with maximum residual (5.55\times10^{-15}).

**Not proved here:**
1. that the four-face averaging and cell-coframe definitions are the unique geometrically natural discretization;
2. a discrete covariant Stokes theorem or a cochain-map theorem;
3. equality with a separately defined Whitney (D_A(E\wedge E)) Euler–Lagrange cochain;
4. convergence of the 80-term logarithm polynomial to a chosen principal logarithm on all face holonomies;
5. a continuum Palatini/Einstein–Cartan limit or field-equation equivalence.

The result is therefore a rigorous **assembly/variation lemma for the implemented action**, not a universal geometric theorem.
