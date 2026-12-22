# Q6 continuum comparison: meridian versus three-dimensional circles

## Result in one sentence

A one-dimensional effective meridian has a square-root resolvent singularity,
whereas the natural three-dimensional torus approximation of the two Q6
circles has a finite zero-regulator susceptibility per unit volume. The
identification of a physical one-dimensional meridian inside Q6 remains OPEN.

## Discrete model

For a finite abelian group X with |X|=N, consider X x X and
p(x,y)=1_{y=0}-1_{x=0}. The two coordinate copies of X intersect at the
origin; p has N-1 entries +1 and N-1 entries -1. Thus
||p||^2=2(N-1). The swap (x,y)->(y,x) fixes N diagonal states and has
an antisymmetric eigenspace of dimension N(N-1)/2.

With the product graph Laplacian and diagonal selector P_eq, the selector
annihilates the swap-odd sector. Fourier modes indexed by k != 0 on X
give spectral weight 2 at each eigenvalue lambda_k of the one-factor
Laplacian. Hence the exact finite resolvent is
chi_X(epsilon)=2 sum_{k != 0} 1/(lambda_k+epsilon).

## One-dimensional cycle: square-root law

Take X=Z/nZ with its unit-edge cycle graph. Its Laplacian eigenvalues are
lambda_j=4 sin^2(pi*j/n). Therefore

chi_n(epsilon)=2 sum_{j=1}^{n-1}
  1/(epsilon+4 sin^2(pi*j/n)).

For fixed epsilon>0, the normalized Riemann-sum limit is

lim_{n->infinity} chi_n(epsilon)/n
 = 2 integral_0^1 dt/(epsilon+4 sin^2(pi*t))
 = 2/sqrt(epsilon*(epsilon+4)).

The integral is evaluated by theta=pi*t and the standard tangent
substitution on [0,pi]. As epsilon->0+, this behaves as
1/sqrt(epsilon), not pi/sqrt(epsilon).

The unnormalized continuum line measure instead gives

integral_R dq/(q^2+epsilon)=pi/sqrt(epsilon).

The factor pi is therefore a measure-normalization issue: Lebesgue measure
dq on R is not the normalized Brillouin-zone measure dt. A physical model
must specify which measure is dictated by its geometry.

## Three-dimensional torus: no infrared divergence

Now take X=(Z/nZ)^3. The one-factor Laplacian eigenvalues are
lambda_k=4 sum_{a=1}^3 sin^2(pi*k_a/n). The normalized limit is

2 integral_[0,1]^3 dt /
  (epsilon+4 sum_{a=1}^3 sin^2(pi*t_a)).

Near t=0, the denominator is comparable to epsilon+c|t|^2.
At epsilon=0 the local integrand behaves like |t|^-2. In dimension 3,
the volume element contributes r^2 dr, so the integral is locally finite.
Thus the three-dimensional susceptibility per unit volume has a finite
epsilon->0+ limit. It does not have a 1/sqrt(epsilon) divergence.

This is the natural dimensional comparison for approximating each
F_2^3 left/right circle by a three-dimensional periodic lattice.

## Consequence for Q6 / Vesica

- The exact 64-state Q6 result remains the finite spectral measure
  (2,6), (4,6), (6,2).
- A three-dimensional continuum approximation of the left/right circles
  does not generate the desired one-dimensional infrared pole.
- A 1D meridian could generate a square-root law, but it must be derived
  as a genuine invariant/reduced channel of the Q6 geometry. It cannot
  simply be substituted for the three-dimensional circles.
- To obtain the coefficient pi, the continuum spectral measure and its
  normalization must be derived from the geometry, not selected to fit it.

## Epistemic status

Finite lattice counting: **EXACT_CERTIFICATE**.
One-dimensional and three-dimensional integral evaluations: **ANALYTIC_EXACT**.
Identification of a physical meridian, optical interpretation, or PSU law:
**OPEN**.

## Reproduction

The accompanying script and tests check the exact finite counting identities.
They do not numerically approximate or claim to verify the continuum limits.
