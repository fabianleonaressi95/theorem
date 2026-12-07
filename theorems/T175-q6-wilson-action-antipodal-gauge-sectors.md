# T175 — Q6 Wilson action and antipodal gauge sectors

**Status:** **DEFINITION / PROGRAM CARD.** Everything below is a precise definition or an explicitly open question. No theorem, no simulation result, and no physical claim is asserted here. This card exists so that the Wilson-theory programme has a canonical anchor before any dynamics is computed.

**Scope warning:** a single finite Q6 complex cannot exhibit confinement or a mass gap. Any area law must be formulated on a *family* of refinements \(n\to\infty\) (or an embedded quasicrystal family), and the mass gap requires a continuum-limit statement. Nothing in this card presupposes either.

## 1. Setting

Refinement-\(n\) complex of [audit_q6_singular_feec_refinement.py](../scripts/audit_q6_singular_feec_refinement.py): vertices \(V_n\), oriented edges \(E_n\) (canonical \(a\to b\), \(a<b\)), square faces \(F_n\). Link variables \(U_e\in SU(2)\) on \(E_n\); plaquette holonomy \(U_f\) as in T174 §4 (cyclic traversal, \(U_e^\dagger\) on reversed steps).

## 2. Wilson action and partition function

\[
S_W[U]=\sum_{f\in F_n}\Bigl(1-\tfrac12\operatorname{Re}\operatorname{Tr}U_f\Bigr),
\qquad
Z_n(\beta)=\int_{SU(2)^{|E_n|}}\prod_{e}dU_e\;
e^{-\beta S_W[U]},
\]
with \(dU_e\) the normalized Haar measure. Standard conventions: plaquette orientation fixed once per face; reversal of a face orientation sends \(U_f\to U_f^\dagger\) and leaves \(\operatorname{Re}\operatorname{Tr}U_f\) invariant, so \(S_W\) is orientation-independent.

## 3. Antipodal gauge sector

By T174, the central gauge element \(g(x)=(-1)^{|x|}I\) acts as \(U_e\mapsto-U_e\) on every link and leaves every \(U_f\) and \(S_W\) invariant. Define the \(\mathbb Z_2\)-grading on link configurations by
\[
\eta[U]=\prod_{e\in E_n}\eta_e,\qquad
\eta_e=\begin{cases}+1 & U_e\text{ in chosen fundamental domain},\\ -1 & -U_e\text{ chosen},\end{cases}
\]
*only after* a measurable section of \(SU(2)/\{\pm I\}\) is fixed — the naive product is not gauge invariant. **OPEN:** a gauge-invariant sector observable must be built from quantities insensitive to local gauge, e.g. traces of non-contractible loops or correlators of gauge-invariant operators; the central \(\mathbb Z_2\) acts trivially on all such traces by construction (it is central). Consequently:

> **Proposition to prove or refute:** the central grading is a *gauge* transformation, hence acts trivially on every gauge-invariant observable by definition — it cannot by itself produce a nontrivial superselection sector. Any "antipodal gauge sector" must therefore be defined on a *larger* structure — e.g. the cochain/FEEC sector of T173, a doubled (PSU/Anti-Twin) link variable, or an explicit symmetry-breaking boundary condition.

This is the precise point where the naive expectation ("the \(\mathbb Z_2\) gives two sectors") fails and must be repaired before dynamics is simulated.

## 4. Loop operators and the area-law question

For a closed lattice loop \(\gamma=\partial S\) enclosing plaquette set \(S\),
\[
W_\gamma[U]=\operatorname{Tr}\prod_{e\in\gamma}U_e^{\pm1},
\qquad
\langle W_\gamma\rangle_\beta
=\frac1{Z_n(\beta)}\int\prod_e dU_e\;W_\gamma\,e^{-\beta S_W}.
\]

**Area law (target statement, OPEN):** there exist \(\sigma>0\) and \(C\) such that along a refinement sequence \(n\to\infty\) with physical area \(A(\gamma_n)\to A\),
\[
-\ln\langle W_{\gamma_n}\rangle_{\beta}\;\sim\;\sigma(\beta)\,A .
\]
On the bare Q6 at fixed \(n=1\) only perimeter/finite-size statements are possible; no area law can be certified at finite volume.

## 5. Work queue for this card

1. Fix conventions: edge orientation, face traversal, Haar measure, \(\beta\) normalization — write them once, reference everywhere.
2. Implement exact enumeration or MCMC for small \(n\); verify detailed balance and reproduce the exactly solvable limits (\(\beta=0\) factorization; strong-coupling expansion to first orders).
3. Compute \(\langle W_\gamma\rangle\) for the contractible loops of the 240 faces and for non-contractible loops of the \(Q_6\) cubical 2-skeleton. First pin down \(b_1\) exactly: the FEEC Hodge computation at \(n=1\) gives \(\dim\ker d_1-\dim\operatorname{im}d_0=63-63=0\), i.e. **no harmonic 1-forms**, but \(\pi_1\) may still be a nontrivial perfect group — certify the homology and, if needed, the fundamental group separately.
4. Only then attempt the refinement family \(n\to\infty\) and formulate the area-law conjecture with explicit constants.
5. Relate any sector decomposition to T173/T174 only through operators proven gauge-invariant; do not import the cochain grading by analogy.

## 6. Dependencies and boundaries

- Gauge covariance and the central \(\mathbb Z_2\): [T174](T174-q6-antipodal-equivariance-gauge-covariance.md).
- FEEC masses and spectral sectors underlying any geometric coupling: [T173](T173-q6-vertex-sector-spectral-theorem.md).
- PSU/Anti-Twin two-sheet variables (possible route to a *non-central* grading): [PSU–Anti-Twin dossier](../research/PSU_ANTITWIN_FDT_LQG_SAKHAROV_PARASTATISTICS_2026-12-03.md); register row "PSU / Anti-Twin".
- This card deliberately does **not** claim a QCD, continuum, or material correspondence.
