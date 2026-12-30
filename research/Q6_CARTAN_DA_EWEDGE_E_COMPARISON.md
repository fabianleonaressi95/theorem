# Q6: comparison with the discrete covariant Euler–Lagrange operator D_A(E wedge E)

## Status

**PROVED (structural distinction and first-variation formula). OPEN (operator-level equality with a separately defined cubical D_A(E wedge E)).**

This note continues the analytic assembly lemma and factorial comparison. It deliberately does not identify the link derivative with a covariant coboundary without an additional theorem.

## 1. Two different objects

The implemented action is a function of link variables U and edge-coframe variables E:
\[
S[U,E]=\sum_C S_C[U,E].
\]
Its connection equation is the left-trivialized derivative
\[
\mathcal E_e(X)=\left.\frac{d}{dt}\right|_{0}
S[U^{(e,t)},E],\qquad U_e^{(e,t)}=\exp(tX)U_e,
\]
for every link e and every X in sl(2,C).

A discrete covariant Euler–Lagrange operator D_A(E wedge E), by contrast, must first be defined as a cochain in the dual link space. It requires a specified face 2-cochain B, parallel transports to a common link frame, signed face-link incidence, and an internal pairing. The existing scalar cubical coboundary routine is not this nonabelian covariant operator.

## 2. Exact link variation of a plaquette

For an oriented plaquette H=U_0 U_1 U_2 U_3, varying its first factor by U_0(t)=exp(tX)U_0 gives dot H=XH. If the varied link occurs after a prefix P, its insertion is conjugated by P. A reversed occurrence contributes the derivative of the inverse:
\[
\frac{d}{dt}U(t)^{-1}=-U^{-1}\dot U U^{-1}.
\]
The complete derivative sums all occurrences with orientation signs and prefix conjugations.

## 3. The logarithm differential is an extra operator

The action uses the polynomial
\[
L_{80}(H)=\sum_{n=1}^{80}\frac{(-1)^{n+1}}n(H-I)^n.
\]
Its exact derivative is
\[
\dot L_{80}
=\sum_{n=1}^{80}\frac{(-1)^{n+1}}n
\sum_{r=0}^{n-1}(H-I)^r\dot H(H-I)^{n-1-r}.
\]
This is the Fréchet derivative of the implemented polynomial. It is not generally equal to the Lie-algebra insertion H^{-1} dot H. For an analytic logarithm, the corresponding differential is related to dexp inverse, with branch and domain conditions.

The action-derived link equation therefore contains plaquette incidence, prefix conjugations, the Fréchet derivative of Log_80, cell-base transports, and derivatives of those transports. A bare incidence sum of transported bivectors omits terms.

## 4. A candidate covariant incidence operator

Once a face bivector B_f and transports are specified, a natural covariant incidence candidate is
\[
(D_A B)_e=\sum_{f\supset e}\operatorname{sgn}(e,f)
\operatorname{Ad}_{P_{e\leftarrow f}}B_f.
\]
This remains a definition template until face/cell quadrature, transport paths, and internal dualization are fixed.

The action-derived equation instead has schematic form
\[
\mathcal E_e=\sum_{C\supset e}\sum_{f\subset C}
\operatorname{sgn}(e,f)\,
\mathcal T_{C,f,e}^{*}
\bigl(B_C,D\operatorname{Log}_{80}|_{H_f}(\dot H_f)\bigr)
+\text{transport-variation terms}.
\]
There is no automatic identity between these expressions.

## 5. Flat / linearized comparison

For H=I+Z near identity,
\[
L_{80}(I+Z)=Z-\frac12Z^2+\frac13Z^3-\cdots,
\]
and
\[
\dot L_{80}=\dot Z-\frac12(\dot Z Z+Z\dot Z)
+O(\|Z\|^2\|\dot Z\|).
\]
At a flat background H=I, the first variation is dot L_80=dot H. If transports are also linearized at identity, the link variation reduces to the ordinary signed incidence/insertion structure. This is the regime where comparison with a cubical covariant coboundary is plausible. It does not establish equality away from flatness.

## 6. Required audit

Implement two named operators on the same domain.

A. **Action-derived link Euler–Lagrange operator:** analytic directional derivative of the implemented action, including every plaquette occurrence, polynomial-log differential, cell-base transports, and transport derivatives. Cross-check with central finite differences at multiple step sizes.

B. **Declared cubical covariant incidence operator:** define the face bivector from the same cell-averaged coframes, choose face-to-link transports, sum signed incidences, and state internal dualization and normalization.

Then compute R_e=E_e-(D_A B)_e for all links and six real generators on flat and non-flat backgrounds. Test the flat linearization separately from the nonlinear residual. No equality theorem should be claimed unless this residual vanishes in a stated regime.

## 7. Epistemic status

- **PROVED:** the action variation contains the Fréchet derivative of the logarithm and derivatives of base transports.
- **PROVED:** identifying it with a bare covariant incidence sum is unjustified without accounting for those terms.
- **OPEN:** a fully specified cubical D_A(E wedge E) for this Q6 action.
- **OPEN:** equality on non-flat backgrounds.
- **OPEN:** continuum Palatini limit.

No numerical values for R_e are asserted here; the operator comparison has not yet been executed.


## 8. Executable audit added

The degree-aware implementation is now in:

- `audits/rgs_q6_cartan_da_ewedge_e_comparison.py`
- `tests/test_rgs_q6_cartan_da_ewedge_e_comparison.py`

It reuses the existing analytic variation module and the existing cubical 2-to-3 covariant coboundary module. It computes the 160 bivector-valued 3-cell outputs, checks gauge covariance, and checks the action's analytic link derivative against central finite differences at three step sizes on a fixed one-cell test.

The audit reports the two domains separately: 160 three-cell bivectors for (D_A(E\wedge E)), versus 192 links times 6 real Lie-algebra generators (1,152 scalar directional components) for the action link covector. It intentionally does not subtract these unlike objects or label their norm difference an Euler–Lagrange residual.

**Execution status:** source and tests committed; GitHub Actions run not yet observed for these commits. The numerical output and CI verdict remain pending. The next mathematical step is to define a discrete integration-by-parts pairing (including the cellwise cup/quadrature and boundary convention) that maps the 3-cochain to the dual link space.
