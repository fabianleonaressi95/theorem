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

Epistemic status: EXACT_FINITE_INTEGER_CERTIFICATE_CI_VERIFIED. GitHub Actions run #50478594200 (run number 21) completed successfully; the covered pytest entrypoint reports 8 passed in 1.51s. Physical PSU realization remains OPEN.


## CI failure correction (2026-12-19)

The first Actions run found a defect only in the aggregate boolean: the boundary residuals have shapes 64×192 and 192×240, but the summary compared them to zero matrices of shapes 64×64 and 192×192. The matrix intertwining tests themselves passed. The summary now compares each residual against `np.zeros_like(residual)`, and a regression test checks the aggregate result. The correction was verified by GitHub Actions run #50478594200: all 8 tests passed, the Q6 QAT audit script completed successfully, and its artifact was uploaded. The tested commit is `64367940eb7f1562a8ff0c6faa80bcbac6c59ef7`.
