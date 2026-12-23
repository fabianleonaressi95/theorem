# T353 — Frozen and independently rechecked integral section

T353 archives the complete 15x9 integer witness printed by the successful
T352 GitHub Actions run. It prevents the result from existing only inside a
transient CI log.

The frozen certificate is `certificate.json`. Its source is T352 PR #1887,
head commit `8cf489bf7663f6d6e70cc944e7e6f52a3b8e4aeb`.

The regression test reconstructs the integral right inverse from the
certificate coordinates and the exact Smith-parametrized pairing data:

```
R = R0 + K C
P R = I_9
M vec(C) = b
```

Here the 135 rows of `M vec(C) = b` encode the entries of the reflection
intertwining identity for (s(k)=-k+1\pmod {12}). The test checks the frozen
matrix against a fresh reconstruction, checks integrality, and checks both
defining identities exactly over the integers.

T352 already reports Smith rank 26 and a successful transformation-bearing
Smith solve. T353 freezes and independently regression-checks the resulting
witness; it does not claim to add a new classification theorem.

Labels: **EXACT_CERTIFICATE** for the explicit section in this fixed integral
model. No merge is performed.
