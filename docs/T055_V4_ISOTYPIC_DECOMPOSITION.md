# T055 — V4 isotypic decomposition of the 188D RGS tangent representation

**Status:** numerical verification of a finite-dimensional representation and operator restrictions.  
**Scope:** the (V_4\cong C_2\times C_2) action already reconstructed by the Q6–C60 V4 audit.  
**Not claimed:** a new physical law, a full (O_h)/(T_h) symmetry, or a Q6–C60 spectral equivalence.

## 1. Representation decomposition

Let (U:V_4\to O(188)) be the induced action on the archived tangent coordinates, with ordered elements (e,a,b,c=ab). The four real irreducible characters are indexed by ((s,t)\in\{\pm1\}^2). Their orthogonal projectors are

\[
P_{s,t}=\frac14\left(I+sU(a)+tU(b)+stU(c)\right).
\]

The archived action has character

\[
\left(\operatorname{tr}U(e),\operatorname{tr}U(a),
\operatorname{tr}U(b),\operatorname{tr}U(c)\right)
=(188,0,0,0).
\]

Hence each of the four characters occurs with multiplicity (188/4=47). The 188D representation is therefore the regular representation of (V_4), repeated 47 times. This statement concerns the representation only.

## 2. Operator audit

The four projectors give an orthogonal decomposition
\[
\mathbb R^{188}=\bigoplus_{s,t=\pm1}\operatorname{ran}P_{s,t},
\qquad \dim\operatorname{ran}P_{s,t}=47.
\]

The direct matrix audit gives:

| Operator | V4 covariance | Relative off-sector norm |
|---|---:|---:|
| (R_{\rm geo,tangent}) | all 4 elements | (1.177\times10^{-15}) |
| (K_0) | identity only | (0.6028554) |
| (P_G) | identity only | (0.7016122) |
| (T_{\rm transport}) | identity only | (0.8196398) |

For clarity, the identity element always satisfies (U(e)^TMU(e)=M); it is not evidence of a nontrivial symmetry. The nonidentity covariance residuals are approximately:

| Operator | (a) | (b) | (c) |
|---|---:|---:|---:|
| (K_0) | 0.9841596 | 0.9794510 | 0.9897388 |
| (P_G) | 1.1331201 | 1.1509354 | 1.1530236 |
| (T_{\rm transport}) | 1.3618898 | 1.3555202 | 1.2970339 |

In contrast, (R_{\rm geo,tangent}) has relative covariance residuals at numerical roundoff (at most (2.615\times10^{-15})). Its four isotypic blocks have dimensions 47 each and eigenvalue sign counts ((24,23)) in three sectors and ((23,24)) in the remaining sector, where each pair is (positive, negative).

## 3. Interpretation and limits

1. The 188D tangent representation admits an exact finite-group isotypic decomposition to numerical precision.
2. (R_{\rm geo,tangent}) respects that decomposition and is block diagonal to numerical precision.
3. (K_0), (P_G), and (T_{\rm transport}) do not respect it: their cross-sector couplings are substantial.
4. Therefore their spectra must not be described as V4 symmetry-resolved under this action.
5. The 64D Q6/C60 representation intertwiner established by the companion audit does not induce an operator equivalence on the 188D space and does not authorize comparison of C60 and RGS spectra.

## 4. Reproduction

The upstream workflow produces `artifacts/Q6_C60_V4_intertwiner.npz`. Run:

```bash
python scripts/audit_t055_v4_188d_decomposition.py \
  data/RGS_PSU_all_matrices.npz \
  --v4 artifacts/Q6_C60_V4_intertwiner.npz \
  --out audits/T055_V4_188D_decomposition.json
```

The audit checks the group relations and orthogonality, constructs all four projectors, verifies their ranks, builds an orthogonal isotypic basis, and tests covariance and off-sector coupling for each archived operator independently.

## 5. Epistemic classification

- **Representation decomposition:** numerically verified from the archived matrices.
- **Covariance of (R_{\rm geo,tangent}):** numerically verified.
- **Non-covariance of (K_0,P_G,T_{\rm transport}):** numerically verified.
- **Physical interpretation / continuum limit:** open; not established by this finite-dimensional audit.
