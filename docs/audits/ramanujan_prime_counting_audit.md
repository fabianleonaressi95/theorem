# Audit of Ramanujan's prime-counting formulas (letter to Hardy, 27 February 1913)

**Scope.** This note audits the transcription and reconstruction in the 52-page PDF supplied in the conversation. It distinguishes exact identities, standard approximation functions, finite numerical truncations, and claims not justified by the reconstruction.

## 1. Exact prime-power identity

Let pi(x) count primes p <= x. Define
\[
J(x)=\sum_{p^m\le x}\frac1m
=\sum_{m\ge1}\frac1m\pi(x^{1/m}).
\]
For fixed x the sum is finite, since pi(y)=0 for y<2.

For Re(s)>1, Euler's product gives
\[
\log\zeta(s)=\sum_p\sum_{m\ge1}\frac{p^{-ms}}m.
\]
Using the Stieltjes measure dJ and integration by parts,
\[
\boxed{\frac{\log\zeta(s)}s=\int_1^\infty J(x)x^{-s-1}\,dx.}
\]
This is exact in the stated half-plane.

## 2. Exact Mobius inversion

From the definition of J,
\[
\boxed{\pi(x)=\sum_{m\ge1}\frac{\mu(m)}mJ(x^{1/m}).}
\]
For fixed x this is finite. Only square-free m contribute; the sign is (-1)^omega(m).

Replacing J(y) by a logarithmic-integral approximation is not an exact inversion formula for pi(x).

## 3. Logarithmic integral and Soldner constant

Let mu_S be the positive zero of li(x)=Ei(log x):
\[
\operatorname{li}(\mu_S)=0,\qquad
\mu_S\approx1.451369234883381\ldots
\]
The decimal 1.45136380 printed in the supplied PDF is inaccurate in its final digits.

Define the offset logarithmic integral L(x)=Ei(log x), for x>1. Its zero is mu_S.

The Riemann prime-counting approximation is conventionally
\[
R(x)=1+\sum_{k=1}^{\infty}
\frac{(\log x)^k}{k\,k!\,\zeta(k+1)},\qquad x>1.
\]
This is the Gram series for the Riemann R-function. It converges for each fixed x>1. It is not equal to pi(x) in general.

## 4. Defect in the PDF's proposed Gram-series derivation

The PDF expands L(x^(1/m)), substitutes it into the Mobius-inverted expression, and then uses
\[
\sum_{m\ge1}\frac{\mu(m)}m=0,\quad
\sum_{m\ge1}\frac{\mu(m)\log m}m=-1,\quad
\sum_{m\ge1}\frac{\mu(m)}{m^{k+1}}=\frac1{\zeta(k+1)}.
\]
The third identity is valid for k+1>1 by the absolutely convergent Dirichlet series for 1/zeta(s). The first two are not ordinary convergent series identities and cannot be inserted termwise as written. The constant and logarithmic terms cannot be separated and summed in this way.

A second error follows: the PDF says it retains the odd powers that govern the expansion. The Gram series contains every positive integer power k=1,2,3,... . The even-k terms do not vanish. Only the subseries k=2r-1 can be rewritten using Euler's Bernoulli formula for zeta(2r). This does not justify discarding the complementary even-k terms.

Verdict: the Gram series itself is valid; the PDF's displayed Mobius-termwise derivation is invalid as written; the claimed odd-power-only reduction is incomplete.

## 5. Correct Bernoulli conversion for the odd-k subseries

For k=2r-1, Euler's formula
\[
\zeta(2r)=\frac{(2\pi)^{2r}|B_{2r}|}{2(2r)!}
\]
gives
\[
\frac{(\log x)^{2r-1}}
{(2r-1)(2r-1)!\zeta(2r)}
=
\boxed{\frac{4r}{(2r-1)|B_{2r}|}
\frac{(\log x)^{2r-1}}{(2\pi)^{2r}}.}
\]
This describes only the odd-k part of the Gram series. The even-k part involves odd zeta values and does not reduce through Euler's even-zeta formula.

The typeset equation (2) in the supplied transcription is visually/OCR ambiguous in its powers and prefactors. It must be checked against a reliable manuscript image before claiming exact term-by-term agreement.

## 6. Ramanujan's first integral: the PDF does not prove it

The letter records an integral involving a^x/(x zeta(x+1) Gamma(x+1)). The PDF replaces 1/zeta(x+1) by its Dirichlet series and interchanges sum and integral. This is not justified: each separated inner integral has a singularity at x=0 and diverges there. Cancellation in the full integrand cannot be discarded by splitting it into divergent pieces.

The historical statement about Hardy and Littlewood in 1914 needs a precise primary or secondary citation. This audit does not certify the first integral as an exact identity for pi(e^a).

## 7. Mobius-li truncations: correct interpretation

The finite quantity computed in the PDF is
\[
T(x)=\sum_{m\in S}\frac{\mu(m)}m
\int_{\mu_S}^{x^{1/m}}\frac{dt}{\log t},
\]
where S is the finite set of square-free indices retained by the source's practical stopping rule.

The source's practical rule is not simply “stop when x^(1/m) crosses mu_S”. It includes the first retained term for which the **unweighted** offset-li integral drops below 1, and then stops. For example, at x=24 it retains m=1,2,3,5, producing approximately 8.553728. The zero-crossing x^(1/m)=mu_S is a separate condition ensuring that the offset integral has not become negative.

This is a finite heuristic approximation, not the exact Mobius inversion formula and not a convergent infinite series obtained by simply replacing J with li. A term becoming smaller than one does not prove that the remaining tail is negligible. A rigorous error estimate needs a bound for J(y)-L(y) and control of the accumulated weighted remainder.

The cutoff is a practical prescription in the letter, not an optimal-truncation theorem with a proved error bound.

## 8. Asymptotic expansion of li

Repeated integration by parts gives, for fixed N and large x,
\[
\operatorname{li}(x)=\frac{x}{\log x}
\left(\sum_{j=0}^{N-1}\frac{j!}{(\log x)^j}\right)
+O\!\left(\frac{N!x}{(\log x)^{N+1}}\right).
\]
The formal factorial series diverges if continued indefinitely. Truncating near its least term is useful asymptotically, but the explicit theta(delta) correction in the PDF needs an independent derivation and a remainder bound.

## 9. Reproducible checks and status

The companion script scripts/ramanujan_prime_audit.py computes exact pi(n) by a sieve, the source's finite Soldner-offset-li truncation term by term, and the Gram series R(n). These are numerical checks, not proofs.

No numerical proximity among 1729, 4096, phi, zeta(2), or prime counts establishes an algebraic or physical law. Such observations remain exploratory until an exact identity or theorem is proved.

## 10. Audit verdict

| Claim | Status |
|---|---|
| Euler-product identity for log zeta | Proved for Re(s)>1 |
| Stieltjes transform of J | Proved for Re(s)>1 |
| Mobius inversion J to pi | Exact, finite for fixed x |
| Gram series for R(x) | Valid standard convergent series |
| PDF's termwise Gram derivation | Invalid as written |
| Odd powers alone give the whole Gram series | False/incomplete |
| Bernoulli conversion for odd-k subseries | Correct formula above |
| First integral in the letter | Not established by the PDF's argument |
| Soldner cutoff is an optimal error criterion | Not proved |
| Mobius-li finite tables | Numerical heuristic; require recalculation |
| Golden-ratio/string-theory connections | Exploratory observations, not theorems |

**Disposition:** retain the exact prime-power identity and Mobius inversion as theorem-level results; retain the Gram series as a standard analytic representation of R(x) with an independent citation/proof; mark the first integral, the PDF's Gram derivation, the truncation-error claim, and the proposed physical/arithmetic connections as unresolved or exploratory.


## 11. Primary-source and archival references

The historical document underlying the letter discussed here is catalogued as:

- Srinivasa Ramanujan, *Letters to G. H. Hardy*, 1913–1914 (with a covering letter by G. H. Hardy to A. F. Scholfield, 1940), Cambridge University Library, **MS Add. 7011**, five items/five letters. Digital surrogate: [Cambridge University Digital Library, MS-ADD-07011](https://cudl.lib.cam.ac.uk/view/MS-ADD-07011); direct first-page viewer: [MS-ADD-07011/1](https://cudl.lib.cam.ac.uk/view/MS-ADD-07011/1).
- The letter of 27 February 1913 is reproduced in *Notices of the American Mathematical Society*, vol. 53, no. 6 (June/July 2006), p. 651; the editorial caption identifies the reproduced page as folio 5r of MS Add. 7011 and credits the Syndics of Cambridge University Library.

**Source-use qualification.** The Cambridge catalogue establishes the archival identity and provenance of MS Add. 7011. The AMS reproduction independently identifies folio 5r as the 27 February 1913 letter. The CUDL viewer is the primary digital surrogate, but its page image could not be inspected in this automated audit. Consequently this bibliographic entry authenticates the document, not the exact reading of every formula in the supplied 52-page reconstruction. Formula-level transcription claims remain subject to direct collation against the manuscript image.
