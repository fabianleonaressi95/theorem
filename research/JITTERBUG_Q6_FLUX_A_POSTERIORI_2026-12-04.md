# Jitterbug–Q6 flux a-posteriori refinement indicator

**Status:** sampled-data numerical indicator; not a certified error bound.

## Definition

For panel flux linkage \(\Phi_{k,j}\) sampled at nonuniform physical times
\(t_k\), define interval widths \(h_k=t_{k+1}-t_k\) and secant slopes

\[
s_{k,j}=\frac{\Phi_{k+1,j}-\Phi_{k,j}}{h_k}.
\]

Estimate local curvature from adjacent secant-slope jumps:

\[
\widehat{\Phi''}_{k,j}
=\max\left(
\frac{|s_{k,j}-s_{k-1,j}|}{(h_k+h_{k-1})/2},
\frac{|s_{k+1,j}-s_{k,j}|}{(h_{k+1}+h_k)/2}
\right),
\]

using the available one-sided estimate at the first and last intervals.
The interval indicator is

\[
\eta^{\Phi}_{k,j}=\frac{h_k^2}{8}\widehat{\Phi''}_{k,j},
\qquad
\eta^{\mathcal E}_{k,j}=\frac{\eta^{\Phi}_{k,j}}{h_k}.
\]

The first quantity has units Wb-turn and estimates linear-interpolation
flux error; the second has units V and is its interval-normalized EMF scale.
Intervals are ranked by the maximum panel-relative flux indicator. A user
supplied tolerance selects intervals for closer path sampling.

For a quadratic flux history, the secant-jump curvature is exact and
\(h^2|\Phi''|/8\) is the exact maximum linear-interpolation error. For a
general history, the estimate relies on local smoothness and is not an upper
bound.

## Reproduce

```bash
python -m unittest discover -s tests -p "test_jitterbug_q6_flux_a_posteriori.py" -v
python -m audits.jitterbug_q6_flux_a_posteriori \
  --ds 0.005 --source-segments 256 --quadrature-order 7 \
  --relative-indicator-tolerance 1e-3 \
  --output /tmp/jitterbug-q6-flux-indicator.json
```

The CI artifact includes the interval indicators, selected interval indices,
ranked refinement priorities, and basic RL diagnostics.


## CI-observed path-step comparison

CI run [47388598562](https://github.com/fabianleonaressi95/theorem/actions/runs/47388598562)
evaluated the same source polygon (256 segments), triangle quadrature
(order 7), source waveform, and synthetic Q6 RL network at three path steps:

| ds | Frames | Maximum relative flux indicator | Intervals above 0.1% |
|---:|---:|---:|---:|
| 0.005 | 149 | 0.009546 | 147 / 148 (99.3%) |
| 0.0025 | 296 | 0.002446 | 236 / 295 (80.0%) |
| 0.00125 | 591 | 0.0006154 | 0 / 590 (0%) |

The maximum indicator falls by factors of about 3.90 and 3.98 at successive
halvings of ds, consistent with the expected second-order scaling of a
piecewise-linear interpolation indicator on this sampled trajectory. At
ds=0.00125, all intervals fall below the configured relative threshold
1e-3. This is a useful resolution-selection result for this parameter set,
not a proof that the continuous path or flux error is bounded by the
indicator.

At the finest run, the maximum absolute flux indicator is
2.999e-12 Wb-turn, the maximum EMF indicator is 2.399e-10 V, the KCL
residual is zero at report precision, and the RL energy-balance residual is
9.59e-32 J. The latter two check the algebraic circuit solve, not the
continuous-field accuracy.

## Scope and limitations

- The flux history is computed on the actual eight sampled Jitterbug triangle
  panels using the finite polygonal Biot–Savart source and stated triangle
  quadrature.
- The indicator sees only sampled flux values. It cannot detect an event or
  high-frequency oscillation between frames.
- It does not certify the pseudo-arclength continuation error, source
  polygon error, triangle quadrature error, or the continuous magnetic field.
- Circuit R/L and panel-to-loop mapping remain synthetic benchmark inputs.
- A rigorous bound would require validated derivative bounds or interval
  enclosures for the geometry and field over each path segment, plus
  quadrature remainder control.

**Epistemic classification:** NUMERICALLY COMPUTED HEURISTIC INDICATOR.
It may guide adaptive resampling, but it does not upgrade the continuum
convergence claim beyond OPEN.
