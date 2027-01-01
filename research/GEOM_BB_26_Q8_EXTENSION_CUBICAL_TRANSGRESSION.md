# GEOM-BB-26 — Q8 extension transgression to the Q6 cubical complex

**Parent:** GEOM-BB-25 / PR #2029.  
**Branch:** `research/q6-extension-cubical-transgression-v01`.  
**Scope:** construct an explicit central 2-cochain from the Q8 extension on each Q6 square, compare its cubical coboundary with the Q8 Bianchi defect, and solve the residual cochain difference exactly.

## 1. Why this is not an ordinary pullback

The central extension
[
1	o C_2	o Q_8	o V_4	o1
]
defines a nonzero class in (H^2(BV_4;C_2)). The Q6 projected edge field is not being assumed flat, so it does not automatically define a classifying map (Q6	o BV_4). We therefore do **not** claim an ordinary pullback in cohomology.

Instead, choose the section (s(1)=1,s(i)=i,s(j)=j,s(k)=k). For each oriented square, let (H_{Q8}(square)) be its exact lifted face holonomy and let (overline H(square)in V_4) be its projection. Define the central discrepancy
[
eta(square)=H_{Q8}(square),s(overline H(square))^{-1}in C_2.
]
This is the square-level transgression of the extension factor set along the ordered edge lifts.

## 2. The cubical obstruction identity

The audit verifies, on every cube and both channels,
[
d_{square}eta=mathcal O_{Q8},
]
where (mathcal O_{Q8}) is the raw central Q8 Bianchi 3-defect. It also verifies
[
d_{square}B=mathcal O_{Q8}.
]
The complete counts are:
- 160 cubes, checked in both channels: 320 raw Bianchi comparisons;
- 16 raw central (-1) defects, 304 identities;
- (deta=dB) on all 160 geometric cubes;
- (eta) is nontrivial on 48 faces; the prescribed (B) is nontrivial on 16 faces.

Thus (eta B^{-1}) is a closed cubical 2-cochain. The full Q6 cubical complex is contractible, but rather than relying only on that topological fact, the audit solves the finite boundary system explicitly.

## 3. Exact cochain comparison

Over (mathbb F_2), the edge-to-square coboundary matrix has rank 129. A deterministic exact elimination produces a 1-cochain (A), supported on 64 of the 192 edges, satisfying all 240 equations
[
oxed{eta B^{-1}=dA.}
]
Equivalently,
[
oxed{eta=B,dA,qquad deta=dB=mathcal O_{Q8}.}
]
This is the precise chain/cochain-level bridge: the extension-derived square transgression and the previously found Q6 plaquette correction are two trivializations of the same cubical 3-obstruction, differing by an explicit 1-cochain coboundary.

Crucially, neither (eta) nor (B) is closed, so we do **not** write ([eta]=[B]) in (H^2). The exact statement is the cochain identity above.

## 4. Epistemic ledger

| Claim | Status |
|---|---|
| Q8 extension-derived face transgression (eta) is central | **EXACT_CERTIFICATE** |
| (deta) equals raw Q8 Bianchi defect | **EXACT_CERTIFICATE** |
| (dB) equals the same cubical 3-defect | **EXACT_CERTIFICATE** |
| (eta B^{-1}=dA), all 240 faces | **EXACT_CERTIFICATE** |
| Ordinary classifying-map pullback for the non-flat V4 field | **NOT CLAIMED** |
| Section-independent canonical transgression | **OPEN** |
| B7 T381 chain-level torsion equivalence | **OPEN** |

## 5. Reproduction

```bash
python scripts/audit_q6_extension_cubical_transgression.py
python -m unittest tests.test_q6_extension_cubical_transgression -v
```
