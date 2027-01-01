# GEOM-BB-20 — Quaternionic Q8 lift and the central Z2 Bianchi correction on Q6

**Parent:** GEOM-BB-19 / PR #2022.  
**Branch:** `research/q6-quaternion-q8-central-bianchi-v01`.  
**Scope:** exact SU(2) lift of the Fano-V4 Q6 connection, its cubical obstruction, and a central 2-cochain that cancels it.

## 1. Why the quaternionic lift is the next natural step

The three nonidentity elements of the Fano-line Klein group are the SO(3) half-turns about the three coordinate axes. Their lifts to SU(2) are the Hamilton units
[
i,quad j,quad k,qquad i^2=j^2=k^2=-1,quad ij=k,quad ji=-k.
]
Thus the commuting (V_4subset SO(3)) lifts not to an abelian subgroup but to the quaternion group
[
Q_8={pm1,pm i,pm j,pm k}subset SU(2).
]
The adjoint projection (SU(2)	o SO(3)) sends the central pair ({pm i}), ({pm j}), ({pm k}) to the three half-turns. In particular ([i,j]=[j,k]=[k,i]=-1). This is a genuine non-Abelian lift, not merely a vertexwise conjugate of the original V4 connection.

## 2. Lift the existing edge rule

Keep the exact GEOM-BB-19 cubical edge rule and replace the three V4 half-turns in each channel by (i,j,k):
[
widetilde U_d(x)=
egin{cases}
q_d^{,x_{mathrm{next}(d)}} & d	ext{ belongs to the channel},\
1 & 	ext{otherwise},
end{cases}
qquad (q_0,q_1,q_2)=(i,j,k),
]
with the same cyclic next-axis convention in the right channel. The projection of this link field under (mathrm{Ad}) is exactly the old SO(3) link field.

## 3. Exact obstruction: the lifted cubical Bianchi product

Use the same outward-oriented six-face convention and common-basepoint transport as GEOM-BB-19, but now multiply in the noncommutative group (Q_8). Exhaustive enumeration of the 320 channel/cube pairs gives:
- 304 products equal (+1);
- 16 products equal (-1);
- the 16 defects are precisely the eight 012-cubes in the left channel and the eight 345-cubes in the right channel.

So the SO(3) Bianchi identity does not lift unchanged to Q8. Its failure is central, and is invisible after projection to SO(3). This is the discrete central (Z_2) obstruction exposed by the quaternionic lift.

## 4. Explicit central 2-cochain correction

Introduce a central plaquette factor (B_{ab}(x)in{pm1}subset Q_8):
[
B_{01}(x)=(-1)^{x_2},qquad
B_{34}(x)=(-1)^{x_5},qquad
B_{ab}(x)=+1quad	ext{otherwise}.
]
Correct each lifted face holonomy by (widetilde P_{ab}(x)mapsto
widetilde P_{ab}(x)B_{ab}(x)). Since (B) is central, this correction commutes with all Q8 transport and preserves face gauge covariance. Its cubical coboundary is (-1) on each channel-internal 3-cube and (+1) on every mixed cube. It therefore cancels the 16 central defects exactly.

The audit verifies all 320 corrected channel/cube Bianchi products equal (+1). It also checks 24 vertex-dependent Q8 gauge samples:
- 9,216 edge-link covariance checks;
- 11,520 face-holonomy covariance checks;
- 46,080 common-basepoint face-transport checks;
- 7,680 corrected cubical Bianchi checks.

## 5. BBGN torsion compatibility

The quaternionic links act on each real three-dimensional channel through the adjoint representation. Every adjoint action has determinant (+1), so it preserves each channel volume form and hence
[
H=mathrm{vol}_L-mathrm{vol}_R.
]
Channel exchange remains odd: (Hmapsto-H). Thus the correction is central in the spin lift and does not alter the BBGN 3-form in the vector representation.

## 6. Reproduction

```bash
python scripts/audit_q6_quaternion_q8_central_bianchi.py
python -m unittest tests.test_q6_quaternion_q8_central_bianchi -v
```

## 7. Epistemic ledger

| Claim | Status |
|---|---|
| Q8 is the non-Abelian SU(2) lift of the Fano V4 subgroup | **EXACT_CERTIFICATE** |
| The uncorrected lift has exactly 16 central (-1) cube defects | **EXACT_CERTIFICATE** |
| The displayed central Z2 2-cochain cancels every defect | **EXACT_CERTIFICATE** |
| Corrected cubical Bianchi on all 160 cubes in both channels | **EXACT_CERTIFICATE** |
| Vertexwise Q8 gauge covariance of the corrected construction | **EXACT_CERTIFICATE** |
| Compatibility with the adjoint BBGN 3-form (H) | **EXACT_CERTIFICATE** |
| Extension of the gauge group from Q8 to binary octahedral (2O) | **OPEN** |
| Full GL(3,2) equivariance of the lifted cubical axis labelling in one fixed Q6 chart | **OPEN** |
| Chain-level identification with B7 T381 torsion | **OPEN** |

**Interpretation:** GEOM-BB-19's V4 connection admits a quaternionic spin lift, but the lift remembers a central sign that the SO(3) model cannot see. The explicit (Z_2) plaquette 2-cochain restores the cubical Bianchi identity. This supplies a concrete, testable bridge from the Fano-line construction to quaternionic spin geometry without claiming a continuum or B7 equivalence.
