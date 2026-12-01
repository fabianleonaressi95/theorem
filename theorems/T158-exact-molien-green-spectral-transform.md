# T158 — Exact Molien-to-Green spectral transform for the 600-cell

**Classification:** exact finite-group asymptotic theorem plus exact finite-dimensional spectral identity.  
**Dependencies:** T034 (character table of (2I)); T144 (cumulative Molien counting); T157 (exact 600-cell Laplacian spectrum and Green trace).

## 1. Statement

Let (G=2I), (|G|=120), and let (widehat G) be its nine irreducible complex representations. Write (d_ho=dimho). Let (B_ho(m)) be the cumulative multiplicity of (ho) in the symmetric powers of the defining two-dimensional representation:
[
B_ho(m)=sum_{k=0}^{m}dimoperatorname{Hom}_{G}
igl(ho,operatorname{Sym}^{k}mathbb C^2igr).
]

The leading quadratic coefficient is
[
oxed{a_ho=[m^2]B_ho(m)=rac{d_ho}{2|G|}
=rac{d_ho}{240}.}
	ag{1}
]
Unlike the all-nine-irrep quasipolynomial statement in T144, (1) is an asymptotic coefficient theorem and does not require the periodic constants or linear terms to be identified.

For each nontrivial irreducible sector, let (lambda_ho) be the corresponding T157 Laplacian eigenvalue. Define the spectral transfer weight
[
oxed{T_ho=rac{2|G|,d_ho}{lambda_ho}
=rac{240d_ho}{lambda_ho}.}
	ag{2}
]
Then
[
oxed{
operatorname{tr}L^+
=sum_{ho
emathbf1}a_ho T_ho
=sum_{ho
emathbf1}rac{d_ho^2}{lambda_ho}
=rac{3701}{315}.
}
	ag{3}
]
The trivial representation is omitted because (lambda_{mathbf1}=0) and (L^+) is the inverse only on the orthogonal complement of the constants.

Equation (3) is the precise T158 Molien-to-Green transform: a linear functional on the vector of Molien quadratic coefficients, with weights determined by the exact T157 spectrum.

## 2. Why the coefficient (d_ho/240) is exact

The multiplicity in degree (k) is given by the character projector:
[
b_{k,ho}
=rac1{120}sum_{gin G}
overline{chi_ho(g)},
chi_{operatorname{Sym}^kmathbb C^2}(g).
	ag{4}
]
For (g=1), the symmetric-power character is (k+1), so the identity contribution is
[
rac{d_ho}{120}(k+1).
]
For (g
e1), the eigenvalues of (g) on (mathbb C^2) are (z,z^{-1}), and
[
chi_{operatorname{Sym}^k}(g)
=z^k+z^{k-1}z^{-1}+cdots+z^{-k}
=rac{z^{k+1}-z^{-(k+1)}}{z-z^{-1}}
]
when (z
e z^{-1}). For noncentral (g), this is bounded as (k) varies. For (g=-1), it is ((-1)^k(k+1)); its cumulative sum is (O(m)). Thus every nonidentity class contributes at most (O(m)) to the cumulative count. Summing the identity term gives
[
B_ho(m)
=rac{d_ho}{120}sum_{k=0}^{m}(k+1)+O(m)
=rac{d_ho}{240}m^2+O(m).
]
This proves (1) for every irreducible (ho). It does not prove a specific linear coefficient or periodic constant.

## 3. Exact transform table

The table below uses the exact T157 Laplacian eigenvalues. The transfer weight is (240d_ho/lambda_ho), and the Green contribution is (a_ho T_ho=d_ho^2/lambda_ho).

| (ho) | (d_ho) | (a_ho=d_ho/240) | (lambda_ho) | (T_ho) | (a_ho T_ho) |
|---|---:|---:|---:|---:|---:|
| (mathbf1) | 1 | (1/240) | (0) | — | omitted |
| (mathbf2) | 2 | (1/120) | (9-3sqrt5) | (120+40sqrt5) | (10+ rac{10}{3}sqrt5) |
| (mathbf2') | 2 | (1/120) | (9+3sqrt5) | (120-40sqrt5) | (10- rac{10}{3}sqrt5) |
| (mathbf3) | 3 | (1/80) | (10-2sqrt5) | (90+18sqrt5) | (rac{45}{2}+rac{9}{2}sqrt5) |
| (mathbf3') | 3 | (1/80) | (10+2sqrt5) | (90-18sqrt5) | (rac{45}{2}-rac{9}{2}sqrt5) |
| (mathbf4) | 4 | (1/60) | (15) | (64) | (16/15) |
| (mathbf4') | 4 | (1/60) | (9) | (320/3) | (16/9) |
| (mathbf5) | 5 | (1/48) | (12) | (100) | (25/12) |
| (mathbf6) | 6 | (1/40) | (14) | (720/7) | (18/7) |

Pairing Galois-conjugate sectors cancels the (sqrt5) terms. The exact sum is
[
egin{aligned}
operatorname{tr}L^+
&=20+45+rac{16}{15}+rac{16}{9}
+rac{25}{12}+rac{18}{7}\
&=oxed{rac{3701}{315}}.
end{aligned}
]
Vertex transitivity gives the diagonal:
[
(L^+)_{v,v}=rac1{120}operatorname{tr}L^+
=oxed{rac{3701}{37800}}.
]

## 4. Interpretation and limits

What is established:

1. The (m^2) coefficient of every cumulative (2I)-covariant multiplicity is exactly (d_ho/240).
2. The T157 Laplacian eigenvalue in the same irreducible sector supplies the exact transfer weight (240d_ho/lambda_ho).
3. Their product is exactly the regular-representation Green contribution (d_ho^2/lambda_ho).
4. Summing the nontrivial sectors recovers the exact T157 Green trace.

What is **not** established:

- The full quasipolynomial (B_ho(m)) is not a Green function.
- The periodic and constant terms of the Molien quasipolynomials are not reconstructed by this transform.
- The transform is a finite-dimensional representation-indexed spectral functional, not yet a geometric map from degree (m) to graph position or distance.
- No continuum limit, dynamical law, or physical interpretation is asserted.

In particular, the constant (1/2) in the comparison polynomial (f(m)) is not derived by T158.

## 5. Reproducibility

Run:
```bash
python audits/t158_molien_green_transform.py
```

The standard-library audit uses exact (mathbb Q(sqrt5)) arithmetic and checks all nine dimensions, all nonzero Laplacian eigenvalues, every transfer weight, equality of the transformed and direct Green sums, and the exact diagonal value.

**Acceptance criterion:** the script must return `status: PASS`, `green_trace_from_molien_coefficients: 3701/315`, and `green_diagonal: 3701/37800`.
