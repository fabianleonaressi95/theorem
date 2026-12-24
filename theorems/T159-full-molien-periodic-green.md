# T159 — Full period-60 Molien quasipolynomials and the T157 Green-weighted profile

**Classification:** exact rational-function identity, exact eventual quasipolynomial theorem, and exact finite spectral weighting.  
**Dependencies:** [T032 — Exact 2I Molien covariants](T032-2i-irrep-molien-projectors.md) (`src/t032_2i_molien.py`, nine Molien covariant numerators); [T034 — Exact 2I character table](T034-exact-2i-character-table.md) (the 2I character data); [T144 — 2I Molien cumulative Hilbert odd-degree correspondence](T144-2i-molien-cumulative-hilbert-odd-degree-correspondence.md) (trivial-isotypic cumulative count); [T157 — Exact 2I-isotypic 600-cell spectrum](T157-2i-cayley-600cell-exact-spectrum.md) (exact 600-cell Laplacian spectrum and Green trace).  
**Relation to T158:** T159 independently reconstructs the T157 Green trace from the leading Molien coefficients and extends the comparison to all residue classes. It does not require T158 to have been merged.

## 1. Exact input: all nine Molien covariant series

For each irreducible representation ρ, let b(m,ρ) be its multiplicity in Sym^m(C²), and define the cumulative count Bρ(m) = Σ[k=0..m] b(k,ρ).

The T032 numerator data give the exact generating functions

    Σ[m>=0] b(m,ρ)t^m = Nρ(t)/((1-t^12)(1-t^20))
    Σ[m>=0] Bρ(m)t^m = Nρ(t)/((1-t)(1-t^12)(1-t^20)).       (1)

Repeated exponents in the following support list mean a numerator coefficient of 2.

| ρ | dρ | Exponents of Nρ(t) |
|---|---:|---|
| 1 | 1 | 0, 30 |
| 2 | 2 | 1, 11, 19, 29 |
| 2' | 2 | 7, 13, 17, 23 |
| 3 | 3 | 2, 10, 12, 18, 20, 28 |
| 3' | 3 | 6, 10, 14, 16, 20, 24 |
| 4 | 4 | 6, 8, 12, 14, 16, 18, 22, 24 |
| 4' | 4 | 3, 9, 11, 13, 17, 19, 21, 27 |
| 5 | 5 | 4, 8, 10, 12, 14, 16, 18, 20, 22, 26 |
| 6 | 6 | 5, 7, 9, 11, 13, 15, 15, 17, 19, 21, 23, 25 |

Each numerator has Nρ(1)=2dρ. The exact degreewise reconstruction is

    Σ[ρ] dρ b(m,ρ) = m+1.                                  (2)

The audit checks (2) coefficientwise through its full test range. The rational-function identity (1), rather than a finite numerical range, is the exact input.

## 2. Why the eventual period is 60

Set Fρ(t)=Nρ(t)/((1-t)(1-t^12)(1-t^20)). Since

    (1-t^60)^3 / ((1-t)(1-t^12)(1-t^20))
      = (1+t+...+t^59)
        (1+t^12+t^24+t^36+t^48)
        (1+t^20+t^40),                                      (3)

the quotient is a polynomial of degree 59+48+40=147. Since deg Nρ ≤ 30, (1-t^60)^3 Fρ(t) is a polynomial of degree at most 177. Coefficient extraction gives the exact third finite-difference recurrence

    Bρ(m) - 3Bρ(m-60) + 3Bρ(m-120) - Bρ(m-180) = 0
    for every m >= 178.                                     (4)

Consequently, for each residue 0 <= r < 60, Bρ(60q+r) is a quadratic polynomial in q for every q >= 2:

    Bρ(60q+r) = Aρ,r q² + Cρ,r q + Dρ,r.                     (5)

The exact audit reconstructs all 9×60 triples and checks (4), as well as (5) for 2 <= q <= 12. The recurrence (4) proves (5) for all q >= 2; the finite range check is an independent implementation check, not the proof.

The quadratic coefficient is residue-independent:

    Aρ,r = 15 dρ.                                             (6)

Since m=60q+r, this is exactly the leading coefficient dρ/240 in m, in agreement with T158.

## 3. T157 Green weighting of the complete quasipolynomials

For every nontrivial sector, use the exact T157 Laplacian eigenvalue λρ and define

    Tρ = 240 dρ / λρ.                                         (7)

The weighted cumulative profile is

    W(m) = Σ[ρ != 1] Tρ Bρ(m).                                (8)

For m=60q+r, q>=2, it has the exact form

    W(60q+r) = A q² + C_r q + D_r,                             (9)

where the complete residue-dependent coefficients C_r,D_r are emitted by the companion audit as `green_weighted_profile`. All arithmetic is exact in Q(√5).

The quadratic coefficient is independent of r:

    A = Σ[ρ != 1] Tρ (15 dρ)
      = 3600 Σ[ρ != 1] dρ²/λρ
      = 3600 tr(L⁺)
      = 296080/7.                                             (10)

Thus the full quasipolynomial extension retains the T157 Green trace in its universal quadratic coefficient. The linear and constant terms are nontrivial period-60 corrections in Q(√5).

## 4. What the periodic terms do — and do not — establish

**Established exactly:**
1. All nine covariant multiplicity series have the common denominator and numerator data in (1).
2. Their cumulative counts are eventual period-60 quadratic quasipolynomials, with the exact third-difference recurrence (4).
3. Their leading coefficients are dρ/240.
4. Applying the T157 transfer weights to the complete family gives a period-60 profile whose quadratic coefficient is exactly 3600 tr(L⁺).

**Not established:**
- The residue-dependent linear and constant terms are not Green-kernel values.
- No canonical map from degree m or residue r to a vertex, shell, or graph distance in the 600-cell has been constructed.
- No identity between the full Molien quasipolynomial and a graph Green function is claimed.
- The 1/2 in the comparison polynomial f(m)=m²/240+m/120+1/2 is not explained by this result.

The new conclusion is precise: the Molien-to-Green transform extends from the leading coefficient to a full period-60 family, and the Green trace remains exactly its common quadratic coefficient after rescaling from m to q=floor(m/60).

## 5. Reproducibility

Run:

    python audits/t159_full_molien_periodic_green.py

The standard-library audit:
- reads the nine numerator supports transcribed from T032;
- counts all cumulative coefficients with integer arithmetic;
- checks Σρ dρ b(m,ρ)=m+1;
- certifies the degree-177 third-difference recurrence and verifies it coefficientwise;
- reconstructs all 540 residue-polynomial triples;
- applies the T157 transfer weights in exact Q(√5);
- checks the universal weighted quadratic coefficient 296080/7.

**Acceptance criterion:** `status: PASS`, period 60, exact third-difference recurrence threshold m>=178, and weighted quadratic coefficient 296080/7.
