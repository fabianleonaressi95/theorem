# Q6 PSU--Anti-Twin connection intertwiner audit

Finite cubical complex: 64 vertices, 192 canonically oriented edges, 240
oriented square faces. The antipode is A(v)=63-v. It reverses every canonical
edge, so P1 is a signed permutation; it reverses both axes of a square, so
P2 preserves square orientation.

The exact chain identities are P0 D0 = D0 P1 and P1 D1^T = D1^T P2.
Cochain pullback is A*a = P1^T a.

The candidate connection is a(v,0)=(-1)^(v_1+v_2), zero for directions i!=0.
The two sheet coefficient arrays are tested in the zero-gauge representative.
The Anti-Twin connection law a_+ = -A*a_- + d chi implies, after applying d,
F_+ = -A*F_- (not +A*F_-). The minus sign is necessary.

This is an exact finite-integer test, not a derivation of a physical PSU gauge
field, a Lorentzian wormhole metric, or an Einstein solution.

Reproduce with:
python scripts/audits/q6_psu_antitwin_connection_audit.py
pytest -q tests/test_q6_psu_antitwin_connection_audit.py

Epistemic status: EXACT_FINITE_INTEGER_CERTIFICATE_CI_VERIFIED. GitHub Actions run #50478775022 (run number 24) completed successfully on commit `b0620963c561dd969745494f8c2308df0de5fcf3`: the QAT test entrypoint reports 8 passed in 0.92s; the dedicated Anti-Twin test file reports 3 passed in 0.37s; the standalone Anti-Twin audit and QAT audit scripts both completed successfully; artifact 17305269313 was uploaded. The earlier run #50478594200 also passed the integrated checks. Physical PSU realization remains OPEN.


## CI failure correction (2026-12-19)

The first Actions run found a defect only in the aggregate boolean: the boundary residuals have shapes 64×192 and 192×240, but the summary compared them to zero matrices of shapes 64×64 and 192×192. The matrix intertwining tests themselves passed. The summary now compares each residual against `np.zeros_like(residual)`, and a regression test checks the aggregate result. The correction was verified by run #50478594200. The expanded standalone CI coverage was then verified by run #50478775022: 8 QAT tests and 3 dedicated Anti-Twin tests passed; both audit scripts completed and the artifact was uploaded. Tested commit: `b0620963c561dd969745494f8c2308df0de5fcf3`.
