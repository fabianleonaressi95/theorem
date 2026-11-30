# RGS action-derived strains and Q6 large-N convergence

**Status:** finite-dimensional numerical research audits. The new strain modes
are derived from an explicitly declared candidate extension of the RGS
coframe metric action. They are **not** claimed to follow from the current A13
action. The large-N sequence is a fixed-geometry benchmark, not a theorem.

## 1. What the current A13 action does not yet derive

The existing `q6_mqm_metric_reference.py` audit records that the implemented
A13 fermionic symbol uses normalized coframes and its bosonic graph Laplacian
is unweighted. It therefore does not derive the scalar edge conductance
`ell_rms / ell_e`. The previous Berry cycle used two Cartesian strain
generators as a declared probe; those directions were not variational modes.

This follow-up preserves that evidence boundary rather than retroactively
calling the old cycle action-derived.

## 2. Explicit candidate coframe metric action

For each canonical Q6 edge e=(u,v), define the raw RGS/PSU coframe

```
C_e = (X_v - X_u, ||X_v|| - ||X_u||) in R^4.
```

Let S be a symmetric 4x4 matrix and F(S)=exp(S). The candidate scalar metric
action is

```
E_edge(S) = 0.5 * sum_e [ log( ||F(S) C_e|| / ||C_e|| ) ]^2.
```

It is zero and stationary at S=0. In a Frobenius-orthonormal basis E_a,
a=1,...,10, of Sym(4), its exact Hessian is

```
Q[e,a] = (C_e^T E_a C_e) / (C_e^T C_e)
H = Q^T Q.
```

Thus the ten principal strain generators are the eigenmodes of this
finite-seed Hessian. The implementation canonicalizes each eigenvector sign.
The Hessian is positive definite for the current seed (rank ten). Its
ascending eigenvalues are approximately 4.090726, 4.291440 (double), 4.903022,
9.692206, 13.541513 (double), 37.572379, 38.404812, and 61.670948. The cycle
uses modes 0 and 3, avoiding an arbitrary basis vector from the repeated
eigenvalue at indices 1 and 2.

The closed Berry probe is built from the first and fourth Hessian modes:

```
S(theta) = amplitude * (cos(theta) * S_0 + sin(theta) * S_3)
F(theta) = exp(S(theta))
w_e(theta) = ell_rms(theta) / ||F(theta) C_e||
H_Q6(theta) = B diag(w_e(theta)) B^T
```

The code reports a Wilson sign holonomy only when the selected eigenline
remains spectrally isolated and neighboring overlaps pass tolerance. No pi
phase is assumed or guaranteed.

For the current Hessian-mode pair (0,3), band index 8, amplitude 0.04 and
240 samples, the overlap guard rejects the loop: the minimum neighboring
overlap is 8.00806e-12, below the 1e-4 threshold. Therefore **no excited-band
Berry phase is assigned** to this action-derived cycle. The ground-state
control (band 0) passes with trivial holonomy. This is an informative
resolution failure, not a zero-phase result; identifying a stable excited
eigenline requires a different mode pair, a revised loop, or a gap-aware
subspace/Wilson treatment.

**Interpretation boundary:** this is a well-defined variational extension
candidate on the archived RGS coframes. It is not the current A13 action.
A physical derivation requires adding this scalar metric sector (or another
specified metric term) to the action and deriving its coefficient and
coupling from the full model.

## 3. Fixed-geometry large-N sequence

The new `q6_manybody_large_n.py` uses the full 64-site Q6 graph and exact
bosonic occupation spaces

```
dim(H_N) = binomial(N + 63, 63).
```

It implements

```
H_N = dGamma(h) + [U/(N-1)] * 0.5 * sum_v n_v(n_v-1)
h = B B^T
```

and compares the exact normalized one-body density matrix gamma_N/N
against the Hartree projector |phi><phi|, where

```
i d(phi)/dt = [h + U diag(|phi|^2)] phi.
```

The product initial state is represented exactly in the occupation basis.
The first reproducible sweep uses N=2,3 (dimensions 2,080 and 45,760);
larger N is supported by the same API but memory cost grows combinatorially.

Geometry is intentionally fixed in this first convergence experiment.
Only after the many-body closure is characterized should the normalized
one-body density be coupled back to the 192 edge variables. This separation
avoids confusing a many-body limit with a nonlinear geometry-feedback effect.

Reference interacting run from GitHub Actions (U=0.5, final time 0.1,
five output times, hbar=1):

| N | Fock dimension | max ||gamma_N/N - |phi><phi|||_F | max norm drift |
|---:|---:|---:|---:|
| 2 | 2,080 | 4.79392e-6 | 4.44e-16 |
| 3 | 45,760 | 2.39701e-6 | 5.55e-16 |

The error decreases between these two tested particle numbers for this
initial state and time window. This is a finite-N observation only; two
values do not establish an asymptotic rate or a mean-field theorem.

## 4. Validation and classification

Run:

```bash
python -m pytest -q tests/test_q6_rgs_action_strain.py tests/test_q6_manybody_large_n.py
```

| Result | Classification |
|---|---|
| Hessian formula H=Q^T Q | Exact finite-dimensional derivation for the declared candidate action |
| Ten positive strain eigenvalues | Seed-specific numerical verification |
| Berry holonomy on Hessian modes | Numerical result only if gap/overlap guards pass |
| Exact N-body Fock evolution | Exact finite-dimensional model definition; numerical time evolution |
| N=2,3 versus Hartree | Finite-N numerical comparison |
| N -> infinity convergence theorem | Open |
| Derivation from current A13 action | Not established; requires an action extension |
| Coupled many-body/geometry large-N limit | Open |

No existing theorem status is upgraded.
