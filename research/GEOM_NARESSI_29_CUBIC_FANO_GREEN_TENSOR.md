# GEOM-NARESSI-29 — Exact cubic Fano-triplet Green tensor

## 1. Object and convention

Let Q6=Q3A square Q3B, J(a,b)=(a xor 111,b), and choose in each J-pair the unique representative p with even parity in its A-triple. Put q=Jp and rho_+=delta_p+delta_q-1/32 1, rho_-=delta_p-delta_q. Let G=L^dagger be the Moore–Penrose inverse of the unweighted Q6 Laplacian, and V_i=D_i tensor L_B, D_i(a)=2a_i-1. For ||epsilon||_1<1 define C_p(epsilon)=<rho_+,L_epsilon^{-1}rho_-> on the mean-zero subspace, where L_epsilon=L+sum_i epsilon_i V_i.

## 2. Resolvent expansion

On 1-perp, G_epsilon=G-GVG+GVGVG-GVGVGVG+... . J-conjugation gives C_p(-epsilon)=-C_p(epsilon), so all even total degrees vanish. The exact linear term from GEOM-NARESSI-15 is C_p^(1)=(57/320) sum_i eta_i, with eta_i=(-1)^(p_i) epsilon_i.

## 3. Exact cubic term

The cubic coefficient is -sum_{i,j,k} epsilon_i epsilon_j epsilon_k <rho_+, G V_i G V_j G V_k G rho_->. An exact rational computation of all 27 ordered tensor entries for each of the 32 J-pairs gives:

C_p^(3) = (47/640) sum_i eta_i^3 + (147/800) sum_{i ne j} eta_i^2 eta_j + (3/10) eta_0 eta_1 eta_2, where eta_i=(-1)^(p_i) epsilon_i.

The coefficient is independent of the B-triple coordinates of p. All 32 tensors are obtained from the canonical A-pattern p_A=000 tensor by T^(p)_{ijk}=(-1)^(p_i+p_j+p_k) T^(000)_{ijk}.

The displayed cubic is symmetric under all six permutations of the three eta_i, hence is S3-invariant. It contains a genuine mixed term eta_0 eta_1 eta_2 and mixed square-linear monomials; it is not merely a rescaling of the linear triplet.

## 4. Exact audit

Run: python scripts/audit_naressi_29_cubic_fano_green_tensor.py

The standard-library-only script constructs the exact Q6 Green kernel from Krawtchouk sums, builds the three sparse edge-Laplacian variations, computes all 27 ordered contractions for each of the 32 pairs, and checks the closed polynomial and S3 covariance.

## 5. Epistemic status

- Linear triplet coefficient 57/320: EXACT_CERTIFICATE (GEOM-NARESSI-15).
- Cubic ordered tensor and closed polynomial: EXACT_CERTIFICATE (this rational audit).
- Independence from B-triple pair coordinates: EXACT_CERTIFICATE.
- S3 invariance: PROVED from the displayed symmetric expression and audited tensor.
- All even perturbative orders vanish: PROVED by J-conjugation.
- Convergence of the Neumann expansion throughout the full positivity region: OPEN; positivity of conductances alone is not the Neumann-norm criterion.
- Physical Kubo/time-dynamics interpretation: OPEN.

This is an exact static Green-response calculation, not yet a physical dynamical law.


## 6. Correction: expression in the elementary symmetric invariants

Newton identities give
\[
\sum_i\eta_i^3=e_1^3-3e_1e_2+3e_3,
\qquad
\sum_{i\ne j}\eta_i^2\eta_j=e_1e_2-3e_3.
\]
Therefore the cubic polynomial in Section 3 is
\[
\boxed{C_p^{(3)}=\frac{47}{640}e_1^3-\frac{117}{3200}e_1e_2-\frac{99}{3200}e_3.}
\]
This replaces the erroneous invariant coefficients previously stated in the PR summary. In particular, the oriented cubic invariant has coefficient \(-99/3200\), not a positive coefficient. This algebraic conversion does not independently validate the tensor entries; those remain conditional on the exact audit script passing in CI.


## 7. Geometric interpretation: symmetric, not alternating orientation

The invariant \(e_3=\eta_0\eta_1\eta_2\) is invariant under every permutation of the three axes. It is therefore **not** the alternating orientation pseudoscalar of an ordered triple. The basic degree-three alternating polynomial is the Vandermonde factor
\[
\Delta(\eta)=(\eta_0-\eta_1)(\eta_1-\eta_2)(\eta_2-\eta_0),
\]
which changes sign under odd permutations. Since the computed cubic response is fully \(S_3\)-invariant, its coefficient along this alternating representation is zero. Thus the cubic term records a symmetric three-channel interaction, but does not by itself encode a chosen Fano orientation or an oriented ordering of the axes. Such an identification requires additional orientation data and a separately defined equivariant observable.

## 8. Verification note

An independent exact rational execution of the standard-library audit was performed: all 27 ordered contractions were evaluated for all 32 J-pairs; the sign-twist relation and the displayed cubic coefficients passed exactly. This confirms the cubic polynomial in Section 3. The corrected elementary-symmetric expression in Section 6 follows by Newton identities.
