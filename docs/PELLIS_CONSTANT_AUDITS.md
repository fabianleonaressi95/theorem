# Pellis constant audits

Reproducible, dependency-free numerical checks for two source-level claims:

- **GSR (Pellis 2025), §§10–11, equations (112)–(131):** under the declared diagonal spectrum \(\lambda_n=\varphi^{-n}\) and normalized modal state, the expectation is a convex combination of eigenvalues. The test reports its spectral bound and the minimum independent global scale required to reach the claimed inverse fine-structure constant. It does not assume that a missing prefactor is impossible; it makes the prefactor explicit.
- **Unity Formulas (Pellis 2023), §7, equations (43)–(46):** checks the Planck-length identity after substituting definitions, then separately evaluates the proposed cell count \(N_{cells}=a_0/(2e l_{Pl})\) against the exact SI Avogadro constant. It distinguishes the identity from the additional micro-lattice postulate.

## Run

```bash
python audits/pellis_constant_audits.py --json
python -m unittest tests.test_pellis_constant_audits -v
```

No third-party package is required.

## Interpretation safeguards

- The GSR test is conditional on the spectrum \(\varphi^{-n}\), its indexing, and the absence of an additional prefactor. A different operator definition must be entered explicitly and audited separately.
- A normalized expectation of a self-adjoint diagonal operator lies in the convex hull of its spectrum. It cannot exceed the largest eigenvalue.
- Unity Eq. (43) is an algebraic identity once \(\alpha_G=Gm_e^2/(\hbar c)\), \(l_{Pl}=\sqrt{\hbar G/c^3}\), and \(a_0=\hbar/(\alpha m_ec)\) are substituted.
- The cell-count equation \(N_{cells}=a_0/(2e l_{Pl})\) is a separate geometric postulate. Eq. (44) follows algebraically when this definition is inserted. Comparison with measured \(N_A\) is therefore the actual empirical check.
- The reported uncertainty diagnostic propagates only the quoted relative uncertainty of \(G\) to \(N_{cells}\); it is not a full correlated CODATA uncertainty analysis.
- Passing tests certify code-level identities and declared assumptions only. They do not validate GSR, the micro-lattice, or a physical unification.

## Primary sources

- Pellis (2025), *Fine-Structure Constant via the Golden Spheres Resonance*, DOI [10.2139/ssrn.5473588](https://doi.org/10.2139/ssrn.5473588), especially §§10–11.
- Pellis (2023), *Unity Formulas for the Coupling Constants and the Dimensionless Physical Constants*, DOI [10.4236/jhepgc.2023.91021](https://doi.org/10.4236/jhepgc.2023.91021), especially §7, equations (43)–(46).
