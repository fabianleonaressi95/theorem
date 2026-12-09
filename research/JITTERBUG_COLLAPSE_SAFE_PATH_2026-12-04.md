# Collapse-safe Jitterbug pseudo-arclength continuation

The existing continuation routine checks the minimum pair separation only after accepting a full predictor-corrector step. A coarse step can therefore jump over a narrow interval in which the configuration has already crossed the collapse threshold, then continue on the far side. This creates a severe false path-length dependence on the continuation step.

The new `jitterbug_path_collapse_safe` routine retains the same constraint equations and tangent-corrector construction, but probes corrected intermediate points along each proposed step. On the first detected crossing of the minimum-separation threshold, it bisects the step and terminates at the last safe point. The probe spacing is explicit and is measured in continuation-coordinate units.

The regression test compares path lengths at `ds=0.06, 0.03, 0.015` and checks that the terminal frame lies at the collapse boundary. The goal is to prevent a large continuation step from leaping through the collapse event. This remains a numerical event-detection check, not a proof that no arbitrarily narrow event can be missed for all geometries and tolerances.

Reproduce:

```bash
python -m unittest tests.test_jitterbug_collapse_safe_path -v
```
