# T158 — Exact Molien-to-Green spectral transform for the 600-cell

**Classification:** exact finite-group asymptotic theorem plus exact finite-dimensional spectral identity.  
**Dependencies:** [T034 — Exact 2I character table](T034-exact-2i-character-table.md); [T144 — 2I Molien cumulative Hilbert odd-degree correspondence](T144-2i-molien-cumulative-hilbert-odd-degree-correspondence.md) (cumulative Molien counting); [T157 — Exact 2I-isotypic 600-cell spectrum](T157-2i-cayley-600cell-exact-spectrum.md) (exact 600-cell Laplacian spectrum and Green trace).

## 1. Statement

Let G = 2I, |G| = 120, and let ρ range over its nine irreducible complex representations. Write d_ρ = dim ρ. Let

B_ρ(m) = Σ_{k=0}^m dim Hom_G(ρ, Sym^k(C²))

be the cumulative multiplicity of ρ in the symmetric powers of the defining two-dimensional representation.

The leading quadratic coefficient is

    a_ρ = [m²] B_ρ(m) = d_ρ/(2|G|) = d_ρ/240.                 (1)

This is an asymptotic coefficient theorem. It does not require the periodic constants or linear terms of the quasipolynomials to be identified.

For each nontrivial irreducible sector, let λ_ρ be the corresponding T157 Laplacian eigenvalue. Define

    T_ρ = 2|G| d_ρ / λ_ρ = 240 d_ρ / λ_ρ.                    (2)

Then

    tr(L⁺) = Σ_{ρ ≠ 1} a_ρ T_ρ
           = Σ_{ρ ≠ 1} d_ρ²/λ_ρ
           = 3701/315.                                      (3)

The trivial representation is omitted because λ_1 = 0 and L⁺ is the inverse only on the orthogonal complement of the constants.

Equation (3) is the precise T158 Molien-to-Green transform: a linear functional on the vector of Molien quadratic coefficients, with weights determined by the exact T157 spectrum.

## 2. Why the coefficient d_ρ/240 is exact

The degree-k multiplicity is given by the character projector:

    b_{k,ρ} = (1/120) Σ_{g∈G} conjugate(χ_ρ(g)) χ_{Sym^k(C²)}(g).   (4)

For g = 1, the symmetric-power character is k+1, so the identity contribution is d_ρ(k+1)/120.

For g ≠ 1, the eigenvalues of g on C² are z,z⁻¹. For noncentral g, z ≠ z⁻¹ and

    χ_{Sym^k}(g) = (z^(k+1) - z^(-(k+1))) / (z-z⁻¹)

is bounded as k varies, because |z|=1 and the denominator is nonzero. For g = -1, the character is (-1)^k(k+1); its cumulative sum is O(m). Thus every nonidentity element contributes at most O(m) to the cumulative count.

Summing the identity term gives

    B_ρ(m) = (d_ρ/120) Σ_{k=0}^m (k+1) + O(m)
           = (d_ρ/240)m² + O(m).

This proves (1) for every irreducible ρ. It does not prove a specific linear coefficient or periodic constant.

## 3. Exact transform table

The transfer weight is T_ρ = 240d_ρ/λ_ρ, and the Green contribution is a_ρ T_ρ = d_ρ²/λ_ρ.

| ρ | d_ρ | a_ρ = d_ρ/240 | λ_ρ | T_ρ | a_ρ T_ρ |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 1/240 | 0 | — | omitted |
| 2 | 2 | 1/120 | 9−3√5 | 120+40√5 | 1+√5/3 |
| 2' | 2 | 1/120 | 9+3√5 | 120−40√5 | 1−√5/3 |
| 3 | 3 | 1/80 | 10−2√5 | 90+18√5 | 9/8+9√5/40 |
| 3' | 3 | 1/80 | 10+2√5 | 90−18√5 | 9/8−9√5/40 |
| 4 | 4 | 1/60 | 15 | 64 | 16/15 |
| 4' | 4 | 1/60 | 9 | 320/3 | 16/9 |
| 5 | 5 | 1/48 | 12 | 100 | 25/12 |
| 6 | 6 | 1/40 | 14 | 720/7 | 18/7 |

Pairing Galois-conjugate sectors cancels the √5 terms. The exact sum is

    tr(L⁺) = 2 + 9/4 + 16/15 + 16/9 + 25/12 + 18/7
           = 3701/315.

Vertex transitivity gives the diagonal:

    (L⁺)_(v,v) = tr(L⁺)/120 = 3701/37800.

## 4. Interpretation and limits

What is established:

1. The m² coefficient of every cumulative 2I-covariant multiplicity is exactly d_ρ/240.
2. The T157 Laplacian eigenvalue in the same irreducible sector supplies the exact transfer weight 240d_ρ/λ_ρ.
3. Their product is exactly the regular-representation Green contribution d_ρ²/λ_ρ.
4. Summing the nontrivial sectors recovers the exact T157 Green trace.

What is **not** established:

- The full quasipolynomial B_ρ(m) is not a Green function.
- The periodic and constant terms of the Molien quasipolynomials are not reconstructed by this transform.
- The transform is a finite-dimensional representation-indexed spectral functional, not yet a geometric map from degree m to graph position or distance.
- No continuum limit, dynamical law, or physical interpretation is asserted.

In particular, the constant 1/2 in the comparison polynomial f(m) is not derived by T158.

## 5. Reproducibility

Run:

    python audits/t158_molien_green_transform.py

The standard-library audit uses exact Q(√5) arithmetic and checks all nine dimensions, all nonzero Laplacian eigenvalues, every transfer weight, equality of the transformed and direct Green sums, and the exact diagonal value.

**Acceptance criterion:** the script must return status PASS, green_trace_from_molien_coefficients = 3701/315, and green_diagonal = 3701/37800.
