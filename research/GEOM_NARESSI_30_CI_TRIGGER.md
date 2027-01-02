# GEOM-NARESSI-30 CI scope

This note is a path-filter trigger and scope record for the exact audit.

The workflow checks:
- the PR #2013 Jordan–Wigner Majorana convention;
- the parity-preserving logical restriction of gamma_3 gamma_4;
- the reflection inverse relation;
- the non-identification of the GEOM-BB-31 exchange with that reflection;
- the exact logical-fibre leakage of Clifford multiplication by Xi_bino.

The note itself contains no mathematical certificate. The executable certificate is
`scripts/audit_geom_naressi_30_majorana_bb31_holonomy_bridge.py`, with regression tests in
`tests/test_geom_naressi_30_majorana_bb31_holonomy_bridge.py`.
