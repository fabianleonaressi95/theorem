# T261 — Kristall Unified Arithmetic–Geometric–Spectral Framework (first module)

**Status:** first T261 module. It registers the recovered arithmetic/geometric dependencies and certifies only exact finite/arithmetic identities. Analytic zeta, Davenport–Heilbronn, Hecke, Epstein and Q6 operator bridges remain consumed/open unless their own certificates say otherwise.

## Certified here

- Eisenstein sector `Z[omega]`, `omega^2+omega+1=0`: `N(1-omega)=3`, `N(2-omega)=7`, and `7=(2-omega)(2-omega^2)`.
- Gaussian check: `N(1+i)=2` for the `sqrt2` sector.
- Pentagonal/Dirichlet-mod-5 finite identities: the quartic character `chi` is multiplicative mod 5 and `chi^4` is trivial on units; `sqrt5` enters the Davenport–Heilbronn angle formula numerically.
- Q6 product partition `1+7+7+49` with edge-count table summing to 192.
- Zeckendorf Candidate Z: eight valid length-4 strings are bijective onto `{0,...,7}`; preserved warning that this candidate reduces to binary encoding `8a+b`.

## Registered, not duplicated

- T077/T078 zeta/barycentric/spectral bridges.
- S009 Dedekind eta / Weber class invariant and S010 Dirichlet eta/Lambert/quadratic zeta.
- Davenport–Heilbronn kappa fields, de Aquino bridge and mod-7 character audits.
- Vesica–Eisenstein–C6–kappa7 bridge and its exact audit test.
- Zeckendorf nontautological map, Leibniz sectors and Zernike/Hodge bridge.

## Explicitly open

Epstein zeta family, Hecke characters for `Q(sqrt(-3))`, Davenport–Heilbronn functional equation/zero distribution, a common operator linking Kristall and Q6, and global 600-cell equivariance.

## Reproduction

```bash
python3 scripts/audit_t261_kristall_arithmetic.py
python3 scripts/audit_t261_consumed_dependencies.py
python3 -m unittest tests.test_t261_kristall_arithmetic tests.test_t261_consumed_dependencies -v
```

Outputs: `research/T261_KRISTALL_ARITHMETIC_FOUNDATION.json` and `research/T261_CONSUMED_DEPENDENCIES.json`.
