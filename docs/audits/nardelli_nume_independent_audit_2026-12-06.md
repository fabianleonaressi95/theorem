# Independent mathematical audit of the Nardelli NUME

**Date:** 2026-12-06  
**Status:** preliminary audit of supplied transcriptions; not a source-critical edition  
**Scope:** algebraic consistency, operator well-posedness, dimensional analysis, phase, fixed-point claims, and a conditional Q6 comparison.

## 1. Epistemic policy and provenance

This audit distinguishes:

- **TRANSCRIBED:** formula supplied in the conversation with document/page locator reported by the user. The underlying PDF page has not been independently collated in this audit.
- **ALGEBRAICALLY VERIFIED:** a consequence checked directly from the displayed expression.
- **NUMERICALLY VERIFIED:** a numerical evaluation reproducible by the included script.
- **CONDITIONAL THEOREM:** a rigorous implication under explicitly stated hypotheses.
- **OPEN / NOT VERIFIED:** requires original source pages, missing definitions, physical units, or a proof not present in the transcription.

The supplied document identifiers and page references are retained as provenance leads, not treated as independently authenticated citations. In particular, the audit does not claim that all equations are mutually equivalent or that the NUME is a validated physical theory.

## 2. Formula inventory

The supplied transcriptions include:

1. `DN = 2 sqrt(2)/pi` and `pi^2 DN^2 = 8`.
2. `R_7[X] = X^(1/7)`.
3. A Genius Equation involving `phi_GN^7 |grad f . grad g|^3 / (...)^(7/2)`.
4. An RGNUE involving geometric, flux, and boundary terms.
5. An 11-dimensional action with bulk, Chern-Simons, geometric, and modular pieces.
6. A master fixed-point equation with powers `1/7`, `7/3`, `phi^15`, and modular/partition-function terms.
7. A reduced equation containing `e^(i theta_golden)`.
8. A Compact Mother Modular Identity (CMMI).
9. The arithmetic expression `(4096+1729)^(1/18)`.

The complete expressions are not silently normalized or repaired here. A source-collation pass must compare each transcription against the cited PDF page before a canonical formula can be declared.

## 3. Exact elementary checks

### 3.1 DN normalization

From the stated definition:

\[
DN=\frac{2\sqrt2}{\pi}
\]

one obtains exactly:

\[
\pi^2 DN^2=8,\qquad (\pi^2 DN^2)^4=8^4=4096.
\]

This verifies the algebraic normalization only. It does not establish that the stated DN is the ratio of the volume of a regular octahedron to its *insphere*.

For a regular octahedron of edge length \(a\), the inradius is \(a/\sqrt6\), and its volume is \(\sqrt2 a^3/3\). Therefore:

\[
\frac{V_{\rm oct}}{V_{\rm insphere}}
=\frac{\sqrt2 a^3/3}{(4\pi/3)(a/\sqrt6)^3}
=\frac{3\sqrt3}{\pi}.
\]

The ratio \(2\sqrt2/\pi\) follows instead from using a sphere of radius \(a/2\). The geometric definition and the algebraic definition must therefore be distinguished.

### 3.2 The root operator alone does not select a golden value

For \(x\geq0\), fixed points of \(R_7(x)=x^{1/7}\) satisfy:

\[
x^{1/7}=x \iff x=0\ \text{or}\ x=1.
\]

Thus a proposed nontrivial value such as \(1.618665\) can only be a fixed point of a *different*, fully specified map \(T\), not of the seventh-root map alone.

If \(T(\phi)=[N(\phi)/D(\phi)]^{1/7}\) with positive numerator and denominator, then:

\[
T(\phi)=\phi \iff N(\phi)=\phi^7D(\phi).
\]

This is the actual scalar equation to be solved.

### 3.3 Arithmetic closure value

The supplied expression gives:

\[
(4096+1729)^{1/18}=1.6187623962596995\ldots
\]

which differs from the golden ratio \((1+\sqrt5)/2\). It is an approximation, not an exact identity.

## 4. Compact Mother Modular Identity: transcription-level mismatch

The supplied transcription is interpreted literally as:

\[
\Psi=
\sqrt{
64\left(
-\frac{e^{13/12}\sqrt{11/(2\pi)}}{2^{1/4}}
\right)^{-24}
}
\left(e^{-\pi\sqrt{22}}+12^3+1-\frac1{12^3+1}\right).
\]

With the ordinary real interpretation (the exponent \(-24\) is even), direct evaluation gives:

\[
\Psi=0.008686996700095402\ldots
\]

not the declared \(1.6181840272\ldots\).

This is a **verified mismatch for the displayed transcription**, not proof that the original PDF has the same expression. Possible causes include a transcription error, missing grouping, exponent error, or a distinct formula in the source. No correction is inferred without inspecting the cited page image.

## 5. Fixed-point well-posedness

Let \(I=[a,b]\subset(0,\infty)\), and let \(N,D:I\to(0,\infty)\). Define:

\[
T(\phi)=\left(\frac{N(\phi)}{D(\phi)}\right)^{1/7}.
\]

A sufficient set of hypotheses for a unique attracting fixed point in \(I\) is:

1. \(T\) is continuous on \(I\);
2. \(T(I)\subseteq I\);
3. \(T\) is differentiable on the interior (or Lipschitz on \(I\));
4. there is \(q<1\) such that \(\sup_{\phi\in I}|T'(\phi)|\leq q\).

Then Banach's contraction theorem gives a unique fixed point in \(I\), and iteration converges to it from every initial point in \(I\).

Where differentiable,

\[
T'(\phi)=\frac{T(\phi)}7
\left(\frac{N'(\phi)}{N(\phi)}-\frac{D'(\phi)}{D(\phi)}\right).
\]

At a fixed point \(\phi_*\):

\[
T'(\phi_*)=\frac{\phi_*}{7}
\left(\frac{N'(\phi_*)}{N(\phi_*)}-\frac{D'(\phi_*)}{D(\phi_*)}\right).
\]

A numerical value of the derivative at one point proves at most local linear stability (under suitable smoothness); it does not by itself prove a contraction on the full interval or uniqueness.

If \(\phi_{GN}\) occurs inside \(D\) as a fixed external parameter while \(\phi\) is the argument, the map is a parameterized family \(T(\phi;\phi_{GN})\). If it is intended to be the same unknown, the equation is implicit and must be written with one variable consistently.

## 6. Complex phase and positive-real fixed points

If a reduced expression contains \(Z(\phi)=A(\phi)e^{i\theta(\phi)}\), a real positive seventh-root map is not defined by silently dropping the phase.

A necessary reality/positivity condition is:

\[
\operatorname{Im} Z(\phi)=0,\qquad \operatorname{Re}Z(\phi)>0.
\]

Equivalently, if \(A(\phi)>0\), the phase must satisfy \(\theta(\phi)\in2\pi\mathbb Z\) for the full complex number to be positive real. Replacing \(Z\) by \(|Z|\) defines a different operator and must be declared as such.

## 7. Dimensional analysis requirements

A final dimensionless value does not imply that intermediate sums are dimensionally valid. Every additive term must have the same physical dimension, and the argument of every logarithm, exponential, trigonometric function, and fractional power must be dimensionless (unless a specific generalized construction is defined).

The supplied formulas do not define units/dimensions for \(f,g,\phi,c_t,t,t_1,t_e,E_\infty,M_{\rm SUSY},G_4,\Delta,\rho\), nor all integration measures. Consequently, dimensional homogeneity is **not assessable from the transcription**.

A valid nondimensionalization must declare reference scales, for example:

\[
\hat x=x/L_0,\quad \hat t=t/t_0,\quad \hat E=E/E_0,
\]

then rewrite every term and verify homogeneity term-by-term. It is not sufficient to state that the final answer is dimensionless.

## 8. Action structure

The displayed 11D Chern-Simons term \(C_3\wedge G_4\wedge G_4\) has form degree \(3+4+4=11\), so it is naturally integrated as an 11-form over \(M_{11}\). It should be kept distinct from scalar terms inside a metric-volume Lagrangian density.

A source-critical reconstruction must specify:
- conventions for \(G_4=dC_3\) and any \(\phi\)-dependent modification \(G_4^\phi\);
- normalization of \(\kappa_{11}\);
- metric signature and definition of \(|G_4|^2\);
- dimensions and support of the \(T_7\) term;
- whether the modular integral is a boundary term, a separate sector, or a coupling;
- boundary conditions and variational principle.

Without these definitions, the displayed expression is not yet a complete well-defined action.

## 9. Caccioppoli claim

A classical Caccioppoli estimate is an inequality controlling local energy by larger-domain data and source terms. Equality or saturation requires additional hypotheses and an equality-case analysis.

The claimed equivalence:

\[
\text{residual}=0\iff\phi=\phi_{GN}
\]

does not follow from the standard Caccioppoli inequality. It is a separate theorem to prove. It requires a precisely defined residual functional, admissible function class, domain, boundary conditions, and both directions of the equivalence.

## 10. Q6 bridge: precise scope

The repository's finite Q6 Hodge heat family is:

\[
H_r=e^{-(\log r)\Delta_{Q6}},\qquad r>0.
\]

It satisfies \(H_rH_s=H_{rs}\) and \(\partial_{\log r}H_r=-\Delta_{Q6}H_r\). This gives a legitimate linear scale semigroup.

A proposed nonlinear coupling may be studied in the form:

\[
T_{\lambda,r}(\phi;v)=
\left(
\frac{\langle v(\phi),H_rv(\phi)\rangle}
{D_\lambda(\phi)}
\right)^{1/7},
\]

but this is a **new candidate model**, not an identity derived from Nardelli's equations. To make it meaningful, one must specify the finite-dimensional vector space, inner product, \(v(\phi)\), positive denominator \(D_\lambda\), parameter domain, and normalization. One must then test whether the resulting map sends a closed interval into itself and is contractive.

No claim is made that Q6 predicts the golden ratio, reproduces the NUME, or establishes a physical TOE.

## 11. Conclusions and open obligations

| Claim | Audit status |
|---|---|
| \(\pi^2DN^2=8\) from the stated DN definition | **ALGEBRAICALLY VERIFIED** |
| 4096 follows as \(8^4\) | **ALGEBRAICALLY VERIFIED** |
| DN is the octahedron/insphere volume ratio | **CONTRADICTED by regular-octahedron geometry** |
| \(R_7\) alone has golden fixed point | **FALSE**; nonnegative fixed points are 0 and 1 |
| \((4096+1729)^{1/18}\) equals golden ratio | **FALSE**; only approximate |
| CMMI displayed transcription equals its stated decimal | **FALSE for the literal transcription** |
| NUME master is dimensionally homogeneous | **OPEN / insufficient definitions** |
| NUME defines a unique real fixed point | **OPEN / map and domain insufficiently specified** |
| Banach uniqueness from one derivative value | **NOT ESTABLISHED** |
| Caccioppoli saturation selects \(\phi_{GN}\) | **OPEN / independent theorem required** |
| 11D action is fully defined as displayed | **OPEN / conventions and sectors incomplete** |
| Q6 semigroup exists | **ESTABLISHED independently in Q6 work** |
| Q6 realizes NUME or selects \(\phi_{GN}\) | **OPEN / no identification proved** |

### Required next source-critical step

Inspect the cited PDF page images for documents C, D, F, and H, especially the CMMI and the Banach derivative calculation. Record the exact formula, page, equation number, and any definitions. Until then, the audit preserves the supplied transcription and reports only conclusions that follow from it.


## 12. De Aquino–NUME coupling: source-collated dimensional and geometric audit

### 12.1 Primary De Aquino source and two distinct quantities

The primary-source collation now uses Fran De Aquino, *Mathematical Foundations of the Relativistic Theory of Quantum Gravity*, arXiv:physics/0212033, author-hosted PDF (2008–2011 version): https://frandeaquino.pro.br/Kinetic.pdf. The paper's Eq. (41) defines the gravitational/inertial mass relation in terms of the dimensionless momentum increment
\\[
\\xi_D:=\\frac{\\Delta p}{m_{i0}c},
\\qquad
\\frac{m_g}{m_{i0}}
=1-2\\left(\\sqrt{1+\\xi_D^2}-1\\right)
=3-2\\sqrt{1+\\xi_D^2}.
\\]
The source states that the sign change occurs for \\(\\Delta p>m_{i0}c\\sqrt5/2\\), equivalently \\( |\\xi_D|>\\sqrt5/2\\). This is the direct De Aquino meaning of the scalar symbol \\(\\xi_D\\) in Eq. (41). It is not the same object, without an additional construction, as an indexed field \\(\\xi^i\\).

A separate De Aquino derivation appears in Eqs. (119)–(124), pp. 53–54 of the same PDF. Eqs. (121)–(123) introduce \\(\\psi\\) by assuming the gravitational/electromagnetic force identification and obtain
\\[
\\psi=
\\left(\\frac{M_{i(sp)}}{m_{i(sp)}}\\right)^2
\\frac{G}{c^5\\hbar}(\\eta n_r kT)^2
=\\frac{e^2}{4\\pi\\varepsilon_0\\hbar c}.
\\]
The source labels this the reciprocal fine-structure constant and writes approximately \\(1/137\\). Crucially, Eq. (124) then evaluates the expression for \\(T=10^{32}\\,K\\) as approximately \\(1/100\\), describing it as the same order of magnitude as \\(1/137\\), not as an exact numerical recovery. Thus the paper contains (i) a momentum variable \\(\\xi_D\\) in Eq. (41), and (ii) a distinct scalar \\(\\psi\\) in Eqs. (122)–(124). They must not be conflated.

The factor is dimensionless when \\(M_{i(sp)}/m_{i(sp)}\\), \\(\\eta\\), and \\(n_r\\) are dimensionless and \\(kT\\) is an energy:
\\[
\\left[\\frac{G}{c^5\\hbar}(kT)^2\\right]=1.
\\]
This checks dimensions only. The force-identification step and the physical model remain claims made by the source, not independently established results of this audit.

### 12.2 What the Nardelli source actually supplies

The supplied copy of Michele Nardelli's *Technical Monograph: Step-by-Step Analytical Unification of Eugenio Elia Levi Integrals in the Nardelli TOE Equation* places the contraction
\\[
\\int W_i\\xi^i\\,d\\tau
\\]
inside the master functional (p. 2 of the supplied text). In the supplied copy, however, no operational definition, tensor type, domain, or unit assignment for \\(W_i\\), \\(\\xi^i\\), or \\(\\tau\\) accompanies this term. The expression is therefore source-present but not yet physically interpretable from the supplied pages alone.

### 12.3 A precise candidate map for the indexed Nardelli field

A mathematically natural *candidate*, not an identity asserted by either source, is to interpret the components of the Nardelli field as a normalized momentum-transfer vector:
\\[
\\xi^i_{\\rm cand}:=\\frac{\\Delta p^i}{m_{i0}c},
\\qquad
\\xi_D^2:=h_{ij}\\xi^i_{\\rm cand}\\xi^j_{\\rm cand},
\\]
where \\(h_{ij}\\) is a specified positive-definite spatial metric on the relevant slice. Then De Aquino's scalar \\(\\xi_D\\) is the norm of the vector candidate and the mass factor becomes
\\[
\\frac{m_g}{m_{i0}}
=3-2\\sqrt{1+h_{ij}\\xi^i_{\\rm cand}\\xi^j_{\\rm cand}}.
\\]
This is a valid vectorization of the scalar argument in Eq. (41), provided the spatial metric and the momentum-transfer field are independently defined. It does **not** determine \\(W_i\\), nor does it prove that Nardelli intended this interpretation.

Under this candidate, \\(W_i\\xi^i_{\\rm cand}\\) is a covector-vector pairing. For its integral over \\(\\tau\\) to be dimensionless, if \\(\\tau\\) is dimensional time then \\(W_i\\) must carry units of inverse time (since \\(\\xi^i_{\\rm cand}\\) is dimensionless); if \\(\\tau\\) is dimensionless, \\(W_i\\) must be dimensionless. Any different units require a compensating scale in the definition of the action term.

### 12.4 Existing Q6/Wilson-angle candidate test

The archived RGS–PSU audit uses the exploratory map \\(\\xi_{\\rm cand}=\\theta_W/2\\) and De Aquino's mass factor
\\[
f_D(\\xi)=3-2\\sqrt{1+\\xi^2}.
\\]
Its report covers 240 plaquette angles, finds no angle within \\(10^{-2}\\) radians of the zero of the mass factor (the zero occurs at \\(\\theta_W=\\sqrt5\\) under this map), and reports a minimum distance of approximately \\(0.4056433\\) radians. This is a computed negative result for that specific candidate map and archived connection. It does not rule out other mappings, and it does not identify the global fibre-Laplacian spectrum with \\(\\xi_D\\). The archived report explicitly leaves that physical identification unproven.

### 12.5 The two possible bridges must remain separate

There are now two distinct routes to investigate:

1. **Momentum/geometric route:** \\(\\xi_D=\\Delta p/(m_{i0}c)\\) from De Aquino Eq. (41), possibly lifted to a vector field \\(\\xi^i_{\\rm cand}\\) on a spatial slice and tested against the Nardelli contraction \\(W_i\\xi^i\\).
2. **Electromagnetic-coupling route:** \\(\\psi\\) from De Aquino Eqs. (121)–(124), which the source identifies with \\(\\alpha=e^2/(4\\pi\\varepsilon_0\\hbar c)\\) at the algebraic level of Eq. (123), while its numerical estimate in Eq. (124) is only approximately \\(1/100\\).

If one independently establishes a normalized Nardelli integral \\(I_W:=\\int W_i\\xi^i d\\tau\\) and a coupling coefficient \\(\\lambda\\), one may test the ansatz \\(I_W=\\lambda\\psi\\). This is a new modeling hypothesis. It is not implied by De Aquino's equations, and it must not be used to fit \\(\\alpha\\) or \\(DN\\). The separate Nardelli term \\(\\alpha\\mathfrak M_2^{\\rm simp}\\) may be compared with De Aquino's \\(\\psi\\) only after the definition and normalization of \\(\\mathfrak M_2^{\\rm simp}\\) are independently established.

### 12.6 Required next checks

1. Obtain the complete Nardelli source pages and any preceding glossary defining \\(W_i\\), \\(\\xi^i\\), and \\(\\tau\\); the current supplied monograph excerpt does not define them.
2. Determine whether \\(W_i\\) is a covector, a momentum conjugate, a gauge potential, or a separately defined weight.
3. If testing \\(\\xi^i=\\Delta p^i/(m_{i0}c)\\), specify the spatial metric, mass convention, momentum-transfer law, and transformation properties.
4. Derive the units and normalization of \\(I_W\\) without using \\(\\alpha\\) as a fitting target.
5. Re-evaluate the De Aquino Eq. (124) numerical estimate from its unrounded source inputs and quantify its difference from \\(1/137\\).
6. Keep the DN/Wyler branch separate until an independent derivation links it to either \\(\\xi_D\\) or \\(\\psi\\).

### 12.7 Audit verdict

| Statement | Status |
|---|---|
| De Aquino Eq. (41) defines a dimensionless momentum increment \\(\\xi_D=\\Delta p/(m_{i0}c)\\) | **SOURCE-COLLATED** |
| De Aquino Eq. (41) gives \\(m_g/m_{i0}=3-2\\sqrt{1+\\xi_D^2}\\) | **ALGEBRAIC CONSEQUENCE OF THE SOURCE EQUATION** |
| De Aquino Eqs. (122)–(123) identify \\(\\psi\\) with \\(\\alpha\\) under the stated unification assumption | **SOURCE-COLLATED; ASSUMPTION-DEPENDENT** |
| De Aquino Eq. (124) numerically recovers exactly \\(1/137\\) | **NO: source reports approximately \\(1/100\\)** |
| Nardelli's \\(\\xi^i\\) is the vectorization of De Aquino's \\(\\xi_D\\) | **OPEN CANDIDATE IDENTIFICATION** |
| Nardelli defines \\(W_i\\) and \\(\\tau\\) in the supplied monograph excerpt | **NOT FOUND IN THE SUPPLIED PAGES** |
| \\(\\int W_i\\xi^i d\\tau=\\lambda\\psi\\) | **OPEN MODELING ANSATZ** |
| De Aquino derives \\(DN\\), Wyler's formula, or \\(\\alpha\\) from NUME | **NOT ESTABLISHED** |

The source-collated result is therefore stronger and more specific than the previous audit: De Aquino's \\(\\xi_D\\) is a normalized momentum increment, and its mass-response function is explicit. The bridge to Nardelli is now a testable vector-field hypothesis, but it remains unproved until Nardelli's \\(W_i\\), \\(\\xi^i\\), and \\(\\tau\\) are defined.
