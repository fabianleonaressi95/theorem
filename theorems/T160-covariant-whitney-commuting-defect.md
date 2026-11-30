# T160 — Covariant Whitney commuting-defect diagnostic

**Date:** 30 November 2026  
**Classification:** finite-mesh numerical consistency diagnostic; centred finite-difference differentiation of interior parallel-transport factors.  
**Status:** the local covariant Whitney commutator is explicitly evaluated on the 32–90–60 mesh. Its finite-difference estimate is stable across three step sizes. This is not an analytic consistency bound or a spectral-convergence theorem.

## 1. Quantity measured

T158 specifies, on an oriented triangle (T=(i,j,k)), the path transport
\[
Q_{v,T}(x)=F_i^T R(n_x,n_i)R(n_v,n_x)F_v,
\]
where (n_x) is the interior normal map and (i) is the local base vertex. In the base fibre, the transported nodal interpolant is
\[
I_{h,T}^0u(x)=\sum_{v\in T}\lambda_v(x)Q_{v,T}(x)u_v.
\]
For an oriented local edge (a\to b), the covariant edge difference is (c_{ab}=u_b-U_{ab}u_a), stored in the fibre at (b). The path-transported edge interpolant used in T158 is
\[
I_{h,T}^1(D_0^Au)(x)=
\sum_{(a,b)\in\{(i,j),(j,k),(k,i)\}}
Q_{b,T}(x)(u_b-U_{ab}u_a)
(\lambda_a\,d\lambda_b-\lambda_b\,d\lambda_a).
\]
The coefficient-wise commutator is therefore
\[
\boxed{
\mathfrak C_{h,T}u=
d\!\left(\sum_v\lambda_vQ_{v,T}(x)u_v\right)
-I_{h,T}^1(D_0^Au).
}
\]
The derivative is taken in the fixed base-fibre trivialization. In particular,
\[
d(\lambda_vQ_{v,T})=Q_{v,T}\,d\lambda_v+
\lambda_v\,dQ_{v,T};
\]
the (dQ_{v,T}) term is included. Omitting it would reproduce the endpoint-only consistency check that T158 was designed to improve.

Since the expression is linear in nodal values, the audit forms its coefficient matrix (C_{T,v}(x)) and reports the Frobenius pointwise norm
\[
\|C_T(x)\|_F=
\left(\sum_{v\in T}\|C_{T,v}(x)\|^2\right)^{1/2}.
\]
The surface RMS is
\[
\left(
\frac{1}{|S|}
\sum_T\int_T\|C_T(x)\|_F^2\,dA
\right)^{1/2}.
\]

## 2. Numerical differentiation

The normal-map and path-transport factors are differentiated in the two independent barycentric coordinates using centred differences with steps
\[
h=2\times10^{-4},\quad10^{-4},\quad5\times10^{-5}.
\]
The derivatives are converted to ambient tangent gradients using the affine barycentric gradients of each planar triangle. The integral uses a Duffy-transformed tensor Gauss–Legendre rule of order 6.

This is a numerical derivative audit. It does not replace an analytic formula for (dQ_{v,T}), and it does not claim a rigorous truncation-error bound. The close agreement across the three step sizes is evidence that the reported commutator is not a finite-difference artefact at the displayed precision.

## 3. Results

| Quantity | Supergolden (psi_{sg}) | Regular (arphi) |
|---|---:|---:|
| Surface RMS, (h=2\cdot10^{-4}) | 0.375618535509 | 0.160350546366 |
| Surface RMS, (h=10^{-4}) | 0.375618536482 | 0.160350546768 |
| Surface RMS, (h=5\cdot10^{-5}) | 0.375618536725 | 0.160350546868 |
| (L^2) norm, finest step | 0.864531497688 | 0.856513545403 |
| Quadrature-point maximum, finest step | 0.593591693518 | 0.201976773706 |
| Relative change, first halving | (2.59\times10^{-9}) | (2.50\times10^{-9}) |
| Relative change, second halving | (6.48\times10^{-10}) | (6.26\times10^{-10}) |

The supergolden per-triangle RMS ranges from 0.322432071 to 0.466202072. In the regular control, the per-triangle RMS is 0.160350547 to the displayed precision.

The commutator is nonzero in both cases. This demonstrates that the transported nodal and edge Whitney interpolants used in T158 do not satisfy an exact commuting identity on this curved discrete connection. It is not, by itself, evidence of inconsistency under refinement: the scale dependence of this defect must be measured on the nested meshes of T159.

## 4. Interpretation and limits

**Established numerically**
- The derivative of the interior path-transport factors is included.
- The coefficient-wise commutator is evaluated over all 60 triangles.
- The result is stable under three centred-difference steps.
- The supergolden and regular control produce distinct defect magnitudes.

**Still open**
1. Derive (dQ_{v,T}) analytically from the pullback sphere connection, including the derivative of both minimal rotations.
2. Prove a local bound for (|\mathfrak C_{h,T}u|) in terms of mesh size, curvature and suitable Sobolev norms of (u).
3. Repeat the commutator audit on the nested T159 refinements using the *fixed parent normal map*, not a newly fitted or linearly re-normalized field on each fine triangle.
4. Establish whether the defect decays at the order required for a curved-FEEC approximation theorem.
5. Only after these steps, assess spectral convergence and any Q6/RGS chain map. The observed Q6 mismatch remains unchanged.

**Conclusion:** T160 identifies and measures the missing local consistency term in the T158 construction. It supplies a stable finite-mesh diagnostic, not yet the estimate needed to justify a continuum FEEC limit.

## 5. Reproduction

```bash
python scripts/audit_t160_covariant_whitney_commuting_defect.py
python -m unittest tests.test_t160_covariant_whitney_commuting_defect
```

Machine-readable report: `results/json/t160_covariant_whitney_commuting_defect.json`. Workflow: `.github/workflows/t160-covariant-whitney-commuting-defect.yml`.
