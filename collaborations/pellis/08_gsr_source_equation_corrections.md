# Pellis GSR: source-equation correction ledger

**Date:** 2026-12-20  
**Status:** independent mathematical correction note; source transcription and physical interpretation kept separate.  
**Primary source:** Stergios Pellis, *Fine-Structure Constant via the Golden Spheres Resonance*, SSRN 5473588, DOI 10.2139/ssrn.5473588.  
**Purpose:** correct the equation-level inconsistencies before extending the model. This note supplements, and does not silently rewrite, the source or the earlier audit.

## 1. The first correction: fix the radius convention

The source's prose in §§8–9 is transcribed as an **inward/shrinking** hierarchy, \(R_n=R_0\varphi^{-n}\). The radius table, however, lists increasing powers, while the frequency table lists decreasing powers. Those two tables are mutually consistent with each other under an **outward** index, because a fixed dimensionless mode obeys \(f\propto R^{-1}\). The discrepancy is therefore an index-orientation mismatch between the prose hierarchy and the tabulated sequence; it is not evidence that inverse-radius scaling fails.

Choose one convention throughout, and state explicitly whether the table index is reversed relative to the prose:

- **Outward indexing:** \(R_n=R_0\varphi^n\), \(f_n=f_0\varphi^{-n}\).
- **Inward indexing:** \(r_n=R_0\varphi^{-n}\), \(f_n=f_0\varphi^n\).

These are the same geometric scale family with reversed indices. For concentric shells, the outward shell is \(R_n<r<R_{n+1}\); the inward shell is \(r_{n+1}<r<r_n\). If the manuscript retains its shrinking-radius prose, the corresponding fixed-mode frequency must increase as \(\varphi^n\). If it retains the tabulated decreasing frequency, the radius table must be read as outward-indexed.

**Correction rule:** never pair shrinking radii with decreasing frequencies for the same fixed mode. That violates inverse-length scaling.

## 2. Radius-table arithmetic

The source table values recorded in the independent audit include
\(28.0345,43.9789,68.0134\) for the rows corresponding to
\(\varphi^7,\varphi^8,\varphi^9\). Direct evaluation gives
\[
\varphi^7\approx29.0344,\qquad
\varphi^8\approx46.9787,\qquad
\varphi^9\approx76.0132.
\]
The discrepancies exceed four-decimal rounding error. These three tabulated entries should be corrected or their alternative generating rule explicitly supplied. They must not be silently presented as rounded powers of \(\varphi\).

The first seven entries are consistent with the stated powers to the displayed precision. The audit's exact decimal comparison is reproducible in audits/pellis_gsr_spectral_audit.py.

## 3. Do not conflate sphere, ball, and spherical shell

These are distinct domains and lead to different spectral problems.

| Object | Domain / measure | Basic geometric quantity |
|---|---|---|
| Spherical surface | \(S_R^2\) | area \(4\pi R^2\) |
| Solid ball | \(B_R=\{x\in\mathbb R^3:|x|<R\}\) | volume \(4\pi R^3/3\) |
| Spherical shell | \(A_{a,b}=\{x:a<|x|<b\}\) | volume \(4\pi(b^3-a^3)/3\) |

For the positive surface Laplacian,
\[
\lambda_\ell=\frac{\ell(\ell+1)}{R^2},\qquad d_\ell=2\ell+1.
\]
For a three-dimensional ball, radial modes are spherical-Bessel modes; Dirichlet roots satisfy \(j_\ell(kR)=0\), while Neumann roots satisfy \(j_\ell'(kR)=0\) (with the zero-mode convention treated separately).
For a shell with inner radius \(a\) and outer radius \(b\), Dirichlet roots satisfy
\[
j_\ell(ka)y_\ell(kb)-y_\ell(ka)j_\ell(kb)=0.
\]
For the radial \(\ell=0\) shell mode with Dirichlet conditions at both radii,
\[
k_q=\frac{q\pi}{b-a},\qquad
\omega_q=ck_q,\qquad f_q=\frac{ck_q}{2\pi}.
\]
The angular frequency \(\omega\) and ordinary frequency \(f\) differ by \(2\pi\).

## 4. Golden-ratio shell thickness and radial mode

For the inward convention \(r_n=R_0\varphi^{-n}\), the shell
\(r_{n+1}<r<r_n\) has thickness
\[
d_n=r_n-r_{n+1}
=R_0\varphi^{-n}(1-\varphi^{-1})
=R_0\varphi^{-(n+2)},
\]
using \(1-\varphi^{-1}=\varphi^{-2}\). Thus the exact radial Dirichlet spectrum is
\[
k_{n,q}=\frac{q\pi\varphi^{n+2}}{R_0},\qquad
\omega_{n,q}=\frac{q\pi c\varphi^{n+2}}{R_0},\qquad
f_{n,q}=\frac{qc\varphi^{n+2}}{2R_0}.
\]
This is **EXACT** for the declared scalar radial shell problem. It is not automatically an electromagnetic spectrum or a derivation of the Pellis constant.

## 5. Operator and coefficient claims: keep the sign and positivity constraints

The source operator recorded in the audit is
\[
\widehat R_\varphi=\sum_{n\ge1}\varphi^{-n}|n\rangle\langle n|.
\]
For a normalized state, its expectation lies in
\[
0\le\langle\widehat R_\varphi\rangle\le\varphi^{-1}<1.
\]
Therefore this operator, as written, cannot have expectation approximately 137.036. This is an **EXACT CONTRADICTION** between the displayed bounded operator and the claimed target, not a contradiction in every possible reformulation of the physical model.

Likewise, a sum of squared moduli is nonnegative. A negative coefficient block such as the \(-2\varphi^{-3}\) term cannot be represented as a probability or norm-square weight. It must instead be modelled as a signed observable/eigenvalue contribution or as a separately justified interaction term. Such a reformulation is **OPEN** until its operator and state are specified independently of the target value.

The audit also records that the printed Eq. 132 gives an energy per mode independent of the shell-level index \(n\) for fixed \(m\); summing that same positive contribution over infinitely many levels diverges. This is an **EXACT CONSEQUENCE OF THE TRANSCRIBED EQUATION**. A finite truncation, decaying coupling, or renormalized prescription would be a new model choice and must be stated, not retrofitted invisibly.

## 6. What is corrected, and what is not claimed

| Item | Correction / conclusion | Status |
|---|---|---|
| Radius/frequency scaling | Pair outward \(+n\) with frequency \(-n\), or inward \(-n\) with frequency \(+n\) | EXACT dimensional scaling |
| Three radius-table entries | Replace with the actual powers of \(\varphi\), unless another rule is documented | EXACT arithmetic |
| Surface / ball / shell | Specify the domain before writing its eigenproblem | EXACT geometry; BVP conditional on boundary conditions |
| Radial shell \(\ell=0\) | \(k_q=q\pi/d\), with \(d\) the shell thickness | EXACT under Dirichlet conditions |
| Bounded \(\widehat R_\varphi\) versus 137.036 | Cannot be the claimed expectation | EXACT operator-norm contradiction |
| Negative coefficient as probability weight | Impossible as a sum of squared moduli | EXACT positivity obstruction |
| Infinite sum of Eq. 132 contributions | Diverges under the printed level-independent positive term | EXACT conditional on transcription |
| Electromagnetic realization | Requires vector Maxwell modes, gauge constraints, and physical boundary/coupling data | OPEN |
| Derivation of \(\alpha\) | Not established by these corrections | OPEN |

## 7. Required order of work

1. Confirm the source's equation and table transcription against the author PDF, preserving page/equation locators.
2. Correct the radius convention and numerical table.
3. Declare whether each domain is a surface, ball, or shell, then derive the matching boundary-value problem.
4. Re-derive the operator from a specified Hilbert space, domain, observable, and independently selected state.
5. Only then add electromagnetic or PSU–Anti-Twin couplings.

The Fibonacci finite-volume crown model in collaborations/pellis/07_fibonacci_concentric_spherical_crowns.md is a **separate comparison discretization**. It must not be substituted for the exact geometric-ratio GSR hierarchy.


## 8. Source locators recovered from the previously supplied author manuscript

This ledger is tied to the 52-page author manuscript already reviewed and archived at source level in the repository's Pellis dossier. The full-text source sheet is \`collaborations/pellis/14_FULL_TEXT_AUDIT_AND_THEOREM_CROSSWALK.md\`, §2, “Pellis source sheet A”; the detailed mathematical cross-check is \`collaborations/pellis/04_pellis_functions_golden_spheres_resonance.md\`, §§C.5–C.7. The source PDF is identified there as the author-uploaded ResearchGate rendering of SSRN 5473588. The earlier source audit records direct inspection of PDF pages 12, 15, 19, 21, and 27–32. Those page numbers are a verification set, not a claim that every equation below occurs on every listed page.

| Source location in Pellis manuscript | What is being checked | Correction / mathematical reading |
|---|---|---|
| §§8–9, equations 99–111 | Nested radii and wave-number/frequency scaling | The prose's shrinking hierarchy is \(R_n=R_0\varphi^{-n}\). For a fixed dimensionless mode and fixed wave speed, inverse-radius scaling gives \(f_n\propto\varphi^n\). The radius and frequency tables instead form a mutually consistent outward-indexed pair (increasing radii, decreasing frequencies). Reverse the table index, or rewrite the prose hierarchy, so that one index convention is used throughout. |
| Radius table, rows 8–10 (one-based table rows; powers \(\varphi^7,\varphi^8,\varphi^9\)) | Printed values 28.0345, 43.9789, 68.0134 | Correct powers are 29.0344, 46.9787, 76.0132 to four decimals. The audit script stores the full high-precision differences. |
| §10, equations 112–121 | Golden Resonance Operator | Specify the Hilbert space, basis, operator domain and spectrum. A formal weighted sum alone does not determine a self-adjoint physical operator. |
| §11, equations 122–130 (the source sheet also summarizes the argument around 122–131) | Collective-state expectation and coefficient-to-weight map | A freely selected normalized state can encode a target series as an expectation; this is representability, not an independently selected eigenvalue or prediction. Nonnegative modal probabilities cannot encode a negative coefficient block. |
| Equation 132 | Energy contribution per mode | The audit transcribes the fixed-\(m\) contribution as independent of level \(n\), \(2\rho v^2m^2\pi^3\). Summing that same positive contribution over infinitely many levels diverges. This conclusion is conditional on the equation's transcription and on an untruncated infinite level sum. |

### 8.1 Exact arithmetic correction in the Pellis Function (separate from the shell geometry)

The same already supplied source and Document C contain a separate arithmetic audit of
\[
P_{\rm core}(\varphi)=360\varphi^{-2}-2\varphi^{-3}+(3\varphi)^{-5}
=\frac{264373-88447\sqrt5}{486}.
\]
The exact expression evaluates to \(137.0359991647656393\ldots\). Two printed numerical statements also require correction: the source's stated CODATA absolute/relative differences do not match subtraction of its displayed central value \(137.035999177\), and \((3\varphi)^5\) is \(2694.9112963\ldots\), not \(6158.64\). The reciprocal \((3\varphi)^{-5}\) is \(0.00037106972736\ldots\). These are arithmetic corrections; they do not prove a physical derivation of \(\alpha\).

### 8.2 Scope safeguard

The Fibonacci-radius finite-volume model in document 07 is not the source hierarchy in equations 99–111. It is a separate discretization. The corrections above concern Pellis's exact geometric-ratio construction and the source's printed operator/energy equations. No source equation is silently replaced; the corrected forms are recorded alongside their source locations.
