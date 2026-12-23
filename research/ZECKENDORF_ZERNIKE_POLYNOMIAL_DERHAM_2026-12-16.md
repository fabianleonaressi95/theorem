# Exact polynomial de Rham complex with stereographic Hodge masses

**Date:** 2026-12-16  
**Status:** EXACT_CERTIFICATE for finite polynomial differential identities, ranks and mass-matrix entries; coefficient-level metric codifferentials, spherical gluing and Q6 transfer remain OPEN.

## 1. A finite subcomplex that really closes

A finite Zernike truncation is not automatically closed under differentiation. The complete Zernike family through degree \(N\) spans the same polynomial space \(P_N\) as monomials of total degree at most \(N\). Choose the nested spaces
[
C^0_N=P_N,\
C^1_N=P_{N-1}\,du\oplus P_{N-1}\,dv,\
C^2_N=P_{N-2}\,du\wedge dv.
]
Then the exterior derivative maps exactly:
[
P_N\xrightarrow{d_0}P_{N-1}^2
\xrightarrow{d_1}P_{N-2},
]
with
[
d_0f=(\partial_u f)du+(\partial_v f)dv,
\qquad
d_1(Pdu+Qdv)=(\partial_u Q-\partial_v P)du\wedge dv.
]
This choice avoids projecting derivatives back into an unrelated truncation.

## 2. Exact chain identity and finite cohomology

The audit builds coefficient matrices over \(\mathbb Q\) and verifies
[
D_1D_0=0.
]
For \(N\ge2\), it also verifies
[
\operatorname{rank}D_0=\dim P_N-1,\qquad
\operatorname{rank}D_1=\dim P_{N-2}.
]
Thus the finite polynomial complex is exact in degrees 1 and 2, with
[
(b_0,b_1,b_2)=(1,0,0).
]
This is the polynomial de Rham complex of a disk-like chart, not the Q6 cellular complex.

For the first nontrivial case \(N=2\), dimensions and ranks are
[
6\xrightarrow{\;D_0\;}6\xrightarrow{\;D_1\;}1,
\qquad (\operatorname{rank}D_0,\operatorname{rank}D_1)=(5,1).
]

## 3. Metric mass matrices

With \(\Omega=2/(1+r^2)\) and spherical area \(dA=\Omega^2du\,dv\), the mass matrices are:

- 0-forms: \(M_0\) with weight \(\Omega^2\), entries in \(\mathbb Q+\mathbb Q\log2\).
- 1-forms: \(M_1\) with componentwise flat weight, because \(g^{-1}\) cancels the area factor.
- 2-forms: \(M_2\) with weight \(\Omega^{-2}=(1+r^2)^2/4\), entries rational.

Angular averages are evaluated exactly; no numerical quadrature is used.

## 4. Metric adjoints: weak form is exact, coefficient solve remains open

For coefficient vectors and mass matrices, the metric adjoint \(D_0^*\) is characterized by
[
M_0D_0^*=D_0^TM_1,
\qquad
M_1D_1^*=D_1^TM_2.
]
The implementation constructs the exact right-hand sides \(D_0^TM_1\) and \(D_1^TM_2\), and checks their dimensions. This is the exact weak-adjoint pairing data.

It deliberately does **not** claim to have solved these systems in the coefficient field: \(M_0\) contains \(\log2\), and its inverse generally has rational functions of \(\log2\), beyond the linear representation \(a+b\log2\) used for its entries. A later exact field/rational-function layer or controlled numerical solve is needed for explicit coefficient matrices.

## 5. What this does not prove

- The finite disk complex is not a full-sphere complex.
- No equatorial parity or two-chart gluing has been imposed.
- No Hodge decomposition or spectral convergence theorem is claimed.
- The cohomology \((1,0,0)\) is that of the polynomial disk chart, not Q6.
- No map to Q6, and no preservation of \(64=1+7+7+49\), has been constructed.

The next step is to solve the metric adjoint systems in a declared coefficient field, then build the three Hodge Laplacian pencils and only afterward impose the two-hemisphere gluing.

## 6. Reproduction

```bash
python3 research/audits/audit_zernike_polynomial_derham.py
python3 -m pytest tests/test_zernike_polynomial_derham.py
```
