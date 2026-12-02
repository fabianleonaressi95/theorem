# WP2/WP3 prototype: finite-cycle spectral negative control

**Status:** NUMERICALLY TESTABLE TOY MODEL; not a QCD derivation.  
**Date:** 2026-12-02

## Construction

Take an equally spaced periodic graph with (n\geq3) vertices and circumference (a>0). Its scalar Laplacian is

\[
L_a=\left(\frac{n}{a}\right)^2 B B^T,
\]

where (B) is the oriented vertex-edge incidence matrix. The spectrum is

\[
\lambda_k(a)=\frac{n^2}{a^2}4\sin^2\left(\frac{\pi k}{n}\right),
\quad k=0,\ldots,n-1.
\]

There is exactly one constant zero mode. The matrix-tree identity gives

\[
\operatorname{pdet}L_a=n^2\left(\frac{n}{a}\right)^{2(n-1)}.
\]

For a dimensionless real-scalar one-loop proxy

\[
\Gamma_n(a;\mu)=\frac12\sum_{k=1}^{n-1}
\log\frac{\lambda_k(a)}{\mu^2},
\]

the subtraction at two scale factors is exact:

\[
\boxed{\Delta\Gamma_n=-(n-1)\log(a_1/a_0)}
\]

where (a_0) is the initial and (a_1) the final circumference.

With (H_{\log}=\Delta\log a/\Delta t),

\[
\frac{\Delta\Gamma_n}{\Delta t}=-(n-1)H_{\log}.
\]

## What this establishes

- The constant mode must be removed before taking the determinant.
- The scale-factor dependence and its coefficient are exactly computable.
- A time derivative of a static spectral determinant can be proportional to a logarithmic Hubble rate in this toy model.
- The coefficient grows with (n-1). It is therefore not a finite continuum observable without a specified normalization, subtraction and renormalization prescription.
- (Delta\Gamma/\Delta t) is a rate of a dimensionless effective-action proxy, not a four-dimensional energy density. It has no factor with dimensions (Lambda_{\rm QCD}^3).

## Negative-control conclusion

This toy model **does not derive** \(\rho_{\rm DE}\propto H\Lambda_{\rm QCD}^3\). Instead it demonstrates why the naive argument “a spectral determinant changes with the scale factor, therefore its time derivative is dark energy” is insufficient. A real derivation requires at least:

1. a four-dimensional covariant field operator and a specified field content;
2. a physical measure and spacetime-volume normalization;
3. a regulator and renormalization prescription;
4. a conserved effective stress tensor obtained by metric variation;
5. a controlled continuum/refinement limit;
6. for the QCD claim, gauge fields, topological sectors and a justified relation to QCD vacuum response.

## Reproducibility

Run:

```bash
pytest -q tests/test_qcd_de_spectral_toy.py
python scripts/run_qcd_de_spectral_toy.py
```

The tests cover the zero mode, positive spectrum, exact pseudodeterminant scaling, cancellation of the arbitrary reference scale in the difference, logarithmic Hubble-rate identity, heat-trace limits and invalid inputs.

**Epistemic label:** OPEN / NEGATIVE CONTROL. The exact finite-graph identities are mathematical results for this toy complex only.
