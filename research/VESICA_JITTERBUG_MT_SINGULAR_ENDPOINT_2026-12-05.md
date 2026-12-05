# HEUREKA M_T singular endpoint: labelled-limit Jacobian audit

**Date:** 5 December 2026  
**Status:** NUMERICALLY_VERIFIED for the labelled one-sided endpoint model; not a welded/identified physical endpoint.

## Endpoint geometry and inherited incidence

The interior reconstruction deliberately requires \(0<\lambda<1/2\). At \(\lambda=1/2\), the two complementary panels on each tetrahedron face coincide geometrically. The endpoint construction retains all eight panel labels (four distinct panel geometries) and inherits the two interior pairings across each tetrahedron edge:
\[
(A,0)\leftrightarrow(B,1),\qquad
(A,1)\leftrightarrow(B,0).
\]
The twelve labelled revolute joints collapse onto six geometric points, with two labelled joints at each point. This is the labelled one-sided limit; it does not weld coincident panels or merge the coincident DAP bodies.

## Jacobian and quotient

The model has 20 labelled rigid bodies (8 panels and 12 DAP bodies), 24 revolute hinges, and 120 scalar constraints. For the assembled \(J_{\rm end}\in\mathbb R^{120\times120}\), let \(G\) be the six global \(SE(3)\) infinitesimal motions and let \(Z\in\mathbb R^{120\times114}\) be an orthonormal basis of \(G^\perp\). We compute
\[
J_{\rm red}=J_{\rm end}Z
\]
and determine rank using the scale-aware SVD tolerance
\[
\tau=100\,\max(m,n)\,\epsilon_{\rm mach}\,\sigma_{\max}(J_{\rm red}).
\]

## Verified result

GitHub Actions run [47550961623](https://github.com/fabianleonaressi95/theorem/actions/runs/47550782112) passed the HEUREKA mechanical-generator workflow, including the endpoint audit and its unit test.

| Quantity | Result |
|---|---:|
| Full Jacobian | \(120\times120\) |
| Full Jacobian rank | 111 |
| Full nullity | 9 |
| Global \(SE(3)\) rank | 6 |
| Quotient dimension | 114 |
| Quotient Jacobian rank | 111 |
| Internal nullity | **3** |
| Three smallest quotient singular values | \(5.53\times10^{-16},\,4.85\times10^{-16},\,4.71\times10^{-17}\) |
| Next singular value | \(0.316103\) |

Thus the labelled endpoint has three internal infinitesimal directions. Compared with the regular interior samples, which have one internal direction, the endpoint gains **two additional infinitesimal directions** in this labelled constraint model. The gap collapse along the interior branch is consistent with this rank loss; the endpoint calculation itself resolves the limiting Jacobian rank.

The three-dimensional kernel is a linearized infinitesimal-mobility statement. It does **not** prove that all three directions integrate to finite motions, nor that the mechanism admits a smooth three-dimensional configuration-space stratum. In particular, coincident panel pairs and coincident DAP bodies could instead be identified or welded in a physical realization; that changes the constraint system and requires a separate Jacobian.

The HEUREKA workflow now watches the endpoint audit script, its regression test, and this note on both push and pull-request events.

## Alternative endpoint identifications

A second audit now assembles two different body-identification hypotheses rather than assuming that coincident labels remain distinct:

1. **Panel-pair welding:** identify each coincident pair of complementary panels as one rigid body, retaining twelve distinct DAP bodies.
2. **Panel- and DAP-pair welding:** additionally identify the two coincident DAP bodies at each tetrahedron edge, retaining all hinge incidences, including duplicate coincident revolute constraints.

The two variants have different configuration dimensions and constraint Jacobians. Their numerical ranks are reported by \`audit_vesica_jitterbug_mt_endpoint_identifications.py\`; they are conditional model comparisons, not a choice of physical endpoint.

## Results of the identification comparison

The expanded audit and regression test passed in [HEUREKA pull-request run 47551416243](https://github.com/fabianleonaressi95/theorem/actions/runs/47551416243).

| Endpoint model | Rigid bodies | Jacobian | Quotient dimension | Quotient rank | Internal nullity |
|---|---:|---:|---:|---:|---:|
| Labels kept distinct | 20 | \(120\times120\) | 114 | 111 | **3** |
| Coincident panel pairs welded | 16 | \(120\times96\) | 90 | 90 | **0** |
| Panel pairs and DAP pairs welded | 10 | \(120\times60\) | 54 | 54 | **0** |

For the panel-welded model the full Jacobian has rank 90 and nullity 6; for the panel-and-DAP-welded model it has rank 54 and nullity 6. In both cases the only null directions are the six global rigid motions. The smallest quotient singular values are bounded away from zero in the reported spectra (about 0.4239 and 0.5079, respectively).

This comparison resolves the modelling ambiguity at the linearized level: **the three internal directions belong to the labelled coincident-body limit and disappear when the coincident panel pairs are identified as one rigid panel per tetrahedron face**. Merging the coincident DAP pairs on top of that does not restore an internal mode. It changes the number of bodies and constraints' redundancy, but the quotient remains rigid.

The DAP-welded variant retains duplicate coincident hinge incidences by construction. It is an explicit algebraic identification model, not proof that such a single DAP body is mechanically realizable. Therefore the physically relevant endpoint mobility cannot be selected among these variants without specifying how coincident panels and DAP sectors are actually connected.

## Scope limits

This is not CAD metrology, a physical prototype validation, a welded-endpoint rank, a finite-configuration continuation proof, or a curvature calculation. It is a numerical rank result for the explicitly declared labelled one-sided endpoint model.

Reproduce:
\`\`\`bash
python scripts/audit_vesica_jitterbug_mt_endpoint_rank.py
python -m unittest tests.test_vesica_jitterbug_mt_endpoint_rank -v
\`\`\`
