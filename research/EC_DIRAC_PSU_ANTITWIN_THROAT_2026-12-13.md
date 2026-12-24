# Minimal Einstein–Cartan–Dirac dynamics at the PSU–Anti-Twin throat

**Status: EXACT_EFFECTIVE_ACTION_VARIATION; FULL_DIRAC_GRAVITY_SYSTEM_OPEN.**

## 1. Effective action after eliminating torsion

Fix signature \((-+++ )\), \(\kappa=8\pi G\), and the minimal Einstein–Cartan–Dirac convention
\[
S_{\rm eff}=\int d^4x\,e\left[
\frac{\mathring R}{2\kappa}+\mathcal L_D(\mathring\omega)
-\frac{3\kappa}{16}A_aA^a
\right],
\qquad
A^a=\bar\psi\gamma^a\gamma^5\psi.
\]
The coefficient and sign are convention-dependent in the literature; this note fixes them explicitly. The standard minimal EC result is an algebraic torsion field and an induced axial-current contact interaction, not a propagating torsion field. See Mavromatos–Pais–Iorio (2023), especially their discussion of the induced repulsive four-fermion term, and Xue (2008). [References below.]

## 2. Tetrad variation: the decisive NEC result

The current \(A^a\) is an internal Lorentz vector. Its contraction \(A_aA^a=\eta_{ab}A^aA^b\) contains no tetrad after the Lorentz indices are contracted. Thus the four-fermion term depends on the tetrad only through the determinant \(e\). With
\[
\mathcal L_{\rm int}=-\lambda A_aA^a,
\qquad \lambda=\frac{3\kappa}{16},
\]
its Hilbert stress tensor is exactly
\[
\boxed{T^{\rm int}_{\mu\nu}=g_{\mu\nu}\mathcal L_{\rm int}.}
\]
For every null vector \(k^\mu\),
\[
\boxed{T^{\rm int}_{\mu\nu}k^\mu k^\nu
=\mathcal L_{\rm int}\,g_{\mu\nu}k^\mu k^\nu=0.}
\]
So the minimal axial–axial contact term *saturates* the NEC; it does not provide the negative radial null source required by the throat. This conclusion is independent of the magnitude or orientation of the local axial current.

For a local radial axial texture in the orthonormal frame,
\[
A^{\hat a}=(0,s_5,0,0),\quad A_aA^a=s_5^2,
\]
the interaction Lagrangian is \(\mathcal L_{\rm int}=-3\kappa s_5^2/16\), and
\[
T^{\rm int}_{\hat a\hat b}
=\operatorname{diag}(+3\kappa s_5^2/16,
-3\kappa s_5^2/16,
-3\kappa s_5^2/16,
-3\kappa s_5^2/16).
\]
It has \(\rho+p_r=0\). This radial texture is a local benchmark, not yet a spinor solution and not a claim of spherical global regularity.

## 3. What the throat still requires

The already established local geometric identity is
\[
G_{\hat a\hat b}k_r^ak_r^b=-2\frac{r_2}{r_0},
\qquad r_2>0.
\]
With \(G_{\mu\nu}=\kappa T_{\mu\nu}\), the total source must satisfy
\[
\boxed{T^{\rm total}_{kk}=-\frac{2r_2}{\kappa r_0}<0.}
\]
Since the contact interaction contributes zero to this null contraction, the remaining Dirac kinetic/state sector (or another explicitly derived field sector) must carry the full negative contribution. It is not legitimate to infer that contribution from torsion algebra alone.

The nonlinear Dirac equation in these conventions is
\[
i\gamma^\mu\mathring D_\mu\psi-m\psi
-2\lambda A_a\gamma^a\gamma^5\psi=0,
\qquad 2\lambda=\frac{3\kappa}{8}.
\]
This equation must be solved together with the metric equations and the boundary conditions at both asymptotic ends. The present audit has not solved that boundary-value problem.

## 4. Result and next gate

- **EXACT:** after algebraically eliminating minimal EC torsion, the axial contact term has \(T^{\rm int}_{\mu\nu}=g_{\mu\nu}\mathcal L_{\rm int}\).
- **EXACT:** its null contraction is zero for every null direction.
- **EXACT:** the prescribed flare-out throat requires a strictly negative total radial null source.
- **OPEN:** solve the nonlinear Dirac equation on the rotating two-ended geometry, construct a regular spinor ansatz compatible with the throat symmetries, compute the kinetic stress, and test the full radial NEC.
- **OPEN:** only after a self-consistent local EC solution exists should the Frolov–Zelnikov nonlocal operator be coupled to it. The nonlocal correction must come from a specified action and field equation, not be inserted as a damping factor by hand.

## References

1. N. E. Mavromatos, P. Pais and A. Iorio, “Torsion at Different Scales: From Materials to the Universe,” *Universe* 9 (2023), 516. https://doi.org/10.3390/universe9120516. See especially the discussion of the induced axial four-fermion interaction and its sign.
2. S.-S. Xue, “The phase structure of Einstein–Cartan theory,” *Physics Letters B* 665 (2008), 54–57. https://doi.org/10.1016/j.physletb.2008.05.051.
3. F. W. Hehl et al., “General Relativity with Spin and Torsion: Foundations and Prospects,” *Rev. Mod. Phys.* 48 (1976), 393–416.



The executable symbolic audit and its regression tests are wired to the `PSU–Anti-Twin minimal EC-Dirac stress audit` GitHub Actions workflow.
