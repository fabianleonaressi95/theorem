# T333 — Fixed scalar witness persistence along M_T

## Objective

T332 chooses a maximum-separation entry independently at each sampled
parameter. That is useful for a finite sweep but does not identify one
persistent scalar function of the branch parameter. T333 freezes the
matrix, row, column, and hinge-label pair selected at r=1/4, then evaluates
that exact same entry along the physical interval.

## Construction

- Reference: the fixed M_O 24-hinge-line invariant package.
- Anchor: r=1/4, using T332's maximum witness only to select the entry.
- Continuation: keep the selected matrix key and row/column indices fixed.
- Grid: 101 equally spaced points in (0,1/2), excluding endpoints by 1e-5.
- At each point, record both scalar entries, their absolute difference, and
  the internal hinge point/axis consistency gap.

This avoids silently changing the witness when the pointwise argmax changes.

## Important limitation

T324 reconstructs and aligns the M_T poses with floating-point geometry and
a Kabsch/SVD frame alignment. Consequently this is **not** a symbolic formula
in r, nor an interval-arithmetic certificate. Passing all 101 points would
establish only a denser NUMERIC fixed-witness sweep. The exact signed
parameterization in T312 does not automatically make the globally aligned
hinge-point distances algebraic in a simple closed form: the chosen
body-frame gauge and SVD alignment must first be eliminated or controlled.

## Epistemic status

- EXACT: fixed witness identity and finite incidence bookkeeping.
- NUMERIC: one fixed scalar entry on a 101-point grid.
- OPEN: closed-form expression for that scalar, exact zero analysis, a
  continuous interval lower bound, and global component connectivity.

Run:

`python scripts/audits/t333_fixed_witness_persistence.py`


## CI correction

The first GitHub Actions run stopped before executing the audit because the
script directory, rather than the repository root, was on Python's import
path. T333 now adds the repository root explicitly, matching the established
T332/T329/T331 audit convention. This is an execution-path fix, not a change
to the mathematical test. The rerun must still complete before any PASS claim.
