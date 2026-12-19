# Q6 antipodal response operator and preparation-selection rule

**Scope:** exact first-derivative formulation plus numerical spectral audit for the finite-dimensional Q6 magnetic-adjacency toy model. This does not derive a physical PSU or QAT mechanism.

## 1. Linear-response operator

Let
[
H(\varepsilon)=H_0+\varepsilon V+O(\varepsilon^2),\qquad
U(\varepsilon,t)=e^{-itH(\varepsilon)},
]
and let (A_{cap}) be the diagonal observable with values +1 on (W_+), -1 on (W_-), and 0 elsewhere. Define
[
K_t=\left.\frac{d}{d\varepsilon}
\left(U(\varepsilon,t)^*A_{cap}U(\varepsilon,t)\right)
\right|_{\varepsilon=0}.
]
Then (K_t) is Hermitian and, for every normalized initial state (|\psi\rangle),
[
\chi_\psi(t)=\left.\frac{d}{d\varepsilon}
\langle\psi|U^*A_{cap}U|\psi\rangle\right|_0
=\langle\psi|K_t|\psi\rangle.
]
This is the preparation-selection rule. If (K_t=K_{t,+}-K_{t,-}) is its positive/negative spectral decomposition, then
[
\chi_\psi(t)=
\langle\psi|K_{t,+}|\psi\rangle-
\langle\psi|K_{t,-}|\psi\rangle.
]
The sign is positive precisely when the positive spectral contribution exceeds the negative one. Antipodal symmetry alone does not impose that inequality.

## 2. Antipodal structure

For the listed phase family, (S H(\varepsilon)S^{-1}=H(-\varepsilon)) and (S A_{cap}S^{-1}=-A_{cap}). Differentiating the resulting observable identity at zero gives
[
S K_t S^{-1}=K_t.
]
Thus (K_t) commutes with the antipode. This is an exact algebraic consequence of the covariance identities, not a claim that (K_t) is positive.

## 3. Numerical spectral audit

At (t=0.5), with the baseline transverse phase profile, the Frechet derivative of the matrix exponential gives a 64-by-64 Hermitian response operator. Numerical diagonalization finds 14 positive, 14 negative, and 36 near-zero eigenvalues (threshold (10^{-8})). The operator is indefinite, so a universal positive response is impossible in this toy model.

| Antipodally even preparation | (\langle K_t\rangle) |
|---|---:|
| Uniform on the 14 cap vertices | +0.038593803634 |
| Weighted cap preparation | +0.054885093205 |
| Uniform on all 64 vertices | +0.001470000084 |
| Deterministic random real symmetric preparation | -0.089247763217 |

The audit also reports the separate positive- and negative-spectrum contributions and cross-checks the Frechet derivative against an independent central finite difference.

## 4. Epistemic status

- **EXACT (algebraic):** definition of (K_t), Hermiticity, expectation-value selection rule, and commutation with the antipode, conditional on the stated covariance.
- **NUMERIC:** eigenvalue counts, spectral contributions, and listed expectation values at (t=0.5).
- **REFUTED IN THIS TOY MODEL:** a universal positive sign for all antipodally even preparations.
- **OPEN:** a physical principle that selects a preparation or density matrix; mapping such a principle to PSU sheets; QAT microphysics.

A viable physical proposal must specify the preparation independently of the desired sign and then predict its spectral weighting. Selecting a state after seeing the sign would be circular.

## Reproduction

```bash
pytest -q tests/test_q6_qat_response_operator.py
python scripts/audits/q6_qat_response_operator.py --output q6_qat_response_operator.json
```
