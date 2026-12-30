# Quaderno 6 — Joint projective variational system

## 1. Domain and variables

Let Ω be a bounded planar domain. Work first on an active region Ω+ where ρ>0. Let

- u: Ω+ → R be the activity/brightness variable;
- ρ: Ω+ → (0,∞) be the field amplitude;
- [n]: Ω+ → RP¹ be a line field.

A local lift is n=(cos θ,sin θ), t=(-sin θ,cos θ), with θ defined modulo π. Define

q=n·∇u,
r_t=t·∇ρ, r_n=n·∇ρ,
k_t=t·∇θ, k_n=n·∇θ,
sδ=sqrt(q²+δ²), δ>0.

The lift is local; changing θ to θ+π changes n,t,q,r_t,r_n,k_t,k_n by a common sign and leaves the expressions below invariant.

## 2. Joint energy

For constants a,b≥0, define

E[u,ρ,θ] = ∫Ω+ {
 |∇u-∇I|² + |∇u|² + ρ² - 2ρ(sδ-δ)
 + a(r_t² + ρ² k_t²)
 + b(r_n² + ρ² k_n²)
} dxdy.

Horizontal choice: a=1, b=0.
Diagonal choice: a=1/2, b=ε.

The directional terms are exact local-lift rewritings, on ρ>0, of the Citti–Sarti directional quadratic terms:
|X_{1,A}A|² = (t·∇ρ)² + ρ²(t·∇θ)²,
|X_{3,A}A|² = (n·∇ρ)² + ρ²(n·∇θ)².

The projective coupling is
Φδ(∇u,[n],ρ)=|∇u|²+ρ²-2ρ(sqrt((n·∇u)²+δ²)-δ).
It is invariant under n→-n. For δ→0 it converges pointwise to |∇u|²+ρ²-2ρ|n·∇u|, i.e. min_{±}|∇u±ρn|².

## 3. Euler–Lagrange equations

Assume compactly supported variations in Ω+, or boundary conditions that eliminate the boundary terms.

Variation in u:
2Δu = ΔI + div(ρ q n / sδ).

Variation in ρ:
ρ - (sδ-δ)
+ aρ k_t² + bρ k_n²
- div(a r_t t + b r_n n) = 0.

Variation in θ:
-ρ(q/sδ)(t·∇u)
+ (b-a)r_t r_n
+ (b-a)ρ² k_t k_n
- div(aρ² k_t t + bρ² k_n n) = 0.

These are local stationarity equations on Ω+, not existence, uniqueness, or regularity theorems.

## 4. Sign/lift invariance

Under θ↦θ+π:
n↦-n, t↦-t, and q,r_t,r_n,k_t,k_n↦ their negatives.
Every scalar term in E is unchanged. The vector fields r_t t, r_n n, k_t t, k_n n are unchanged. Each Euler–Lagrange equation is therefore invariant under change of local lift. The global geometric variable is the line field P=nnᵀ, not a globally chosen n or θ.

## 5. Singular set ρ=0

The line [n] is undefined where ρ=0. Consequently, (u,ρ,[n]) is a valid coordinate description only on Ω+={ρ>0}. It is not legitimate to evaluate P=AAᵀ/|A|² at A=0.

Three mathematically distinct strategies remain possible:

1. **Strictly positive amplitude:** impose ρ≥ρ_min>0. This gives a regular line-field problem but excludes zeros.
2. **Active-set formulation:** solve on Ω+ and prescribe transmission/free-boundary conditions at ∂Ω+. These conditions have not yet been derived.
3. **Degenerate tensor formulation:** use a tensor variable such as M=ρP, with M positive semidefinite and rank one where ρ>0, and derive a lower-semicontinuous extension at M=0. The regularizer's correct relaxation is OPEN; simply substituting M into formulas with P=M/tr(M) is invalid at M=0.

The parameter δ regularizes only the coupling's square root. It does NOT regularize the undefined projective direction at ρ=0.

## 6. Status

- **PROVED (formal local variation):** the three displayed Euler–Lagrange equations follow from the joint energy on Ω+.
- **PROVED (algebraic):** energy and equations are invariant under θ↦θ+π.
- **CONDITIONAL:** the system is the stationarity system for a chosen horizontal/diagonal coefficient pair and suitable boundary conditions.
- **OPEN:** existence and uniqueness of minimizers; regularity; zeros of ρ; free-boundary/transmission conditions; a global tensor relaxation; equivalence to the full original Citti–Sarti coupled model; psychophysical validation.

## 7. Next audit

A numerical implementation must use a discrete energy and differentiate that exact energy, rather than discretizing the displayed PDEs independently. Required checks:

1. finite-difference gradient checks for u, ρ, and θ;
2. energy invariance under θ↦θ+π;
3. discrete Euler–Lagrange residuals at the computed minimizer;
4. convergence under mesh refinement;
5. separate horizontal and diagonal runs;
6. explicit monitoring of min ρ and the active set.

Do not call this a reproduction of the published Citti–Sarti experiment until the original stimulus, data, and boundary setup have been recovered and matched.
