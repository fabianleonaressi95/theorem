# P3.1 — Canonical 3+1 structure and the torsionless bimetric branch

**Date:** 3 December 2026  
**Parent:** [P3 two-sheet Einstein–Cartan action](P3_TWO_SHEET_EINSTEIN_CARTAN_PSU_ANTITWIN_2026-12-03.md)  
**Status:** canonical constraint skeleton derived; exact full Dirac–Bergmann closure for the general torsionful model remains OPEN. A useful conditional reduction to standard metric bimetric gravity is identified.

## 1. Why this calculation matters

The previous P3 note correctly left ghost freedom open for a general independent-connection, torsionful extension. There is, however, an important conditional simplification:

- In vacuum, if each coframe is invertible and the action contains only the Einstein–Cartan connection dependence already specified, the independent connection equations impose \(T_+=T_-=0\).
- Each connection is then the torsion-free spin connection determined by its own coframe.
- Substituting these solutions back into the action gives the two Einstein–Hilbert kinetic terms plus the vierbein wedge interaction.
- On the symmetric-vierbein branch, and for the standard \(\beta_n\) potential, this is the usual ghost-free bimetric theory in its metric formulation.

Thus the standard bimetric result **can** be imported on this restricted branch after the reduction is demonstrated. It cannot be imported for arbitrary torsionful extensions, nonminimal connection couplings, propagating torsion terms, or matter couplings that invalidate the required constraint structure.

This conditional route is important: it gives P3 a well-defined baseline rather than treating every independent-connection version as equally unknown.

## 2. 3+1 split

For each sheet \(s=+,-\), write
\[
e_s^a=e_{s0}^a\,dt+E_{si}^a\,dx^i,\qquad
\omega_s^{ab}=\omega_{s0}^{ab}\,dt+\Omega_{si}^{ab}\,dx^i.
\]
The curvature decomposes as
\[
R_s^{ab}=dt\wedge
\left(\dot\Omega_{si}^{ab}-D_{si}\omega_{s0}^{ab}\right)dx^i
+\frac12 R_{sij}^{ab}\,dx^i\wedge dx^j.
\]
The Einstein–Cartan kinetic term is therefore first order in the spatial connection velocities \(\dot\Omega_{si}^{ab}\), and contains no \(\dot E_{si}^a\). The time components \(e_{s0}^a\) and \(\omega_{s0}^{ab}\) have no velocities.

Up to the orientation convention for \(\epsilon^{ijk}\), the momentum conjugate to \(\Omega_{si}^{ab}\) is
\[
\Pi_s^{i}{}_{ab}
=\frac{M_s^2}{2}\epsilon^{ijk}\epsilon_{abcd}
E_{sj}^{c}E_{sk}^{d}.
\]
The exact overall sign changes if the orientation or the definition of the curvature two-form is reversed; the rank and constraint content do not.

## 3. Primary constraints

The canonical momenta obey, sheet by sheet,
\[
p_{s,a}^{\,i}\approx0,
\]
\[
\Phi_s^{i}{}_{ab}:=
\Pi_s^{i}{}_{ab}
-\frac{M_s^2}{2}\epsilon^{ijk}\epsilon_{abcd}
E_{sj}^{c}E_{sk}^{d}\approx0,
\]
\[
p_{s,a}^{\,0}\approx0,\qquad
p_{s,ab}^{\,0}\approx0.
\]
Here \(p_{s,a}^{\,i}\) is conjugate to \(E_{si}^a\); \(p_{s,a}^{\,0}\) and \(p_{s,ab}^{\,0}\) are conjugate to \(e_{s0}^a\) and \(\omega_{s0}^{ab}\), respectively. These are primary constraints of the first-order formulation. The \(\Phi_s\) are simplicity-type relations: the momentum bivectors are built from a tetrad and are not arbitrary.

The interaction potential has no \(\dot E\), \(\dot\Omega\), \(e_{0}\)-derivative or \(\omega_0\)-derivative. It therefore changes the canonical Hamiltonian and the secondary equations, but not the above kinetic momentum relations.

## 4. Multipliers and secondary constraints

The temporal connection \(\omega_{s0}^{ab}\) multiplies the Lorentz/Gauss constraint. Schematically,
\[
\mathcal G_{s,ab}=D_{si}\Pi_s^{i}{}_{ab}
+\text{terms required by the chosen canonical treatment of }\Phi_s
\approx0.
\]
The temporal coframe \(e_{s0}^a\) multiplies the four gravitational constraints per sheet (in a time-gauge split these are reorganized into the scalar/Hamiltonian and three spatial-diffeomorphism constraints). The interaction contributes to these equations through
\[
\frac{\partial \mathcal V}{\partial e_{s0}^a}.
\]
Preservation in time of the primary constraints must be checked with the total Hamiltonian. It generates the remaining secondary constraints and may fix multipliers. The Poisson-bracket matrix must then be evaluated to distinguish first-class gauge generators from second-class simplicity/relative-sector constraints.

The expressions above are a constraint **skeleton**, not a completed Dirac–Bergmann classification. In particular, the relative-lapse and relative-shift sector must be treated before any degree-of-freedom count is claimed.

## 5. The key conditional reduction: eliminate the auxiliary connections

In vacuum, the connection equations from the parent action are
\[
D_s(e_s^a\wedge e_s^b)=0.
\]
For an invertible coframe in four dimensions, on the ordinary Einstein–Cartan branch this gives
\[
T_s^a=0,\qquad
\omega_s=\omega_{\rm LC}(e_s)
\]
where \(\omega_{\rm LC}(e_s)\) denotes the unique torsion-free spin connection compatible with that coframe. This is a result of varying the independent connection; it is **not** an assumption that the two sheets share one connection.

Substitution yields
\[
S_{\rm eff}[e_+,e_-]
=S_{\rm EH}[g_+]+S_{\rm EH}[g_-]
-m^4\int\sum_{n=0}^{4}\beta_n\mathcal V_n(e_+,e_-)
+S_m.
\]
For the standard vierbein potential, the relative Lorentz equation enforces the symmetric-vierbein condition on the appropriate nondegenerate branch. In metric variables this identifies the wedge potential with the standard Hassan–Rosen/dRGT bimetric interaction built from the matrix square root \(\sqrt{g_+^{-1}g_-}\).

**Conditional conclusion:** in vacuum, with invertible coframes, the standard potential, the symmetric-vierbein branch and no additional connection/torsion operators, the reduced theory is the standard ghost-free bimetric model. Its metric branch carries two massless plus five massive spin-2 polarizations (seven local configuration-space degrees of freedom) around a healthy proportional background.

This is not a proof for:
- degenerate or non-symmetric vierbein branches;
- propagating torsion or curvature-squared terms;
- nonminimal matter–connection couplings;
- matter coupled simultaneously to both metrics through an uncontrolled composite coupling;
- a proposed PSU/Anti-Twin microscopic interpretation.

With minimally coupled Dirac matter, Einstein–Cartan torsion is algebraically sourced and can be eliminated, producing contact fermion interactions. This case requires including the induced matter terms in the reduced action; it does not license treating torsion as a freely propagating Anti-Twin mode.

## 6. What remains to be computed explicitly

1. **Potential normalization:** derive \(\partial\mathcal V/\partial e_{+0}^a\) and \(\partial\mathcal V/\partial e_{-0}^a\) for the chosen \(\beta_n\) convention and check exchange symmetry.
2. **Relative Lorentz equation:** derive the antisymmetric vierbein equation and show exactly when it implies the symmetric-vierbein condition.
3. **Canonical equivalence:** explicitly reduce the first-order primary/secondary constraints to the metric bimetric constraint system on the torsionless branch.
4. **Torsionful extension:** add any proposed torsion kinetic/nonminimal operators one at a time and redo the full constraint analysis; do not assume the seven-mode count.
5. **Matter sector:** state which sheet matter couples to and include spin currents if fermions are present.
6. **Background and spectrum:** solve the proportional-background equations and calculate the quadratic mass matrix before claiming a stable massive relative mode.

## 7. Updated epistemic status

| Statement | Status |
|---|---|
| 3+1 split and first-order momentum relations | FORMAL DERIVATION |
| Temporal connection/coframe act as multipliers | FORMAL DERIVATION |
| Vacuum EC connection equations impose \(T_s=0\) for invertible coframes | CONDITIONAL STANDARD EC RESULT |
| Elimination of auxiliary connections gives metric bimetric action | CONDITIONAL, on the stated vacuum branch |
| Standard symmetric-vierbein potential gives ghost-free metric bimetric theory | ESTABLISHED RESULT, applicable only after branch equivalence is shown |
| Full torsionful two-sheet model is ghost-free | OPEN |
| PSU–Anti-Twin has a physical seven-mode spectrum | OPEN |
| Relative mode is a black hole, wormhole, or traversable channel | NOT ESTABLISHED |

## 8. Immediate falsification gates

The proposed baseline fails if any of the following occurs:
- the independent connection equations do not uniquely enforce the torsionless branch under the stated assumptions;
- the relative Lorentz equation fails to select the symmetric-vierbein branch where the metric equivalence is claimed;
- the reduced potential is not the standard bimetric square-root potential;
- the reduced Hamiltonian retains an additional scalar degree of freedom;
- the proportional background has a wrong-sign kinetic term or an unstable massive mode.

**Conclusion:** the canonical split identifies the primary constraints and, more importantly, a tractable torsionless vacuum branch that reduces to standard ghost-free bimetric gravity under explicit assumptions. The general torsionful PSU–Anti-Twin theory remains unproved. The next rigorous deliverable is the explicit relative-Lorentz and lapse/shift reduction, not a physical wormhole claim.

## 9. Relative-Lorentz and ADM follow-up

See [P3.2 — Relative Lorentz equation and ADM constraint audit](P3_2_RELATIVE_LORENTZ_AND_ADM_BIMETRIC_CONSTRAINT_AUDIT_2026-12-03.md). It distinguishes the symmetric-vierbein condition from the primary/secondary scalar constraint pair and records the common-foliation, lapse-linearity and Poisson-bracket checks still required.
