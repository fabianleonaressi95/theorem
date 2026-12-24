# Signed-l Kerr-inspired PSU–Anti-Twin throat tetrad

**Status: NUMERIC_ANSATZ / LOCAL_ROTATION_COUPLING_ESTABLISHED / FIELD_EQUATIONS_OPEN.**

## Geometry and side assignment

Use a signed proper-distance coordinate:
- \(l<0\): Anti-Twin;
- \(l=0\): throat;
- \(l>0\): PSU.

Set \(r(l)=\sqrt{l^2+r_0^2}\). The coframe is
\[
e^0=N(l,\theta)dt,\quad e^1=dl,\quad
e^2=r(l)d\theta,\quad
e^3=r(l)\sin\theta[d\phi-\Omega(l,\theta)dt].
\]
Then
\[
ds^2=-N^2dt^2+dl^2+r^2d\theta^2+
r^2\sin^2\theta(d\phi-\Omega dt)^2.
\]
The dual time leg is \(E_0=N^{-1}(\partial_t+\Omega\partial_\phi)\), so frame dragging enters through the co-rotating derivative.

## Kerr-inspired rotation profile

Use the Kerr Boyer–Lindquist angular velocity profile evaluated at \(r(l)\):
\[
\Omega=\frac{2Mar}{(r^2+a^2)^2-a^2\Delta\sin^2\theta},
\quad \Delta=r^2-2Mr+a^2.
\]
It is odd in \(a\), even in \(l\), and finite at \(l=0\) for the stated parameter domain. This is a profile choice, not an exact Kerr extension.

For a positive regularized lapse, the implementation uses a phenomenological \(N(l,\theta)>0\). This is explicitly **not** the Kerr lapse. A self-consistent solution must determine \(N\) from the selected gravitational/torsional field equations.

## Rotation-odd scalar coupling

For \(\Phi=e^{-i\omega t+im\phi}\), the local co-rotating frequency is \(\omega-m\Omega\). Relative to the nonrotating term, the scalar operator contains
\[
\Delta V=\frac{(\omega-m\Omega)^2-\omega^2}{N^2}
=\frac{-2\omega m\Omega+m^2\Omega^2}{N^2}.
\]
Therefore
\[
\Delta V_{\rm odd}(a)=
\frac{\Delta V(a)-\Delta V(-a)}2
=-\frac{2\omega m\Omega(a)}{N^2}.
\]
At the throat this is locally nonzero whenever \(a\omega m\ne0\). The even term \(m^2\Omega^2/N^2\) is also retained. Reversing the spin reverses the odd term; reversing the azimuthal mode \(m\) does likewise.

This is the precise local mechanism by which rotation can distinguish the two signed sectors. It does **not** yet prove that the projected 64-state block \(P_{AT}\mathcal G P_{PSU}\) is nonzero.

## What remains open

1. Derive \(N\), \(\Omega\), and any additional metric functions from a specified action (Einstein–Maxwell, Frolov–Zelnikov nonlocal gravity, or the user's tetrad/torsion action).
2. Choose the field perturbation and derive the full radial-angular operator and Green function.
3. Impose matching conditions at \(l=0\) and asymptotic conditions on both sides.
4. Construct and justify the projection into \(1+7_{AT}+7_{PSU}+49\), then compute the odd Green block.
5. If using teleparallel variables, specify the inertial spin connection; a tetrad alone does not determine a unique physical torsion tensor.

The standard Kerr ring singularity/negative-r extension is not being identified with this regular throat. This is a separate, regularized rotating ansatz.
