# Q6 Vesica left/right polarization: exact spectral measure

Status: **EXACT_CERTIFICATE** for the finite-dimensional combinatorial model.
This is not yet a physical or optical polarization law.

## Geometry and involution

Let Q6 = F_2^3 x F_2^3. The left and right circles are
C_L={(l,0)} and C_R={(0,r)}. Each has 8 states and they intersect only
at (0,0). Define p = 1_{l=0} - 1_{r=0}; the common state cancels,
so p has seven +1 and seven -1 entries and ||p||^2=14.

The swap S(l,r)=(r,l) satisfies S p = -p. The swap-odd subspace has
dimension 28.

## Operator and exact spectral measure

Use the operator from the Q6 binocular audit:
H = L_hamming(Q6) + P_eq, where P_eq is supported on l=r.
Every swap-odd vector vanishes on the fixed diagonal l=r, hence P_eq
annihilates the entire odd sector. Therefore H restricted to the odd
sector equals the six-cube Laplacian restricted to that sector.

The 3-cube Laplacian has Walsh eigenvalues 0,2,4,6 with multiplicities
1,3,3,1. The polarization p is the antisymmetric tensor combination
of the constant mode with the point mass at zero. Its spectral weights
are exactly 2*C(3,k) at eigenvalue 2k, for k=1,2,3:

  eigenvalue 2: weight 6
  eigenvalue 4: weight 6
  eigenvalue 6: weight 2

The weights sum to 14 = ||p||^2. Consequently, for epsilon>0,

  chi_pol(epsilon) = <p,(H+epsilon I)^(-1)p>
                   = 6/(2+epsilon) + 6/(4+epsilon) + 2/(6+epsilon).

This is an exact rational resolvent identity.

## Important negative result about pi

For this finite 64-state operator, chi_pol(epsilon) remains finite as
epsilon tends to zero from above:

  chi_pol(0+) = 3 + 3/2 + 1/3 = 29/6.

There is no pi/sqrt(epsilon) divergence. The integral
integral_R du/(u^2+epsilon)=pi/sqrt(epsilon) belongs to a continuous
one-dimensional spectral model with a zero-threshold singularity; it
does not follow from this finite Q6 spectrum. A pi factor would require
an additional continuum limit, density of states, or geometric measure
whose derivation must be supplied independently.

## Reproduction

  python q6_vesica_polarization_spectral_measure.py
  python -m unittest -v

The audit uses only Python's standard library and exact rational arithmetic.
