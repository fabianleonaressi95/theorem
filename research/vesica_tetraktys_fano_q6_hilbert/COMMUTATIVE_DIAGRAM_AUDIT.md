# Vesica–Tetraktys–Fano–Q6: commutative-diagram audit

**Status:** consolidation specification and finite combinatorial control.  
**Epistemic labels:** `PROVED`, `EXACT`, `OBSTRUCTED`, `CONDITIONAL`, `OPEN`.

## 1. Purpose

This audit places four objects in one diagram without turning visual resemblance
into a mathematical map:

1. the Vesica Piscis and its metric/incidence observables;
2. the classical Euclidean Tetraktys, the triangular lattice
   \(T_4=\{(i,j,k)\in\mathbb N^3:i+j+k=3\}\);
3. the projective plane \(PG(2,2)\), with points the seven nonzero vectors
   of \(\mathbb F_2^3\) and lines \(\{a,b,a+b\}\);
4. \(Q_6=\mathbb F_2^3\times\mathbb F_2^3\).

The purpose is not to force a single generative chain. It is to state which
arrows are defined, which commute, and which remain obstructed or open.

## 2. Diagram with epistemic status

```text
             VESICA PISCIS
      metric geometry + eye-specific
         binary observables
                   |
                   | conditional completion:
                   | three independent bits/channel
                   v
           F_2^3 (per channel)
                   |
                   | exact projectivization:
                   | nonzero vectors / F_2^*
                   v
              PG(2,2)
             FANO PLANE
                   |
                   | exact Cartesian product
                   | of two independent copies
                   v
       Q6 = F_2^3 x F_2^3
           1 + 7 + 7 + 49

 CLASSICAL TETRAKTYS T_4 (10 points)
                   |
                   | Euclidean collinearity
                   v
       120 seven-point subsets checked
             ZERO FANO CONFIGURATIONS
                   X
       no classical T_4 -> PG(2,2) arrow
```

The upper chain is not a theorem that the Vesica itself canonically supplies
three independent bits. The binary completion is conditional on the explicit
choice and independence of three eye-specific observables. The earlier
Vesica/binary-completion audit (#1427) records a canonical sphere-membership
candidate for one observable and identifies the need for genuinely distinct
predicates per eye; it does not license a universal physiological claim.

The lower branch is a negative result and must remain visible. The exhaustive
classical Tetraktys audit (#1353) checks all 120 seven-subsets and finds no
Fano configuration under its Euclidean lattice collinearity relation.
Therefore the Euclidean Tetraktys is not a Fano plane and does not generate
one by selecting seven of its ten points.

## 3. What actually commutes

### 3.1 Fano incidence

For nonzero \(a,b\in\mathbb F_2^3\), \(a\ne b\), the unique line through
them is \(\{a,b,a+b\}\). This gives seven points, seven lines, three
points per line, and one line through each pair.

### 3.2 Fano pair to Q6

Let \(V=\mathbb F_2^3\). The product set \(V\times V\) partitions by
zero/nonzero status:
[
V\times V =
\{(0,0)\}\sqcup ((V\setminus\{0\})\times\{0\})
\sqcup (\{0\}\times(V\setminus\{0\}))
\sqcup ((V\setminus\{0\})\times(V\setminus\{0\})).
]
Hence the exact cardinality profile is \(1+7+7+49=64\).
The two Fano factors are independent; the mixed block is their Cartesian
product, not a third Fano plane.

### 3.3 The Tetraktys obstruction

The classical Tetraktys is the affine triangular lattice of ten points.
Its collinearity relation is not the projective incidence relation of
\(PG(2,2)\). The zero-result from #1353 is retained as a permanent control:
no relabelling of a seven-point subset can make its inherited collinear
triples satisfy the Fano axioms.

This does not rule out a *different*, explicitly enriched algebraic object
built from Tetraktys data. Such an enrichment would be a new construction,
not an identification of the classical Tetraktys with Fano.

## 4. Vesica: the exact boundary

The established abstract Vesica incidence control has four canonical
vertices and graph \(K_4-e\). This is not a seven-point projective plane.
The proposed bridge is therefore an observable/completion map, not a
point-identification with Fano.

A valid completion must specify, for each channel, three Boolean observables
\(b_1,b_2,b_3\), prove that the resulting map to \(\mathbb F_2^3\) is
injective on the intended domain (or state its quotient), and prove that the
two channel maps are genuinely independent. Shared or complementary
observables do not suffice. Only after these conditions are met can the
Fano incidence be pulled back to the completed labels.

The Vesica-to-Tetraktys geometric relation remains OPEN unless a concrete map,
domain, codomain, and invariant-preservation theorem are supplied.

## 5. Commutative squares to test

| Square | Status | Required certificate |
|---|---|---|
| Vesica observables → binary labels → Fano incidence | CONDITIONAL | three independent bits per channel; incidence pullback |
| Tetraktys → inherited collinearity → Fano axioms | OBSTRUCTED | exhaustive zero-subset certificate (#1353) |
| two Fano vector spaces → Cartesian product → Q6 partition | EXACT | explicit bijection and 1+7+7+49 count |
| Vesica → Tetraktys → Q6 versus Vesica → binary completion → Q6 | OPEN | explicit maps and equality of composites |

A diagram is called commutative only when two paths have the same domain and
codomain and their composite functions are proved equal. A visual juxtaposition
or a matching cardinality is not commutativity.

## 6. Reproduction and artifacts

Run:

```bash
python3 scripts/audits/vesica_tetraktys_fano_q6_commutative_audit.py
```

The script uses only the Python standard library and writes
`audits/VESICA_TETRAKTYS_FANO_Q6_COMMUTATIVE.json`. It independently checks
the finite Tetraktys subset obstruction, Fano incidence axioms, and Q6
cardinality partition. The Vesica \(K_4-e\) item is a stated graph-level
control, not a reconstruction of metric coordinates.

## 7. References within this repository

- PR #1353 — exhaustive negative result: classical Tetraktys → Fano.
- PR #1427 — Vesica / binary completion / Fano / Q6 audit; three independent
  eye-specific observables per channel are the completion requirement.
- PR #1636 — Fano–Hilbert representation and two-sector Q6 extension; the
  GAP bridge and composition-factor claims remain subject to that PR's
  explicit replay/provenance caveats.

## 8. Final epistemic ledger

- **EXACT:** Fano incidence on \(\mathbb F_2^3\setminus\{0\}\).
- **EXACT:** \(Q_6=\mathbb F_2^3\times\mathbb F_2^3\), partition
  \(1+7+7+49=64\).
- **OBSTRUCTED:** classical Euclidean Tetraktys seven-subset realization
  of Fano, under inherited Euclidean collinearity.
- **CONDITIONAL:** Vesica-to-\(\mathbb F_2^3\) completion from three
  independent eye-specific Boolean observables per channel.
- **OPEN:** Vesica-to-Tetraktys geometric map; global geometric commutativity;
  any PSU/Anti-Twin physical interpretation.
