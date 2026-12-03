# Geometric \(2/3\), Maxwell normalization, and fine-structure estimates

**Date:** 2026-12-03  
**Status:** NUMERICALLY_REPRODUCIBLE COMPARISON; PHYSICAL DERIVATION OPEN  
**Scope:** audit the proposed connection between the cube decomposition \(2/3+1/3\), the Jitterbug branches \(M_O,M_T\), and estimates of the fine-structure constant. This note does not claim that \(\alpha\) has been derived.

## 1. Reference value and comparison protocol

Use the latest NIST recommended value available for this audit, CODATA 2022:

\[
\alpha^{-1}=137.035999177(21).
\]

The previously used \(137.035999084(21)\) is the 2018 CODATA value, not the current reference. Keep the two vintages distinct. The value is dimensionless, but its effective value depends on the energy scale at which the electromagnetic coupling is defined; the comparison below is explicitly with the low-energy CODATA constant.

Source: NIST, *CODATA Recommended Values of the Fundamental Physical Constants: 2022*, published 2025; NIST constants database.

## 2. Exact cube partition

For a cube of side \(L\), the four corner right tetrahedra each have volume \(L^3/6\). Their total is

\[
V_{\rm corners}=4\frac{L^3}{6}=\frac23L^3.
\]

The remaining central regular tetrahedron has edge \(L\sqrt2\) and volume

\[
V_{\rm central}=\frac{(L\sqrt2)^3}{6\sqrt2}
=\frac13L^3.
\]

Thus

\[
\boxed{\frac{V_{\rm corners}}{L^3}=\frac23,\qquad
\frac{V_{\rm central}}{L^3}=\frac13.}
\]

This is an exact geometric partition. It does not by itself specify a field, a measure on field configurations, a gauge representation, or a coupling constant.

## 3. Numerical comparison of the three proposed estimates

The reproducible script evaluates the formulas without fitting:

\[
\alpha_W^{-1}
=\left[
\frac{9}{8\pi^4}
\left(\frac{\pi^5}{2^4\,5!}\right)^{1/4}
\right]^{-1},
\]

\[
\alpha_{P,\phi}^{-1}
=360\phi^{-2}-2\phi^{-3}+(3\phi)^{-5},
\qquad \phi=\frac{1+\sqrt5}{2},
\]

\[
\alpha_{P,\log}^{-1}
=\frac{2\cdot3\cdot11\cdot41}{43}\,\ln2\,\pi.
\]

Against CODATA 2022, the evaluated values and signed relative residuals are:

| Expression | \(\alpha^{-1}\) | Relative residual |
|---|---:|---:|
| CODATA 2022 | 137.035999177 | reference |
| Wyler | 137.0360824481643 | \(+6.0766\times10^{-7}\) |
| Pellis, golden-ratio expression | 137.0359991647656 | \(-8.9279\times10^{-11}\) |
| Pellis, logarithmic expression | 137.0359990781755 | \(-7.2116\times10^{-10}\) |

The golden-ratio Pellis expression differs from the CODATA 2022 central value by about \(-0.58\) standard uncertainties; the logarithmic expression by about \(-4.71\). This is a comparison, not evidence that either expression is a physical derivation. Formula provenance, independent derivation, uncertainty propagation, and scale matching remain separate requirements.

## 4. Direct insertion of \(2/3\) into Wyler: rejected

A tempting trial is to replace \(\alpha_W\) by

\[
\alpha'_W=\alpha_W\left(\frac23\right)^{1/4}.
\]

This is not derived from the cube partition. It changes the inverse estimate by the reciprocal factor:

\[
(\alpha'_W)^{-1}
=\alpha_W^{-1}\left(\frac32\right)^{1/4},
\]

a \(+10.668\%\) shift. That is vastly larger than Wyler's original relative residual (\(\sim6.1\times10^{-7}\)). Therefore this naive insertion makes the agreement dramatically worse and is not a viable correction.

No alternative power of \(2/3\), extra \(\pi\), or integer multiplier is to be searched for by fitting the target value. Such a search would be numerology unless the exponent and normalization are fixed by an independent theorem.

## 5. What the Maxwell action actually requires

In rationalized natural units, write a gauge-field action and matter covariant derivative as

\[
S[A,\psi]=
-\frac{C}{4}\int F_{\mu\nu}(A)F^{\mu\nu}(A)\,d^4x
+S_{\rm matter}[\psi,A;q],
\qquad D_\mu=\partial_\mu+iqA_\mu.
\]

For \(C>0\), canonical normalization \(A^{(c)}_\mu=\sqrt C A_\mu\) gives

\[
q_{\rm eff}=\frac{q}{\sqrt C},
\qquad
\alpha_{\rm eff}=\frac{q^2}{4\pi C}.
\]

This identity exposes the missing inputs. A geometric volume fraction might contribute to \(C\), but it does not determine \(q\), the representation/charge normalization, or the renormalization prescription and energy scale. A rescaling of \(A\) moves factors between the kinetic term and the charge; only the consistently normalized combination is physical.

For illustration only, setting \(q=1\) and \(C=3/2\) gives \(\alpha^{-1}=6\pi\), not \(137.036\). This is not a proposed model; it demonstrates that \(2/3\) alone is insufficient.

## 6. The \(M_O/M_T\) research test

The valid next chain is not “cube fraction equals alpha”, but:

\[
(M_O,M_T)
\longrightarrow
\text{independently defined discrete measure and gauge field}
\longrightarrow
C_{\rm eff}
\quad\text{and}\quad q_{\rm eff}
\longrightarrow
\alpha(\mu).
\]

The two branches must be treated independently before any combination:

1. Derive the panel/joint-induced measure or quadratic form for \(M_O\), using its audited kinematic model only within its stated assumptions.
2. Reconstruct the \(M_T\) panel-level geometry before claiming an analogous measure; its existing source-level angle/algebra audit is not a Jacobian or an induced-action computation.
3. Define a discrete connection and curvature, then derive the quadratic gauge action from a specified discrete action or continuum limit.
4. Fix the charge normalization from a representation and its matter coupling, not by calibrating against \(\alpha\).
5. Establish the scale \(\mu\), renormalization scheme, and continuum/low-energy matching.
6. Only then compare the predicted \(\alpha^{-1}(\mu)\) with CODATA.

The cube's \(2/3\) can be tested as a candidate geometric weight in step 1, but must emerge from the actual \(M_O/M_T\) measure rather than being inserted by hand.

## 7. Epistemic verdict

| Claim | Status |
|---|---|
| Cube partition \(2/3+1/3=1\) | EXACT GEOMETRIC IDENTITY |
| Numerical evaluation of Wyler and the two recorded Pellis expressions | NUMERICALLY REPRODUCIBLE |
| Naive multiplication of Wyler's \(\alpha\) by \((2/3)^{1/4}\) | REJECTED: worsens agreement |
| \(2/3\) fixes Maxwell normalization | NOT ESTABLISHED |
| \(M_O/M_T\) derive the gauge coupling | OPEN |
| The present work derives \(\alpha\) | NO |

### Reproducibility

- \`scripts/audit_alpha_geometric_normalization.py\`
- \`tests/test_alpha_geometric_normalization.py\`

Run:

\`\`\`bash
python scripts/audit_alpha_geometric_normalization.py
python -m unittest discover -s tests -p 'test_alpha_geometric_normalization.py' -v
\`\`\`

The test suite checks the exact volume split, numerical formula evaluations, CODATA reference, rejection of the naive \(2/3\) insertion, and the canonical gauge-field normalization identity.
