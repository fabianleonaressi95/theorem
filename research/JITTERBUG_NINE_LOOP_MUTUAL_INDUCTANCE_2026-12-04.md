# Jitterbug nine-loop mutual-inductance model

**Status:** conditional numerical circuit model; no calibrated machine or measured output claim.

## Scope

This step replaces the ideal surface-flux receiver abstraction with explicit conductor centerlines. Each of the eight receiver windings follows the perimeter of one actual rigid triangle on the Gray/Jitterbug branch. A ninth loop is a fixed circular primary. The complete \(9\times9\) inductance matrix is assembled from one regularized polygonal Neumann kernel, including every self term and every source/receiver and receiver/receiver mutual term.

The receiver turns are coincident ideal turns along each perimeter. This makes the path geometrically explicit, but it is not yet a manufacturable winding pack: turn spacing, insulation, leads, crossovers, finite conductor cross-section and thermal limits are omitted.
Each turn is represented by a separate polygonal filament layer. Receiver turns are translated along the actual triangle normal by a declared centre-to-centre pitch; primary turns are stacked along the source axis. This removes the coincident-turn assumption at the centreline level. It is still not a manufacturable winding pack: finite conductor cross-section, insulation, leads, crossovers, thermal limits and resistance derived from wire geometry are omitted. The regularization radius remains an independent numerical parameter and is not identified with wire radius.

## Geometric Neumann kernel

For polygonal loops \(C_i,C_j\), segment midpoints \(m_{ia},m_{jb}\), and segment vectors \(\Delta\ell_{ia},\Delta\ell_{jb}\), the implemented approximation is

\[
M_{ij}^{(a)}=\frac{\mu_0N_iN_j}{4\pi}
\sum_{a,b}\frac{\Delta\ell_{ia}\cdot\Delta\ell_{jb}}
{\sqrt{|m_{ia}-m_{jb}|^2+a_c^2}},
\]

where \(a_c>0\) is the common core/regularization radius. The same kernel is used for diagonal self-inductances and all mutual terms; this avoids mixing incompatible self and mutual regularizations. The matrix is assembled symmetrically and its smallest eigenvalue is reported rather than silently assumed positive.

The primary is a fixed circular polygon at a declared height. Its voltage is prescribed as \(V_p(t)=V_{\rm pk}\sin(2\pi f t)\), while its current is solved dynamically together with the eight receiver currents:

\[
\frac{d}{dt}\big(L(q(t))\,i(t)\big)+R\,i(t)=v(t).
\]

Here \(q(t)\) is the supplied Gray/Jitterbug path converted to time by a declared constant speed. This is an imposed kinematic port, not an actuator model.

## Energy accounting

The implicit-midpoint discretization records primary electrical work, Joule heat in all nine resistances, magnetic energy change, and the work exchanged through the changing inductance matrix. The reported residual checks the discrete identity

\[
\Delta W_{\rm source}=\Delta W_{\rm magnetic}
+W_{\rm Joule}+W_{\rm geometry},
\]

up to floating-point roundoff. \(W_{\rm geometry}\) is the mechanical-port work associated with the imposed changing geometry. It is not a prediction of actuator efficiency or available output.

## Validation and limits

- Triangle centerlines are derived from the actual three vertices at each Jitterbug frame.
- The eight triangular receiver loops and fixed circular primary define nine explicit current paths.
- The \(9\times9\) matrix is reciprocal by symmetric assembly; passivity is numerically checked through its minimum eigenvalue.
- Segment quadrature, core-radius dependence and path-step convergence still require systematic refinement.
- Coincident-turn idealization, leads, finite conductor packs, realistic source drive electronics, thermal effects, actuator dynamics and experimental calibration remain open.
- No generator performance, net energy gain or self-running operation is claimed.

Reproduction:

\`\`\`bash
python -m unittest tests.test_jitterbug_nine_loop_mutual_inductance -v
python audits/jitterbug_nine_loop_mutual_inductance.py --ds 0.12 --source-segments 192
\`\`\`


## Continuation correction

The receiver geometry now uses `jitterbug_path_collapse_safe`, which probes corrected interior points and bisects the first detected collapse-threshold crossing. This avoids the endpoint-only event miss found in coarse continuation. A regression test compares the receiver path arclength at ds=0.06, 0.03 and 0.015. The event detector remains numerical with a declared probe spacing; it is not a universal proof against arbitrarily narrow events.


## Finite-pitch winding-layer extension

The current implementation expands each multi-turn coil into explicitly separated closed filament paths. The source stack is axial; each triangular receiver stack is offset along that triangle's unit normal. The default illustrative pitches are 0.1 mm for both stacks and are configurable through the build_nine_loop_run function. The inductance matrix sums all individual turn-turn interactions with the same regularized kernel, with a unit turn multiplier for each expanded pack.

This is a finite-pitch centreline model, not a finite-cross-section conductor model. In particular, the regularization length is still a numerical smoothing parameter, not a copper-wire radius. The resistances remain prescribed scalar inputs rather than values derived from wire length, resistivity and cross-sectional area. Leads and return paths remain omitted. Positivity/passivity must be checked on the assembled matrix for each tested configuration; reciprocity alone does not establish it.
