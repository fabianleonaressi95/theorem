# P1-E: SPICE pre-validation of the H(2,3) RC network

**Status:** proposed numerical circuit check. This is not a physical measurement and does not establish that hardware has been built.

## Purpose

P1-E adds an executable SPICE description to the exact graph specification in [Q6_PRISM_ANALOG_COMPUTER_P1.md](Q6_PRISM_ANALOG_COMPUTER_P1.md). It checks whether an ideal lumped RC network with the specified topology reproduces the graph-Laplacian relaxation.

## Files

- `spice/q6_prism_p1_h23.cir`: nine capacitors, eighteen edge resistors, and a localized initial voltage on the central node E.
- Nominal values: every edge resistor is 10 kΩ; every node capacitor is 10 µF.
- Initial state: (v_E(0)=1) V and all other node voltages are 0 V.
- The source is absent during the transient; no source branch is left connected.

## Run

With ngspice installed:

```bash
ngspice -b spice/q6_prism_p1_h23.cir
```

The transient is sampled at 0.1 ms through 500 ms. The batch output prints all nine node voltages. Preserve the ngspice version and full console output with any reported result.

## Mathematical reference

For equal (R,C), the circuit equations are

[
\dot{\mathbf v}(t)=-\frac{1}{RC}L\mathbf v(t).
]

For (H(2,3)=K_3\square K_3),

[
\operatorname{spec}(L)=\{0^{(1)},3^{(4)},6^{(4)}\}.
]

Thus the ideal decay rates are (0,30,60\;\mathrm{s}^{-1}), with time constants (\infty,33.333\;\mathrm{ms},16.667\;\mathrm{ms}). With the localized initial state, the uniform component is conserved and voltage differences relax.

## Acceptance protocol

1. Confirm the netlist contains exactly 18 graph-edge resistors and 9 node capacitors.
2. Run ngspice in batch mode and retain the complete output.
3. Check that the long-time node voltages approach the common mean (1/9) V in the ideal model.
4. Fit the transient to the predicted modal rates 30 and 60 s(^{-1}), using the actual output and a stated fitting interval.
5. Report numerical tolerances and solver settings. Do not label a result as experimental.

## Limits

This deck tests the ideal lumped circuit equations and the SPICE implementation of the specified topology. It does not include component tolerances, capacitor leakage, resistor parasitics, probe loading, wiring capacitance, source impedance, thermal noise, or breadboard effects. Those belong in a later non-ideal model and ultimately in bench measurements.

No SPICE run is claimed by this document. The result remains **proposed / pending execution** until a simulator run and its output are archived.
