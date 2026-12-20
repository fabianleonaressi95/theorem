# Pellis GSR: source-equation correction ledger

**Date:** 2026-12-20  
**Status:** independent mathematical correction note; source transcription and physical interpretation kept separate.  
**Primary source:** Stergios Pellis, *Fine-Structure Constant via the Golden Spheres Resonance*, SSRN 5473588, DOI 10.2139/ssrn.5473588.  
**Purpose:** correct the equation-level inconsistencies before extending the model. This note supplements, and does not silently rewrite, the source or the earlier audit.

## 1. The first correction: fix the radius convention

The source radius table is transcribed in the audit as an **increasing** sequence
\[
R_n=R_0\varphi^n,
\]
while its frequency table is transcribed as
\[
f_n=f_0\varphi^{-n}.
\]
These two scalings are mutually consistent for a fixed dimensionless mode in geometrically similar cavities, because \(f\propto R^{-1}\). The problem is not the opposite signs by themselves; the problem is mixing this outward-growing convention with an inward-shrinking shell convention in later equations or prose.

Choose and state one convention throughout:

- **Outward indexing:** \(R_n=R_0\varphi^n\), \(f_n=f_0\varphi^{-n}\).
- **Inward indexing:** \(r_n=R_0\varphi^{-n}\), \(f_n=f_0\varphi^n\).

They describe the same geometric scale family with reversed indexing. For concentric shells bounded by \(R_n\) and \(R_{n+1}\), the shell is \(R_n<r<R_{n+1}\) in the outward convention, or \(r_{n+1}<r<r_n\) in the inward convention.

**Correction rule:** never write shrinking radii and decreasing frequencies for the same fixed mode. That violates inverse-length scaling.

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
