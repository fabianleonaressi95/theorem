# T340 — Ramanujan's original Riemann papers and the Q6/Kristall boundary

## Purpose

This audit follows the user's clarification: "Ramanujan" means Srinivasa
Ramanujan's own published writings, not Ramanujan graphs. It complements
(rather than repeats) PRs #1040–#1041 and T339.

The historical source chain is direct:

1. **1915 — "New expressions for Riemann's functions xi(s) and Xi(t)"**,
   *Quarterly Journal of Mathematics* 46 (1915), 253–260. Ramanujan studies
   an integral transformation with positive real parameters
   \(\alpha,\beta\) satisfying \(\alpha\beta=\pi^2\), and expresses the
   difference of the two transformed integral expressions in terms of
   \(\Xi(t/2)\), Gamma factors, and
   \(\sin((t/8)\log(\beta/\alpha))\).
2. **1915 — "Highly composite numbers"**, *Proceedings of the London
   Mathematical Society*, series 2, 14 (1915), 347–409. The paper develops
   the structure of highly composite and superior highly composite numbers.
   Ramanujan explicitly separates unconditional divisor-order results from
   sharper conclusions that depend on assuming the Riemann hypothesis.
3. **1916 — "Some formulae in the analytic theory of numbers"**,
   *Messenger of Mathematics* 45 (1916), 81–84. Ramanujan explicitly
   introduces the Riemann zeta function and the divisor-counting function
   \(d(x)\). The online scan's OCR of several displayed series is corrupted;
   this audit therefore records the paper's subject and definitions but does
   not silently reconstruct ambiguous equations from OCR.

These are genuine links to Riemann's zeta/xi theory in Ramanujan's own
publications. They do **not** amount to a proof of the Riemann hypothesis.

## Exact finite Q6 certificate

For the six-cube graph \(Q_6\), vertices are bit strings
\(x\in\{0,1\}^6\), with edges joining strings that differ in one bit.
For every subset \(S\subseteq\{1,\ldots,6\}\), the Walsh character

\[
\chi_S(x)=(-1)^{\sum_{i\in S}x_i}
\]

is an adjacency eigenvector with eigenvalue \(6-2|S|\). Thus the spectrum
with multiplicity is \(6-2k\) with multiplicity \(\binom 6k\), for
\(0\leq k\leq6\). The multiplicities are symmetric under
\(k\leftrightarrow6-k\), so the spectrum is symmetric under
\(\lambda\leftrightarrow-\lambda\).

Equivalently, multiplication by the bipartition sign
\(Jf(x)=(-1)^{|x|}f(x)\) satisfies \(JAJ=-A\). The script checks this
identity pointwise on every vertex and every Walsh character, using integer
arithmetic only.

This gives a precise finite **spectral symmetry** on Q6 that can be placed
beside the evenness/symmetry phenomena in the completed Riemann xi theory.
It is a comparison of involutive symmetries, not an intertwining theorem:
no map from Q6 eigenvectors to zeta zeros is constructed.

## Kristall: what is and is not certified

The finite structural model used here is the full 14-site graph: 8 cube
vertices, 6 octahedral axis vertices, 12 cube edges, 12 octahedron edges,
and 24 mixed incidences (48 edges total). The script checks these counts and
the degree histogram (8 sites of degree 6, 6 sites of degree 8).

Unlike Q6, this full graph contains triangles and is not bipartite. Therefore
the Q6 sign-conjugation identity \(JAJ=-A\) must not be transferred to
Kristall. No spectral pairing, antipodal sign exchange, or common
representation between Q6 and Kristall is claimed here.

## Relation to previous repository work

- **PR #1040** already audited Ramanujan's 1913 letter to Hardy and the
  prime-counting reconstruction. T340 does not repeat that letter audit.
- **PR #1041** already develops Möbius dilation and Q6 Hodge/heat operators.
- **T339** already audits Hashimoto/Ihara primitive graph cycles on Q6 and
  the full Kristall graph. T340 does not repeat cycle enumeration.

T340 adds the published 1915 xi/Xi paper and the 1915/1916 published
number-theory papers as a source-grounded historical layer, then records
exactly where the Q6 spectral analogy stops.

## Epistemic status

- **SOURCE-VERIFIED:** titles, publication venues/dates, and the explicit
  topics stated in the original published papers.
- **EXACT_CERTIFICATE:** Q6 Walsh eigenvectors, eigenvalues, multiplicities,
  and the bipartition sign-conjugation identity.
- **EXACT_CERTIFICATE:** full 14-site Kristall graph's vertex/edge counts
  and degree histogram under the explicitly stated graph definition.
- **ANALOGY ONLY:** Q6 spectral sign symmetry compared with the symmetry
  properties of completed zeta/xi functions.
- **OPEN:** a canonical operator intertwining Ramanujan's integral
  transformation with Q6; a Q6/Kristall spectral correspondence; any
  implication for zeta zeros or the Riemann hypothesis.

## Reproduction

\`\`\`bash
python scripts/audits/t340_ramanujan_riemann_q6_kristall.py
python -m unittest discover -s tests -p 'test_t340_*.py'
\`\`\`

## Primary-source links

- Ramanujan, "New expressions for Riemann's functions xi(s) and Xi(t)"
  (1915): https://ramanujan.sirinudi.org/Volumes/published/ram14.html
- Ramanujan, "Highly composite numbers" (1915):
  https://ramanujan.sirinudi.org/Volumes/published/ram15.html
- Ramanujan, "Some formulae in the analytic theory of numbers" (1916):
  collected-papers scan, pp. 133–135 in the 1927 collection:
  https://peachf.org/images/SouthAsia/IndiaMathPapersRamanujan.pdf#page=169
- Collected published-paper bibliography:
  https://ramanujan.sirinudi.org/html/published_papers.html
