# Q6 FEEC: full-complex hypercube symmetry audit

## Motivation

The six-mode excess-symmetry diagnostic compressed the signed coordinate
permutation/reflection action to the first six generalized Hodge-1 modes.
Its compressed commutant dimension was 2, but the measured leakage of the
selected six-dimensional spectral subspace was large (roughly 0.60–0.78 for
the tested generators). The compressed matrices therefore do **not** define
a six-dimensional representation of (B_6). The commutant dimension cannot
be used with Schur's lemma to certify two irreducible triplets or scalarity
of an equivariant operator.

The next logically prior question is whether the full cochain complex and
assembled Hodge operator actually carry the expected (B_6) symmetry.

## Audit construction

For the 11 generators (five adjacent coordinate swaps and six coordinate
reflections), construct signed permutation actions (T_0,T_1,T_2) on
vertices, oriented edges, and oriented square faces. Check:

1. chain-map identities (T_1 d_0=d_0 T_0) and (T_2 d_1=d_1 T_1);
2. mass invariance (T_k^T M_k T_k=M_k), for (k=0,1,2);
3. stiffness equivariance (T_1^T A_1 T_1=A_1), where
   [
   A_1=M_1d_0M_0^{-1}d_0^TM_1+d_1^TM_2d_1.
   ]
4. generalized eigenproblem residuals and leakage of the selected low-six
   eigenspace under each generator.
   eigenspace under each generator, using the measured M1 Gram matrix in the
   metric projector; direct A1/M1 commutators and transformed eigenvector
   residuals are recorded independently.

The first three groups of checks are structural prerequisites for a genuine
symmetry of the discrete Hodge problem. The last check is a separate
spectral-subspace diagnostic.

## Interpretation rules

- If chain-map, all three mass-invariance, and stiffness-equivariance
  residuals are at roundoff, the full finite-dimensional FEEC problem is
  (B_6)-equivariant.
- Only if the selected eigenspace is also invariant may its compressed
  matrices be interpreted as a representation and its commutant be used
  representation-theoretically.
- If the full operator is equivariant but the reported low-six subspace is
  not invariant, investigate eigensolver residuals, eigenvalue cluster
  completeness, or an implementation error in the action before interpreting
  the compressed commutant.
- The metric projector must use G=X^T M1 X, namely
  D=G^{-1}X^T M1 T X; assuming G=I without checking it can create a false
  leakage diagnostic. Independently test [A1,T]=0, [M1,T]=0, and the
  generalized residuals of every transformed eigenvector.
- If these direct checks pass, the complete low-six eigenspace must be
  invariant; any contrary leakage value indicates a projector/normalization
  diagnostic error, not a physical symmetry breaking.
- Even a successful finite-level (B_6) audit proves no Mosco,
  norm-resolvent, discrete-compactness, or continuum spectral convergence.

## Reproduction

```bash
python -m pytest -q tests/test_q6_feec_full_symmetry.py
python scripts/audit_q6_feec_full_symmetry.py
```

**Epistemic status:** finite-dimensional structural symmetry audit; continuum
spectral convergence remains OPEN.
