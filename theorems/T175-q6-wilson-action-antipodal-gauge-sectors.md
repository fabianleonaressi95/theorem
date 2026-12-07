# T175 — Q6 Wilson action and antipodal gauge sectors

**Status:** **PARTIALLY CERTIFIED.** The homology of the 2-skeleton is exact (\(b_1=0\), §5.3) and the MCMC engine is validated against exactly solvable limits (§5.2). Everything else — loop spectra, sector observables, area law, mass gap — remains **DEFINITION / OPEN** as stated below.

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

1. ~~Fix conventions~~ — done in [audit_q6_wilson_mcmc.py](../scripts/audit_q6_wilson_mcmc.py): canonical edge orientation \(a\to b\), \(a<b\); cyclic face traversal with \(U_e^\dagger\) on reversed steps; Haar measure on \(SU(2)\) via unit quaternions; coupling \(\kappa\) in \(Z=\int\prod dU_e\,e^{\kappa\sum_f\operatorname{ReTr}U_f}\).
2. **DONE (engine validation).** Independence-Metropolis SU(2) sampler implemented with exact local staple kernels. Benchmark matrix (code `83085601`, \(n_{burn}=300\), \(n_{sweeps}=1500\), measurement every sweep, binning stderr, lag-1 autocorrelation, quarter-mean drift):

   | \(\kappa\) | \(\langle W_p\rangle\) | stderr | \(\kappa/2\) (leading lattice SC) | isolated-plaquette resummed | acceptance | \(\rho_1\) |
   |---:|---:|---:|---:|---:|---:|---:|
   | 0 | 0.00226 | 0.00167 | 0 (exact) | — | 1.000 | −0.06 |
   | 0.05 | 0.02487 | 0.00094 | 0.02500 | 0.02499 | 0.939 | 0.02 |
   | 0.10 | 0.04738 | 0.00110 | 0.05000 | 0.04992 | 0.879 | 0.08 |
   | 0.20 | 0.10084 | 0.00105 | 0.10000 | 0.09934 | 0.761 | 0.09 |

   Assessment: \(\kappa=0\) consistent with exact Haar value \(0\); \(\kappa=0.05\) and \(\kappa=0.20\) agree with the leading lattice strong-coupling term \(\kappa/2\) within \(<1\sigma\). The \(\kappa=0.10\) point sits \(\approx2.4\sigma\) below \(\kappa/2\) with a mild downward quarter-mean drift — flagged for larger statistics rather than interpreted as physics. The isolated-plaquette resummed value \(I_2(2\kappa)/I_1(2\kappa)\) is reported separately: it coincides with \(\kappa/2\) at \(O(\kappa)\) but its higher-order coefficients differ from the lattice series, so it is **not** a same-order benchmark. Remaining: larger statistics at \(\kappa=0.1\), autocorrelation-integrated error, and an intermediate-coupling check.
3. **\(b_1\) pinned down exactly.** Sympy rational rank gives \(\operatorname{rank}d_0=63\), \(\operatorname{rank}d_1=129\), hence \(b_0=1\), \(b_1=0\), \(b_2=111\), and \(\chi=112\) consistently. **No harmonic 1-forms exist**; Wilson loops are necessarily built from contractible (or torsion) cycles only. Whether \(\pi_1\) of the 2-skeleton is a nontrivial perfect group remains open but is irrelevant for homology-level loop operators.
4. Compute \(\langle W_\gamma\rangle\) for the 240 face plaquettes and for composite loops (e.g. chains of adjacent faces) at several \(\kappa\); look for perimeter-vs-area scaling *within the finite complex* — this is a finite-size diagnostic, not the asymptotic area law.
5. Only then attempt the refinement family \(n\to\infty\) and formulate the area-law conjecture with explicit constants.
6. Relate any sector decomposition to T173/T174 only through operators proven gauge-invariant; do not import the cochain grading by analogy.

## 6. Dependencies and boundaries

- Gauge covariance and the central \(\mathbb Z_2\): [T174](T174-q6-antipodal-equivariance-gauge-covariance.md).
- FEEC masses and spectral sectors underlying any geometric coupling: [T173](T173-q6-vertex-sector-spectral-theorem.md).
- PSU/Anti-Twin two-sheet variables (possible route to a *non-central* grading): [PSU–Anti-Twin dossier](../research/PSU_ANTITWIN_FDT_LQG_SAKHAROV_PARASTATISTICS_2026-12-03.md); register row "PSU / Anti-Twin".
- This card deliberately does **not** claim a QCD, continuum, or material correspondence.
