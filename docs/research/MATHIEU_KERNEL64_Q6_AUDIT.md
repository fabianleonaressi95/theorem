# Mathieu kernel-64 / Q6 audit

**Status:** CONDITIONAL for the set-theoretic (1+7+7+49) identification; OPEN for a geometric, spin-foam, or dynamical PSU–Q6 correspondence.

**Source audited:** François Mathieu, *Unified Geometric Origin of Mass and the Thermodynamic Limit of Biological Observation: Planck Spherical Units, Spin-Foam Substrate and the Observer’s Cost* (2 March 2026), especially Eqs. (10)–(15), pp. 3–4.

## 1. Exact algebraic audit of Eq. (14)

Write
[
x:=r_p/\ell_P,\qquad \lambda_p=r_p/4.
]
Using the paper's Eq. (10) and the definitions in its two-screening paragraph:
[
R_p=8x^3,\quad
\eta_p=16x^2,\quad
\eta_\lambda=16(\lambda_p/\ell_P)^2=x^2,\quad
\eta_{64}=\eta_p/16=x^2.
]
Consequently the first two displayed expressions in Eq. (14) agree:
[
\frac{8R_p}{\eta_\lambda\eta_p}
=\frac{8\cdot8x^3}{x^2\cdot16x^2}
=\frac4x,
\qquad
\frac{R_p}{2\eta_\lambda\eta_{64}}
=\frac{8x^3}{2x^2x^2}
=\frac4x.
]
But Eq. (12) defines \(\Phi_p=R_p/\eta_p=x/2\), hence
[
2\Phi_p=x.
]
Thus Eq. (14) asserts \(4/x=x\), which would require \(x^2=4\). This is not the proton/Planck scale regime. The three expressions in Eq. (14) are therefore not algebraically equivalent under the paper's own definitions.

There is a second independent inconsistency in Eq. (15). The first equality there,
[
r_p=4\ell_P\sqrt{m_\ell/m_p},
]
does not follow from the preceding Eq. (14) mass factor \(m_p=(4/x)m_\ell\); that relation instead gives \(r_p=4\ell_P(m_\ell/m_p)\). The square-root dependence requires a different mass formula. The further equality to \(4\hbar/(m_pc)=4\lambda_p\) also needs a separately stated convention for \(m_\ell\) and a derivation; it is not implied by the displayed square-root expression in general.

**Audit conclusion:** do not import Eq. (14) or Eq. (15) as a proved PSU mass theorem. The discrepancy must be resolved by the source author or by a corrected derivation with all conventions stated.

## 2. What the “kernel-64” actually specifies

The paper says that the second screening surface is enlarged to (2\ell_P) “(kernel-64 aggregates)” and sets \(\eta_{64}=\eta_p/16\). In the inspected passage it does not define:
- the 64 aggregate labels or their internal state space;
- an incidence relation or adjacency graph among aggregates;
- an orientation, boundary operator, or 2-complex;
- a spin assignment, intertwiner, or EPRL amplitude for each aggregate;
- a map from those aggregates to a specific combinatorial complex.

Therefore “64” alone specifies cardinality, not a canonical Q6 structure.

## 3. Exact set-theoretic match with the Q6 (1+7+7+49) split

Let (T=\{0\}\sqcup T^\times), where (0) is the distinguished reference element (the K'un reference) and \(|T^\times|=7\). For (Q_6=T\times T), the product partition is
[
Q_6=
\{(0,0)\}
\sqcup(T^\times\times\{0\})
\sqcup(\{0\}\times T^\times)
\sqcup(T^\times\times T^\times),
]
with cardinalities
[
64=1+7+7+49.
]
This is an exact and canonical partition once the two distinguished reference elements are fixed. It gives a natural *candidate labelling* for 64 aggregates:
- one reference aggregate;
- seven first-factor aggregates;
- seven second-factor aggregates;
- 49 mixed aggregates.

However, this proves only a decomposition of a 64-element set. It does **not** prove that Mathieu's aggregates carry Q6 incidence, the Q6 boundary maps, the 192-edge/240-face structure, a spin-foam amplitude, or the PSU/Anti-Twin dynamics. Those require additional structure-preserving maps and compatibility identities.

## 4. Formal correspondence target

A genuine PSU–Q6 correspondence would require at least:
1. a specified set \(K_{64}\) of Mathieu aggregate labels;
2. a bijection \(f:K_{64}\to T\times T\);
3. source incidence data (at minimum a graph, preferably an oriented 2-complex);
4. proof that \(f\) preserves the specified incidence/adjacency and any distinguished cap/reference decomposition;
5. if spin foam is claimed, compatible labels \(j_f,\iota_e\) and an amplitude-preservation statement;
6. an independent corrected derivation of the screening mass formula.

Until items 1 and 3 are supplied, item 2 can be chosen arbitrarily and has no physical content.

## 5. Register classification

| Claim | Status | Reason |
|---|---|---|
| (Q_6=T\times T) has 64 elements | PROVED (combinatorial definition) | (8\cdot8=64). |
| Distinguished product split is (1+7+7+49) | PROVED (combinatorial) | Direct disjoint product partition. |
| Mathieu's kernel-64 can be bijected as a bare set with Q6 | EXACT (set cardinality only) | Any two 64-element sets admit bijections; no canonical source labels given. |
| Mathieu's kernel-64 is Q6 as an incidence complex | OPEN | Source does not define aggregate incidence. |
| Mathieu Eq. (14) proves proton mass from PSU screening | NOT ESTABLISHED | Its three expressions are algebraically inconsistent under Eqs. (10), (12), (14). |
| Mathieu Eq. (15) follows from Eq. (14) | NOT ESTABLISHED | The mass dependence does not match the displayed square-root formula. |
| PSU–Q6–EPRL dynamics | OPEN | No state/amplitude-preserving construction is supplied. |

## 6. Next mathematical step

Do not assign Q6's 192 edges or 240 faces to the kernel-64 by guesswork. Obtain from the author (or derive from a corrected model) the aggregate incidence rule and the corrected Eq. (14)–(15). Then test whether the resulting labelled complex admits a bijection to Q6 preserving the (1+7+7+49) partition and its boundary operators. Only after that should a spin-foam/EPRL compatibility theorem be attempted.
