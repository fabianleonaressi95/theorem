# Q6: exact antipodal deck-parity decomposition of cellular homology

## Scope

This audit splits the cellular chain complex of the 2-skeleton of the
6-cube under the geometrically reconstructed antipodal involution. The
antipode is obtained from the archived immersion by minimizing
\(\|X_v+X_w\|\); it is not assumed to be the binary complement
\(v\mapsto63-v\).

The cellular complex has dimensions
\[
(C_0,C_1,C_2)=(64,192,240).
\]
The deck involution acts freely on vertices, edges, and square faces, and
commutes with both cellular boundary maps. Over \(\mathbb Q\), because
2 is invertible, the chain complex splits into its two parity sectors:
\[
C_*(Q_6;\mathbb Q)=C_*^+\oplus C_*^-.
\]
Each sector has chain dimensions \((32,96,120)\).

## Exact target decomposition

The audit was executed against the archived A13 bundle on 26 December 2026. `py_compile` passed and pytest reported `1 passed in 1.62s`. The resulting JSON report is committed alongside the script. The computed values are the exact ranks and Betti numbers listed below; all declared checks passed.\n\nThe audit script constructs signed cellular permutation matrices
\(P_0,P_1,P_2\), parity-adapted integral bases, and the restricted
boundary matrices. It computes ranks over \(\mathbb Q\) exactly with
SymPy and checks all chain identities over the integers.

The expected certificate is:

| Sector | rank \(\partial_1\) | rank \(\partial_2\) | \((b_0,b_1,b_2)\) |
|---|---:|---:|---:|
| Deck-even \(+\) | 31 | 65 | \((1,0,55)\) |
| Deck-odd \(-\) | 32 | 64 | \((0,0,56)\) |
| Sum | — | — | \((1,0,111)\) |

Thus the second homology decomposes as
\[
H_2(Q_6;\mathbb Q)=H_2(Q_6;\mathbb Q)^+
\oplus H_2(Q_6;\mathbb Q)^-,
\qquad 111=55+56.
\]

The deck-even sector is the invariant homology of the quotient. The
deck-odd sector is the homology with the rank-one sign local system
associated with the antipodal double cover. The latter agrees with the
previous independent sign-local-system audit.

## Epistemic status

- **EXACT_INTEGER_CERTIFICATE (PASS, executed):** geometric
  antipode involution, free cellular deck action, signed cellular action,
  equivariance of boundaries, \(\partial_1\partial_2=0\), and parity
  preservation.
- **EXACT_RATIONAL_RANKS (PASS, executed):** ranks and Betti
  numbers of both parity sectors, including \(b_2^+=55\) and
  \(b_2^-=56\).
- **CONSISTENCY_CHECK:** the sum recovers \((b_0,b_1,b_2)=(1,0,111)\)
  and Euler characteristic 112.
- **OPEN:** integral torsion analysis via Smith normal form is not included.
  Nor does this compute cohomology for the archived rank-two SU(2)
  connection: its face holonomies are nontrivial, so the associated
  covariant derivative is not in general a cochain differential.

## Reproduction

Set `Q6_RGS_PSU_BUNDLE` to the archived
`A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip` and run:

```bash
python q6_antipodal_deck_parity_audit.py \
  --bundle "$Q6_RGS_PSU_BUNDLE" \
  --out q6_antipodal_deck_parity_report.json

pytest -q test_q6_antipodal_deck_parity_audit.py
```

The test is deliberately skipped when the archive path is not supplied;
a skip is not a verification.
