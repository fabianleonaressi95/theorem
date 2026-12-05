# Q6–Dirac–Wilson–spinor bridge: established chain and open reductions

**Date:** 5 December 2026  
**Status:** synthesis of existing theorem records plus a typed research programme. This note adds no new theorem and does not promote any result.

## 1. Purpose and epistemic rule

The objective is to make the chain from the finite Q6 carrier to a continuum spinor operator explicit without identifying distinct objects merely because they share the label Q6.

The relevant chain is:

\[
Q_6 \longrightarrow \text{Clifford graph operator}
\longrightarrow Q_{6,n}^{\rm cyc}
\longrightarrow \text{Wilson--Dirac operator}
\longrightarrow \text{generalized strong-resolvent limit}.
\]

A separate branch couples the refined operator to smooth gauge connections. The following steps are **not** consequences of that chain and remain open: a geometrically selected \(3+1\) split, Lorentzian causal dynamics, a chiral regulator with controlled anomaly, and an interacting quantum-field limit.

Statuses below distinguish exact algebraic proofs, theorem-level analytic convergence, finite numerical checks, and proposed extensions.

## 2. The finite carrier is not yet a continuum lattice

The base graph is
\[
Q_6=(C_2)^{\square 6}\cong\operatorname{Cay}(\mathbb Z_2^6,\{e_1,\ldots,e_6\}),
\]
with 64 vertices and 192 edges. Its coordinate shifts satisfy \(T_i=T_i^{-1}\). Therefore
\[
(T_i-T_i^{-1})/2=0.
\]
This is an exact obstruction to interpreting the literal six-bit graph as a conventional centered-difference lattice.

With Hermitian generators \(\Gamma_i\) of the Euclidean Clifford algebra \(\mathrm{Cl}_6\), the forward operator
\[
D_+=\sum_{i=1}^6\Gamma_i(T_i-I)
\]
has the exact character-sector identity
\[
D_+(k)^2=4|k|I_8,\qquad k\in\mathbb Z_2^6.
\]
Only the trivial character is a zero sector. This is a finite matrix-spectrum statement, not a Weyl-node count: the base graph has no continuous Brillouin torus, no momentum neighbourhood and no refinement parameter.

**Evidence:** T015 and T016.  
**Boundary:** neither the single zero character nor the finite spectrum establishes a chiral continuum fermion or evades Nielsen–Ninomiya.

## 3. Refinement and the naive doubling obstruction

T017 introduces a distinct family:
\[
Q_{6,n}^{\rm cyc}=(C_{2n})^{\square6},\qquad h_n=n^{-1},
\]
on the six-dimensional periodic torus of side length 2. This is not the same object as the base graph \(Q_6\), nor a power-of-two torus with a different side-length convention.

For spinors with values in \(\mathbb C^8\), define
\[
D_n^{\rm naive}=\sum_{j=1}^6\Gamma_j\frac{T_j-T_j^{-1}}{2h_n}.
\]
Its Fourier symbol is
\[
D_n^{\rm naive}(p)=\frac{i}{h_n}\sum_{j=1}^6\Gamma_j\sin p_j.
\]
It has 64 zero corners \(p_j\in\{0,\pi\}\). Their orientation signs sum to
\[
\sum_{\epsilon\in\{0,1\}^6}(-1)^{|\epsilon|}=(1-1)^6=0.
\]
This is the six-dimensional corner-balance calculation in T017; it must not be relabelled as a four-dimensional physical Weyl-species count.

The Wilson scalar
\[
W_n(p)=\frac r{h_n}\sum_j(1-\cos p_j),\qquad r>0,
\]
gives mass \(2r|\epsilon|/h_n\) at corner \(\epsilon\). It leaves the origin corner massless and lifts the other 63 corners. The mechanism breaks naive chiral anticommutation away from the origin. It is the standard Wilson trade-off, not an evasion of the no-go theorem.

For each fixed physical momentum \(k\in\pi\mathbb Z^6\), the symbol converges to \(i\Gamma\cdot k\), with the explicit sine error bound in T017. By itself, this fixed-mode statement is not a full resolvent theorem.

## 4. The free continuum bridge is already proved

T019 supplies the analytic step beyond fixed-mode consistency. Let
\[
\mathcal H_n=\ell^2((\mathbb Z/2n\mathbb Z)^6,h_n^6)\otimes\mathbb C^8,
\quad
\mathcal H=L^2(\mathbb T^6_2;\mathbb C^8),
\]
and let \(J_n\) be the isometric piecewise-constant embedding, with adjoint \(J_n^*\) given by cell averages. Define
\[
A_n=m_0I+
\frac1{2h_n}\sum_i\Gamma_i(T_i-T_i^{-1})
+\frac r{2h_n}\sum_i(2I-T_i-T_i^{-1}),
\]
and
\[
A=m_0I+\sum_i\Gamma_i\partial_i,\qquad
\mathcal D(A)=H^1(\mathbb T^6_2;\mathbb C^8).
\]
The Wilson quadratic form is nonnegative, so both resolvents are uniformly bounded on \(\operatorname{Re}z<m_0\). Fixed Fourier modes converge, and density of finite Fourier sums yields
\[
J_n(A_n-z)^{-1}J_n^*f\longrightarrow(A-z)^{-1}f
\quad\text{strongly in }\mathcal H.
\]

**Status [PROVED]:** generalized strong-resolvent convergence for the free, translation-invariant, six-dimensional periodic refinement, with the comparison maps \(J_n,J_n^*\) and the stated common half-plane. Fixed-mode eigenvalue convergence follows.

**Not claimed:** norm-resolvent convergence, uniform control of moving spectral windows, or a physical \(3+1\)-dimensional limit.

## 5. Gauge-covariant bridge is also proved for fixed smooth backgrounds

The finite graph covariance statement T014 is conditional on a specified edge-link law and does not itself establish adjointness, positivity or continuum convergence.

The separate Q6 periodic Wilson construction fixes those conventions. With unitary \(SU(3)\) links and covariant shifts \(S_{n,i}\), set
\[
A_n^{\mathcal A}=m_0I+
\frac1{2h_n}\sum_i(\Gamma_i\otimes I_3)(S_{n,i}-S_{n,i}^*)
+\frac r{2h_n}\sum_i(2I-S_{n,i}-S_{n,i}^*).
\]
The reverse edge is represented by the adjoint shift. The operator is gauge covariant; its kinetic part is anti-Hermitian; its Wilson term is self-adjoint and nonnegative; and the same left-half-plane resolvent bound holds.

T020 then fixes a smooth periodic anti-Hermitian connection \(\mathcal A_i\in\mathfrak{su}(3)\), constructs the link variables by parallel transport, and proves a first-order cell-average consistency estimate
\[
\|J_nA_n^{\mathcal A}P_n\phi-A_{\mathcal A}\phi\|
\le C(\mathcal A,\phi,r,m_0)h_n,
\]
for each fixed smooth section \(\phi\), where
\[
A_{\mathcal A}=m_0I+\sum_i(\Gamma_i\otimes I_3)(\partial_i+\mathcal A_i).
\]
Together with the uniform resolvent bound and density of smooth sections, this gives generalized strong-resolvent convergence for every fixed smooth background connection.

**Status [PROVED]:** the analytic consistency estimate and generalized strong-resolvent conclusion in T020, under its stated smoothness, periodicity, link-orientation and fixed-background hypotheses. Exact finite-lattice gauge covariance and Wilson positivity are also proved there.

**Status [NUMERICAL]:** the non-Abelian finite-link and plaquette-refinement audits are numerical corroboration for the selected test fields; they are not the proof of the analytic estimate.

**Not claimed:** integration over gauge fields, reflection positivity of the interacting theory, fermion determinant control, confinement, baryon masses or interacting continuum QCD.

## 6. The missing geometric \(3+1\) spinor reduction

The continuum operator proved in T019/T020 is a Euclidean operator on a six-dimensional torus. It is not a Lorentzian \(3+1\)-dimensional Dirac operator.

An algebraic \(4+2\) factorization of the complex Clifford module is possible after choosing four generators. On \(\mathbb C^4\otimes\mathbb C^2\), one may write
\[
\Gamma_a=\gamma_a^{(4)}\otimes\sigma_3\quad(a=1,\ldots,4),\qquad
\Gamma_5=I_4\otimes\sigma_1,\qquad
\Gamma_6=I_4\otimes\sigma_2.
\]
This is a valid representation identity for Euclidean \(\mathrm{Cl}_6\), but it is only an algebraic tensor factorization. It does not show that the six geometric Q6 axes possess an invariant four-plane, nor does it define a physical internal doublet.

The relevant geometric symmetry result is instead T121. Its exact signed-axis \(A_5\)-representation on \(\mathbb R^6\) decomposes as
\[
\mathbb R^6=V_3\oplus V_{3'},\qquad
P_3=\tfrac12I_6+\tfrac{\sqrt5}{10}B,\quad
P_{3'}=\tfrac12I_6-\tfrac{\sqrt5}{10}B,\quad B^2=5I_6,
\]
where \(V_3,V_{3'}\) are inequivalent irreducible three-dimensional modules and the projectors commute with all 60 signed-axis actions. T147 supplies the corresponding Euclidean \(\mathrm{Spin}(6)\) module and describes the restriction to the \(\mathrm{Spin}(3)\times\mathrm{Spin}(3)\) subgroup. Thus the symmetry-adapted geometric split already established is \(3+3\), not \(4+2\).

We added an exact orbit–stabilizer audit of the proposed coordinate \(4+2\) split. The \(A_5\)-action is transitive on the 15 choices of a two-axis subset; each setwise stabilizer has order 4 and element orders \((1,2,2,2)\), hence is a Klein four subgroup. No coordinate \(4+2\) split is invariant under the full \(A_5\). More generally, because the T121 representation is a sum of two inequivalent irreducible 3D modules, it has no \(A_5\)-invariant four-dimensional subspace. This is an exact finite representation-theoretic obstruction to treating the algebraic \(4+2\) factorization as the geometrically selected Q6 reduction.

Neither the \(3+3\) Euclidean split nor the algebraic \(4+2\) factorization removes derivatives, selects physical time, or produces Lorentzian signature. The T161 geometric spine still lists the time leg, Lorentzian coframe and continuum spinor limit as open obligations. The next theorem is therefore a conditional reduction theorem with explicit data:
1. a specified rank-four Lorentzian distribution or a justified alternative reduction compatible with the \(A_5\)-adapted \(3+3\) carrier;
2. a compatible Clifford-module decomposition and chirality operators;
3. a projection/constraint on the discarded directions, with domain and adjoint specified;
4. proof that the reduced operator is local, gauge covariant and self-adjoint (or has the stated Lorentzian Hamiltonian adjoint);
5. convergence of the reduced resolvents to the target \(3+1\)-dimensional operator;
6. a derived time orientation, causal structure and symmetry action on the reduced bundle.

Until these conditions are supplied, the Lorentzian reduction is **[OPEN]**.

## 7. Chiral symmetry, index and anomaly: the next regulator bridge

The Wilson operator removes unwanted corners by breaking the naive anticommutation with chirality at finite spacing. Therefore the following objects must be kept distinct:
- the finite-dimensional chirality matrix \(\Gamma_*\);
- naive chiral anticommutation;
- the Wilson \(\Gamma_*\)-Hermiticity relation;
- a Ginsparg–Wilson relation for a separately constructed effective Dirac operator;
- the integer index and its continuum anomaly limit.

A possible research route is an overlap construction from a Hermitian Wilson kernel \(H_W=\Gamma_*(D_W-m_c)\), provided a parameter range and a uniform spectral gap are established. One would then need to prove locality of the sign/kernel operator under explicit link-admissibility hypotheses and verify the Ginsparg–Wilson identity
\[
\Gamma_*D+D\Gamma_*=aD\Gamma_*D
\]
in the chosen normalization. The finite-lattice index candidate is
\[
\operatorname{index}(D)=\operatorname{Tr}\!\left[\Gamma_*
\left(I-\frac a2D\right)\right],
\]
again with the normalization and conventions fixed.

These formulas specify a possible interface, not a result for Q6. The actual work would require: (i) a gap proof for the chosen Wilson kernel; (ii) a locality bound uniform in refinement; (iii) gauge admissibility and covariance; (iv) exact finite index checks on controlled backgrounds; (v) a continuum index/anomaly theorem. A finite trace or a successful small-lattice test is not by itself an anomaly derivation.

**Status:** [OPEN] for the present Q6 programme. No Ginsparg–Wilson operator, overlap locality theorem, index theorem or anomaly matching is claimed by T014–T020.

## 8. Typed bridge register

| From | To | Relation | Status | Missing obligation |
|---|---|---|---|---|
| Q6 base graph | T015 Clifford forward operator | definition / finite spectrum | PROVED | no continuum momentum |
| Q6 base graph | T017 cyclic refinement | candidate refinement family | PROVED as defined | no canonical geometric refinement map from all RGS data |
| T017 naive symbol | Wilson symbol | operator modification | PROVED | chirality is broken at finite spacing |
| T017 | T019 | same cyclic family; free resolvent limit | PROVED | no norm-resolvent claim |
| T014 | gauge-covariant Wilson shifts | operator specialization | PROVED under fixed link conventions | distinguish base graph from refined lattice |
| gauge-covariant Wilson operator | T020 | fixed smooth background limit | PROVED | no gauge-field integration |
| six-dimensional Euclidean spinor | \(3+1\) Lorentzian spinor | proposed reduction | OPEN | geometric split, time leg, internal constraint, convergence |
| Wilson kernel | overlap/Ginsparg–Wilson operator | proposed regulator extension | OPEN | gap, locality, admissibility, index |
| discrete index | continuum chiral anomaly | proposed limit | OPEN | uniform refinement and anomaly matching |

## 9. Required next computational/theorem gates

1. Reproduce T015–T020 from a clean checkout and record exact commit/workflow provenance.
2. The algebraic (4+2) Clifford-module factorization now has a dedicated exact SymPy audit over (mathbb Q(i)): 64 exact checks cover the (mathrm{Cl}_4) and (mathrm{Cl}_6) anticommutators, Hermiticity, chirality, and the two rank-four chiral projectors. Reproduce with `python audits/q6_clifford_4plus2_exact.py`; regression tests are in `tests/test_q6_clifford_4plus2_exact.py`. This verifies the algebraic representation only, not geometric (A_5)-invariance.
3. The exact T121-induced (A_5) orbit–stabilizer calculation is now implemented: all 15 coordinate two-axis subsets form one orbit, with stabilizer (V_4) of order 4. The proposed (4+2) split is therefore not (A_5)-invariant; T121's inequivalent (3+3) decomposition is the symmetry-adapted Euclidean split. The Lorentzian/time reduction remains open.
4. Define the reduced operator before computing its spectrum; compare projected and unprojected resolvents on manufactured smooth sections.
5. For overlap/Ginsparg–Wilson, first prove or numerically explore a kernel gap only on explicitly declared finite backgrounds; keep numerical evidence separate from a uniform theorem.
6. Keep the 64-state base graph, the \(Q_{6,n}^{\rm cyc}\) refinement, and any future \(3+1\) reduced family under distinct names and distinct provenance records.

## 10. Source records

- T014 — theorems/T014-q6-graph-dirac-gauge-covariance.md
- T015 — theorems/T015-q6-clifford-free-spectrum.md
- T016 — theorems/T016-nielsen-ninomiya-q6-audit.md
- T017 — theorems/T017-q6-dirac-refinement.md
- T019 — theorems/T019-q6-free-strong-resolvent.md
- T020 — theorems/T020-gauge-covariant-q6-strong-resolvent.md
- T121 — theorems/T121-icosahedral-a5-action-on-q6-clifford-module.md (exact golden (3+3') decomposition)
- T147 — theorems/T147-spinorial-rgs-q6-spin6-dirac-antitwin.md (Euclidean Spin(6) module and (3+3) restriction)
- Exact algebraic Clifford (4+2) audit — audits/q6_clifford_4plus2_exact.py; tests/test_q6_clifford_4plus2_exact.py
- Exact (A_5) (4+2) split stabilizer audit — audits/q6_a5_four_plus_two_stabilizer.py; tests/test_q6_a5_four_plus_two_stabilizer.py
- Compatibility matrix — open-problems/Q6-T012-T017-COMPATIBILITY-MATRIX.md
- Gauge-covariant Wilson construction — open-problems/Q6-GAUGE-COVARIANT-WILSON-OPERATOR.md
- Programme-wide geometric spine — docs/T161_PROGRAMME_WIDE_INTEGRATION_MAP_2026-11-27.md
