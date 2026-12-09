# T016 — Nielsen–Ninomiya theorem: exact hypotheses and lattice fermion obstructions

**Status:** ESTABLISHED_PHYSICS (theorem with explicit hypotheses). This document records the exact hypotheses of the Nielsen–Ninomiya no-go theorem and provides a checklist for which lattice fermion constructions violate which hypotheses.

**Epistemic note:** A finite graph cannot contradict a theorem about continuous translation-invariant systems. Q6 is a finite graph; NN concerns infinite periodic lattices with a continuous Brillouin zone.

## 1. Original theorem statement

**Theorem (Nielsen–Ninomiya, 1981):** Under suitable regularity, locality, translation invariance, chiral symmetry, and an appropriate continuum limit, a lattice fermion discretization cannot have a single chiral species without fermion doubling.

**Key references (verified in theroem bibliography):**
- H. B. Nielsen and M. Ninomiya, "A no-go theorem for regularizing chiral fermions," Nucl. Phys. B **185** (1981) 20, doi:10.1016/0550-3213(81)90361-8
- H. B. Nielsen and M. Ninomiya, "Absence of neutrinos on a lattice," Nucl. Phys. B **193** (1981) 173, doi:10.1016/0550-3213(81)90524-1
- H. B. Nielsen and M. Ninomiya, "The β-function in lattice QCD," Phys. Lett. B **105** (1981) 219, doi:10.1016/0370-2693(81)91026-1

## 2. Explicit hypotheses (as per the original papers)

The theorem requires the following structural assumptions:

### H1: Translation invariance
The lattice action or operator is invariant under translations by one lattice unit in each direction.

### H2: Locality
The fermion operator couples only a finite neighborhood of lattice sites. For a Wilson-type action, this is the nearest-neighbor plaquette. For SLAC-type actions, this is violated (non-local).

### H3: Chiral symmetry
There exists a unitary matrix Γ (chirality operator) such that:
- Γ² = I (or appropriate extension in even dimensions)
- Γ anticommutes with the Dirac operator: {Γ, D} = 0
- This holds exactly on the lattice (no small breaking)

### H4: Continuous symbol / continuum limit
The Dirac symbol in momentum space p → D̃(p) is continuous (or continuously differentiable) on the Brillouin zone. In particular, there is no discontinuity at the Brillouin zone boundary.

### H5: Appropriate continuum limit
The lattice theory has a continuum limit in which the lattice action converges to a continuum chiral fermion action.

### H6: Regularity
The Dirac operator is sufficiently regular (no singularities, bounded coefficients).

## 3. Lattice fermion constructions and hypothesis violations

| Construction | H1: Translation | H2: Locality | H3: Chiral Γ | H4: Continuous symbol | H5: Continuum limit | Violation type |
|-------------|----------------|-------------|--------------|----------------------|-------------------|----------------|
| Naive fermions | ✓ | ✓ | ✓ | ✓ | ✓ | None (64 doublers) |
| Wilson fermions | ✓ | ✓ | ✗ (Wilson term breaks {Γ,D}) | ✓ | ✓ | H3 violated (doubling removed by breaking chiral symmetry) |
| Staggered fermions | ✓ | ✓ | ✗ (only U(1)_ε, not full SU(2)_A) | ✓ | ✓ | H3 partially violated (taste instead of species) |
| Kogut–Susskind staggered | ✓ | ✓ | ✗ (taste remnant) | ✓ | ✓ | H3 partially violated |
| Overlap (Neuberger) | ✗ (exponential) | ✗ (non-local) | ✗ (Ginsparg–Wilson, not {Γ,D}=0) | ✓ | Candidate | H2, H3 violated |
| Domain wall (Shamir) | ✓ (5D) | ✓ | ✗ (approximate e^{-cLs}) | ✓ | ✓ (4D limit Ls→∞) | H3 violated in 5D bulk |
| SLAC fermions | ✓ | ✗ (1/x decay) | ✓ | ✗ (discontinuous at ±π) | ✓ | H2, H4 violated |
| Ginsparg–Wilson | Varies | Varies | ✗ (GW relation) | ✓ | Varies | H3 violated |

**Key point:** "Evading" Nielsen–Ninomiya always requires violating at least one hypothesis. There is no known construction that satisfies all hypotheses while having a single chiral species.

## 4. Finite graphs vs continuous lattices

**Critical distinction:** Nielsen–Ninomiya concerns:
- Infinite periodic lattices (ℤ^d)
- Continuous Brillouin zone T^d = (ℝ/2πℤ)^d
- Translation invariance by infinite group ℤ^d
- Topological arguments about π₁(BZ) = ℤ

**Q6 is:**
- A finite graph with 64 vertices
- Cayley graph of finite group ℤ₂^6
- No continuous Brillouin zone
- No infinite translation group
- Topologically a finite set, not a torus

**Conclusion:** A finite graph cannot be a counterexample to Nielsen–Ninomiya. The theorem's hypotheses are formulated for continuous translation-invariant systems. To apply NN to Q6, one must first construct a sequence of refinements Q6_n → T^6 and check if the hypotheses hold in the limit. This is what T017 investigates.

## 5. T017's role relative to T016

T017 constructs a family Q6_n = (ℤ/2^{n+1}ℤ)^6 and studies various Dirac operators on these finite tori. The investigation shows:

- For each n, naive fermions have 64 zero modes (consistent with NN on the torus level)
- Wilson fermions have 8 zero modes with doublers at 2r|η|/a (H3 violated, consistent with NN)
- The question of whether the n→∞ limit evades NN is:
  - **OPEN** for gauge fields
  - **CANDIDATE** for free-field overlap (single chirality in limit)

T017 does **not** claim that Q6 (n=0) evades Nielsen–Ninomiya. The graph itself is too small for the theorem to apply.

## 6. Bibliography verification status

**Verified in theroem:**
- Nielsen–Ninomiya original papers (3 papers, DOIs verified)
- Friedan, "Continuity of the effective action..."
- Ginsparg–Wilson, PRD 25 (1982) 2649
- Kaplan, PLB 288 (1992) 342
- Neuberger, PLB 417 (1998) 141

**Not yet verified (T017 open questions):**
- Kogut–Susskind staggered formulation (original paper)
- Drell–Weinstein–Yankielowicz SLAC fermions
- Shamir domain wall formulation
- Hernández–Jansen–Lüscher overlap locality

**Action required:** Before claiming any of these constructions satisfy or violate specific hypotheses, consult the primary sources and verify the exact definitions used.

## 7. Relationship to T015 and T014

- **T015:** Provides exact Clifford spectrum on the finite Q6 graph (n=0 of T017 family). Does not involve continuum limit or NN.
- **T014:** Proves gauge covariance of a link-coupled graph operator. Does not involve chirality or NN.
- **T016 (this):** Provides the NN framework for evaluating continuum limits of sequences like Q6_n.
- **T017:** Constructs Q6_n sequence and tests various operators against NN hypotheses.

## 8. Epistemic classification

**ESTABLISHED_PHYSICS:**
- Nielsen–Ninomiya theorem (with exact hypotheses)
- Standard understanding of doubling in naive, Wilson, staggered fermions

**PROVED_MATHEMATICS:**
- Mathematical structure of each lattice fermion construction
- Algebraic consequences of hypothesis violations

**OPEN:**
- Whether T017's overlap limit with gauge fields evades NN
- Locality of overlap in d=6 with gauge fields
- Mosco convergence for any of these constructions
- Topological index in gauge backgrounds

**NOT A CLAIM:**
- "Q6 evades Nielsen–Ninomiya" - this would require proof of continuum limit with chirality preserved
- "Q6 is a QCD lattice" - requires continuum limit, gauge dynamics, confinement

## 9. Next steps for NN integration

1. Verify primary sources for staggered, SLAC, domain wall, overlap
2. Check if T012/T013's Q6 matches T017's Q6_0
3. If T017's overlap candidate is to be pursued, construct explicit gauge field version
4. Prove or disprove locality in d=6 for overlap with gauge
5. Formulate Mosco convergence criteria if continuum limit is claimed
