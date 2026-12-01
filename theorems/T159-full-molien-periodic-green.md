# T159 — Full period-60 Molien quasipolynomials and the T157 Green-weighted profile

**Classification:** exact rational-function identity, exact eventual quasipolynomial theorem, and exact finite spectral weighting.  
**Dependencies:** T032 (`src/t032_2i_molien.py`, nine Molien covariant numerators); T034 (the (2I) character data); T144 (trivial-isotypic cumulative count); T157 (exact 600-cell Laplacian spectrum and Green trace).  
**Relation to T158:** T159 independently reconstructs the T157 Green trace from the leading Molien coefficients and extends the comparison to all residue classes. It does not require T158 to have been merged.

## 1. Exact input: all nine Molien covariant series

For each irreducible (ho), let (b_{m,ho}) be the multiplicity of (ho) in (operatorname{Sym}^m(mathbb C^2)), and let
[
B_ho(m)=sum_{k=0}^{m}b_{k,ho}.
]
The T032 numerator data give
[
sum_{mge0}b_{m,ho}t^m
=rac{N_ho(t)}{(1-t^{12})(1-t^{20})},
qquad
sum_{mge0}B_ho(m)t^m
=rac{N_ho(t)}{(1-t)(1-t^{12})(1-t^{20})}.
	ag{1}
]
The numerator supports are recorded exactly below; repeated exponents mean a coefficient of 2.

| (ho) | (d_ho) | Exponents of (N_ho(t)) |
|---|---:|---|
| (1) | 1 | 0, 30 |
| (2) | 2 | 1, 11, 19, 29 |
| (2') | 2 | 7, 13, 17, 23 |
| (3) | 3 | 2, 10, 12, 18, 20, 28 |
| (3') | 3 | 6, 10, 14, 16, 20, 24 |
| (4) | 4 | 6, 8, 12, 14, 16, 18, 22, 24 |
| (4') | 4 | 3, 9, 11, 13, 17, 19, 21, 27 |
| (5) | 5 | 4, 8, 10, 12, 14, 16, 18, 20, 22, 26 |
| (6) | 6 | 5, 7, 9, 11, 13, 15, 15, 17, 19, 21, 23, 25 |

Each numerator has (N_ho(1)=2d_ho), and the exact degreewise reconstruction is
[
oxed{sum_{hoinwidehat{2I}}d_ho b_{m,ho}=m+1.}
	ag{2}
]
This is checked coefficientwise by the audit for every degree in its test range. The rational-function identity (1), rather than a finite numerical range, is the underlying exact input.

## 2. Why the eventual period is 60

Set
[
F_ho(t)=rac{N_ho(t)}{(1-t)(1-t^{12})(1-t^{20})}.
]
Since
[
rac{(1-t^{60})^2}{(1-t)(1-t^{12})(1-t^{20})}
=
(1+t+cdots+t^{59})
(1+t^{12}+t^{24}+t^{36}+t^{48})
(1+t^{20}+t^{40}),
	ag{3}
]
the left side is a polynomial of degree (59+48+40=147). Since (deg N_hole30),
[
(1-t^{60})^2F_ho(t)
]
is a polynomial of degree at most (177). Coefficient extraction therefore gives the exact recurrence
[
oxed{B_ho(m)-2B_ho(m-60)+B_ho(m-120)=0
quad(mge178).}
	ag{4}
]
Consequently, for each residue (0le r<60), (B_ho(60q+r)) is a quadratic polynomial in (q) for every (qge2):
[
oxed{B_ho(60q+r)=A_{ho,r}q^2+C_{ho,r}q+D_{ho,r}.}
	ag{5}
]
The exact audit reconstructs all (9	imes60) triples and checks (4), as well as (5) for (2le qle12). The recurrence (4) proves the formula for all (qge2); the finite range check is an independent implementation check, not the proof.

The quadratic coefficient is residue-independent:
[
oxed{A_{ho,r}=15d_ho.}
	ag{6}
]
Since (m=60q+r), this is exactly the leading coefficient (d_ho/240) in (m), in agreement with T158.

## 3. T157 Green weighting of the complete quasipolynomials

For every nontrivial sector, use the exact T157 eigenvalue (lambda_ho) and define
[
T_ho=rac{240d_ho}{lambda_ho}.
	ag{7}
]
The weighted cumulative profile is
[
mathcal W(m)=sum_{ho
emathbf1}T_ho B_ho(m).
	ag{8}
]
For (m=60q+r), (qge2), it has the exact form
[
mathcal W(60q+r)
=mathcal A q^2+mathcal C_r q+mathcal D_r,
	ag{9}
]
where the complete residue-dependent coefficients (mathcal C_r,mathcal D_r) are emitted by the companion audit as `green_weighted_profile`. All arithmetic is exact in (mathbb Q(sqrt5)).

The quadratic coefficient is independent of (r):
[
egin{aligned}
mathcal A
&=sum_{ho
emathbf1}T_ho(15d_ho)\
&=3600sum_{ho
emathbf1}rac{d_ho^2}{lambda_ho}\
&=3600,operatorname{tr}L^+
=oxed{rac{296080}{7}}.
end{aligned}
	ag{10}
]
Thus the full quasipolynomial extension retains the T157 Green trace in its universal quadratic coefficient. The linear and constant terms are nontrivial period-60 corrections in (mathbb Q(sqrt5)).

## 4. What the periodic terms do — and do not — establish

**Established exactly:**
1. All nine covariant multiplicity series have the common denominator and numerator data in (1).
2. Their cumulative counts are eventual period-60 quadratic quasipolynomials, with the exact recurrence (4).
3. Their leading coefficients are (d_ho/240).
4. Applying the T157 transfer weights to the entire nine-sector family gives a period-60 profile whose quadratic coefficient is exactly (3600operatorname{tr}L^+).

**Not established:**
- The residue-dependent linear and constant terms are not Green-kernel values.
- No canonical map from degree (m) or residue (r) to a vertex, shell, or graph distance in the 600-cell has been constructed.
- No identity between the full Molien quasipolynomial and a graph Green function is claimed.
- The (1/2) in the comparison polynomial (f(m)=m^2/240+m/120+1/2) is not explained by this result.

The new conclusion is narrower and precise: the Molien-to-Green transform extends from the leading coefficient to a full period-60 family, and the Green trace remains exactly its common quadratic coefficient after rescaling from (m) to (q=lfloor m/60floor).

## 5. Reproducibility

Run:
```bash
python audits/t159_full_molien_periodic_green.py
```

The standard-library audit:
- reads the nine numerator supports transcribed from T032;
- counts all cumulative coefficients with integer arithmetic;
- checks (sum_ho d_ho b_{m,ho}=m+1);
- certifies the degree-177 recurrence bound and verifies it coefficientwise;
- reconstructs all 540 residue-polynomial triples;
- applies the T157 transfer weights in exact (mathbb Q(sqrt5));
- checks the universal weighted quadratic coefficient (296080/7).

**Acceptance criterion:** `status: PASS`, period 60, exact recurrence threshold (mge178), and weighted quadratic coefficient (296080/7).
