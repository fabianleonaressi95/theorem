# Positive antipodal quadrature feasibility on the fixed 32 Q6 axes

**Status: NUMERIC LP audit.** This is a feasibility test in double precision, not an exact nonexistence theorem.

## 1. Question and normalization

Keep the explicit 64-point map \(\Phi(s)=As/\|As\|\) fixed. Its 64 points form 32 antipodal axes. Choose one representative \(p_j\) from each axis and seek strictly positive axis weights \(w_j\) such that

\[
\int_{S^2} f(\omega)\,d\omega
=
\sum_{j=1}^{32}w_j\,
\frac{f(p_j)+f(-p_j)}{2}
\]

for all spherical harmonics through a prescribed degree. Because the rule is antipodal, all odd harmonics cancel automatically. Exactness through even degree \(2r\) is therefore equivalent to matching the even harmonic moments of degrees \(0,2,\ldots,2r\).

For orthonormal complex spherical harmonics with area measure, the target moment is \(\sqrt{4\pi}\) for \(Y_{00}\) and zero for every other harmonic.

## 2. Numerical LP findings

The script `antipodal_quadrature_feasibility.py` tests the linear system with lower bounds \(w_j\ge10^{-10}\), using SciPy/HiGHS.

| Exactness degree | Moment rank | Positive LP |
|---:|---:|---|
| 0 | 1 | feasible |
| 2 | 6 | feasible |
| 4 | 15 | infeasible |
| 6 | 28 | infeasible |

The degree-2 feasible rule is not claimed to be optimal. The degree-4 and degree-6 solver infeasibility indicates that the current fixed axes do not appear to support a positive antipodal quadrature of those degrees.

A numerical Farkas separator is also computed for degree 4: a vector \(y\) satisfying, up to floating-point tolerance, \(A^Ty\ge0\) and \(b^Ty=-1\). This is a useful candidate obstruction, but without rational reconstruction and exact sign verification it is **not** an exact certificate.

## 3. Consequence for the energy project

This is a negative result for the current sampling geometry: simply assigning positive masses to the existing 32 axes cannot give a degree-4 (hence cannot give a degree-6) exact antipodal spherical quadrature, according to the numerical LP.

It does not rule out:
- a positive degree-2 quadrature on the same axes;
- a redesigned 32-axis or larger antipodal node set;
- weighted graph conductances chosen independently of vertex quadrature masses;
- an energy comparison on a restricted harmonic subspace without exact quadrature.

Quadrature weights and graph conductances solve different problems and must remain separate.

## 4. Next steps

1. Reconstruct the degree-4 numerical Farkas separator over rational coefficients and certify all 32 node inequalities and the negative spherical integral exactly.
2. If exact nonexistence is confirmed, do not spend effort optimizing degree-4/6 positive masses on this fixed node set.
3. Investigate redesigned antipodal nodes or retain the existing nodes only for degree-2 exactness.
4. Independently optimize positive edge conductances for the finite-band Dirichlet form, with rigorous positivity constraints and a clearly stated normalization.

## 5. Epistemic ledger

- **NUMERIC:** LP feasibility at degrees 0, 2, 4, 6; numerical degree-4 Farkas separator.
- **OPEN:** exact rational Farkas certificate; optimal degree-2 weights; weighted conductance optimization; certified generalized energy bounds; continuum/Mosco and Green--Kubo limits.
