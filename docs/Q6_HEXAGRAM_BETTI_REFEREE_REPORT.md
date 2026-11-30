# Referee verification report — Q6 hexagram–cubical Betti theorem (PR #613)

**Classification:** independent referee audit with exact computation.
**Method:** the cubical chain complex of I^6 was rebuilt from coordinate data (no reuse of repository code), boundary matrices assembled with the convention ∂ = Σ_p (−1)^p (F_p^0 − F_p^1), and ranks/torsion computed exactly.

## Verdicts on the stated claims

| Claim | Verdict |
|---|---|
| 64 vertices, 192 edges, 240 elementary squares | Correct (enumerated) |
| rank ∂₁ = 63 | Correct (exact rank over Q) |
| rank ∂₂ = 129; square boundaries generate all graph cycles | Correct over ℝ; **stronger: they generate the full integer cycle lattice** (see torsion certificate) |
| graph (b₀,b₁) = (1,129) | Correct |
| 2-skeleton (b₀,b₁,b₂) = (1,0,111) | Correct |
| 160 elementary 3-cubes, rank ∂₃ = 111 | Correct (exact rank over Q); justification relies on contractibility of I⁶ and should be made explicit in the proof order |
| I⁶ contractible, positive Betti numbers vanish | Correct |
| Validity over ℝ, ℚ, 𝔽₂ | Correct — verified; moreover H₁ of the 2-skeleton vanishes **over ℤ with no torsion** |
| Binary-weight filtration gives a subcomplex at every threshold | Correct — face vertex sets are subsets of cell vertex sets |

## Exact computation performed

- Chain identities B₁B₂ = 0, B₂B₃ = 0 over ℤ: verified (max |entry| = 0).
- `matrank` over ℚ (PARI/gp): rank ∂₁ = 63, rank ∂₂ = 129, rank ∂₃ = 111.
- Rank mod p for p ∈ {2,3,5,7,11,13,17}: identical ranks → same Betti numbers over 𝔽₂ and other fields.
- **Torsion certificate (new, not claimed in the PR):** with K a ℤ-basis of ker ∂₁ (192×129, `matkerint`), the 240 face boundaries have integral coordinates X in that basis (129×240, zero non-integer entries), and `mathnf(X)` has determinant **1**. Hence im_ℤ ∂₂ = ker_ℤ ∂₁ and H₁(X⁽²⁾;ℤ) = 0 — the homology is torsion-free over ℤ, not merely a field statement.

## Reproduction

```bash
python audits/q6_cubical_betti_exact.py     # modular ranks + Betti data
# then, with PARI/gp and the exported B1/B2 matrices:
gp -q audits/q6_cubical_betti_torsion.gp    # integral torsion certificate
```

## Reservations (presentation-level, not mathematical errors)

1. §2's "commuting coordinate flips" argument for rank ∂₂ = 129 is a sketch. A cleaner proof: attaching cells of dimension ≥ 3 does not change H₁, so H₁(X⁽²⁾) = H₁(I⁶) = 0.
2. §3 writes rank ∂₃ = dim ker ∂₂ = 111; this equality holds *because* H₂(I⁶) = 0 forces im ∂₃ = ker ∂₂. The logic is present but the presentation order is circular-looking.
3. Coefficient independence (ℝ/ℚ/𝔽₂/ℤ) is verified here but not discussed in the theorem card; T137 explicitly warns against transferring 𝔽₂ ranks to ℝ — the new card should state that the ranks were checked independently per coefficient system.
4. The weight filtration selects cells by the *maximum* vertex weight — valid, but worth one explanatory sentence since it is a "top-down" rather than "bottom-up" filtration.

## Distinction checklist (preserved in the PR)

Graph cycles (dim 129) vs square boundaries vs harmonic 1-cochains (zero after filling) vs degree-2 homology classes (111, killed by 3-cells) vs metric/connection curvature channels — all correctly separated; no blockchain security or physical claim is made.
