# T017 Integration Status and Q6_n Definition Conflict

**Date:** 2026-11-05
**Status:** IN PROGRESS - Critical definition conflict identified

## 1. Q6_n Definition Conflict

### Two Constructions Identified

**T017 (Claude's construction):**
\[
Q_{6,n} = (\mathbb{Z}/2^{n+1}\mathbb{Z})^6
\]
- N_n = 2^{n+1}, lattice spacing a_n = L/N_n
- n=0: (Z/2)^6 with doubled edges (multigraph)
- Simple underlying graph: Q6 hypercube (64 vertices)
- Each level is a finite torus T^6, not an infinite lattice

**PR #13 (alternative construction):**
\[
Q_{6,n} = (C_{2n})^{\square 6}
\]
- C_{2n} is the cycle graph of length 2n
- Cartesian product of 6 cycle graphs
- Different refinement structure

### Key Differences

| Aspect | T017 | PR #13 |
|--------|------|--------|
| Base group | Z/2^{n+1} | C_{2n} |
| Topology | Torus T^6 | Product of cycles |
| Refinement map | R_n: f(y) = f(floor(y/2)) | Not specified |
| n=0 limit | (Z/2)^6 with doubled edges | C_0 (single vertex?) |
| Dimensionality | N_n^6 vertices | (2n)^6 vertices |

### Compatibility Analysis

**Not equivalent as refinement systems:**
- T017: Powers of 2 (2, 4, 8, 16, ...) in each dimension
- PR #13: Even numbers (2, 4, 6, 8, ...) in each dimension
- Different sequences of lattice sizes

**Conclusion:** These are distinct mathematical constructions. Both must be preserved with explicit documentation of their differences.

### Action Required

1. **Keep both constructions** - do not unify artificially
2. **Rename PR #13 construction** to avoid confusion (e.g., "cycle_product_n")
3. **Document mapping** between T017's Q6_n and the Q6 used in T012/T013
4. **Clarify** which construction T012/T013 actually use

## 2. T017 Integration Status

### Files Copied to theroem

✓ src/theorem_engine/q6_dirac/ (lattice.py, gamma.py, operators.py, analysis.py, __init__.py)
✓ src/theorem_engine/__init__.py
✓ theorems/T017-q6-dirac-refinement.md
✓ open-problems/T017-open-questions.md
✓ reports/t017_q6_dirac.json
✓ tests/test_t017.py (created tests/)
✓ scripts/t017_report.py (created scripts/)

### Test Status

- Tests exist but require scipy (not in current theroem requirements.txt)
- Need to add scipy to dependencies or run tests separately
- 14 tests total (as stated in T017 documentation)

### Missing Components

- T016 (Nielsen-Ninomiya) - NOT FOUND in theroem
- Bibliography verification for:
  - Kogut–Susskind (staggered)
  - Drell–Weinstein–Yankielowicz (SLAC)
  - Shamir (domain wall)
  - Hernández–Jansen–Lüscher (overlap locality)

## 3. Epistemic Status from T017

### PROVED
- Isometry of refinement R_n
- Clifford algebra relations
- Γ-hermiticity of Wilson/overlap
- Naive kernel (512 zero modes)
- Wilson kernel (8 zero modes, doublers at 2r|η|/a)
- Chiral balance 32+32 for naive
- Fixed-momentum convergence (free field, naive/Wilson)
- Ginsparg–Wilson relation for overlap

### VERIFIED_NUMERICALLY
- Overlap/SLAC/domain wall kernels
- Overlap locality in d=2 (slope -0.86)
- GW residual ≤ 3×10⁻¹⁵
- Physical branch convergence rates

### CANDIDATE
- Overlap free field limit → single chirality on Q6_n

### OPEN
- Gauge field interactions
- Uniform locality in d=6
- Mosco convergence of quadratic forms
- Topological index with nontrivial gauge
- Domain wall primary source verification
- 6D→4D→3D reduction relationship

### HYPOTHESIS
- T017's Q6_n family matches T012/T013's Q6

## 4. Nielsen-Ninomiya Summary (from T017)

**No construction studied is a counterexample to NN:**

| Operator | Finite range | Exact chiral Γ | Continuous symbol | Single species | NN status |
|----------|--------------|-----------------|------------------|----------------|-----------|
| Naive | Yes | Yes | Yes | No (64) | Consistent |
| Wilson | Yes | No | Yes | Yes | Chiral hypothesis violated |
| Staggered | Yes | U(1)_ε only | Yes | No (8 tastes) | Consistent |
| Overlap | No (exponential) | GW (not {Γ,D}=0) | Yes | Yes | Chiral modified, nonlocal |
| Domain wall | Yes (5D) | Approx e^{-cLs} | Yes | Yes | 5D, Ls finite |
| SLAC | No (~1/x) | Yes | No (discontinuous at ±π) | Odd N only | Locality violated |

**Key finding:** A finite graph cannot contradict NN, which concerns the topology of a continuous Brillouin zone.

## 5. Next Steps

1. **Create T016** - Nielsen-Ninomiya theorem with exact hypotheses
2. **Resolve Q6_n naming** - distinct names for the two constructions
3. **Add scipy** to theroem requirements.txt for T017 tests
4. **Verify bibliography** - check primary sources for staggered/SLAC/DW/overlap
5. **Update T017** - clarify relationship to T012/T013 Q6
6. **Integrate with Second Mission** - add to mathematical claims registry

## 6. Dependency Graph (Partial)

```
T016 (Nielsen-Ninomiya)
  ↓ [hypotheses]
T017 (Q6-Dirac refinement)
  ↓ [construction]
T012 (SU(3) baryons) ← Q6 definition unclear
T013 (Gauge-invariant operators) ← Q6 definition unclear
T014 (Dirac gauge covariance)
T015 (Clifford spectrum)
```

**Critical issue:** The Q6 used in T012/T013 is not precisely defined. Must resolve before integration is complete.
