# GEOM-BB-29 — T381 / Q8-Q6 coefficient and parity bridge

**Parent:** GEOM-BB-28 / PR #2033.  
**Branch:** `research/t381-q8-q6-coefficient-parity-bridge-v01`.

## 1. Recovering the actual T381 operator

T381 is the exact Fano–Singer reduction of the T380 B7 axial coframe torsion, not an unspecified differential operator. Its input is
[
t_+=rac{arepsilon}{7}{f1}_7,qquad
t_-=-rac{arepsilon}{7}{f1}_7,
]
and its Fano incidence matrix (M), for (D={0,1,3}subsetmathbb Z/7), satisfies
[
MM^T=M^TM=2I+J,quad M{f1}=M^T{f1}=3{f1},quad MR=RM.
]
Thus
[
Mt_+=rac{3arepsilon}{7}{f1},qquad
Mt_-=-rac{3arepsilon}{7}{f1}.
]
The uniform axial torsion is the Singer-trivial mode; it lies in the eigenvalue-9 channel of (M^TM). T381 also proves a no-go: T380 changes the solder/coframe 1-cochain while leaving the scalar coboundary, inner products and rotational connection unchanged, so the ordinary scalar Hodge Laplacian is unchanged. A torsion-sensitive Bochner-Weitzenböck formula requires a separately specified nontrivial metric connection/contorsion.

## 2. A precise coefficient reduction

For fixed (arepsilon
e0), define the axial lattice
[
L_arepsilon=rac{arepsilon}{7}mathbb Z e_z
]
and the additive homomorphism
[
r_arepsilon:L_arepsilon	omathbb F_2,qquad
r_arepsilon!left(nrac{arepsilon}{7}e_zight)=nmod2.
]
This is well-defined for every nonzero rational (arepsilon). It sends all four T380/T381 cap amplitudes
[
+arepsilon/7, -arepsilon/7, +3arepsilon/7, -3arepsilon/7
]
to (1inmathbb F_2). The north and south cap totals are each odd in this lattice, while their sum is even:
[
r_arepsilon(arepsilon e_z)+r_arepsilon(-arepsilon e_z)=1+1=0.
]
The reduction is exact, but depends on fixing the physical scale/lattice (L_arepsilon); it is not a canonical reduction of all of (mathbb R^3) to (mathbb F_2).

## 3. Comparison with the Q8 obstruction on Q6

GEOM-BB-28 constructs a simplicial subdivision cochain model for the Q8 central face defect and verifies its cubical pushforward. T386.7 sends the weighted B7 fundamental class to
[
z=partial c_{012}-partial c_{345}.
]
For all eight normalized sections (s:V_4	o Q_8), GEOM-BB-28 verifies
[
langleareta_s,zangle=0inmathbb F_2.
]
Therefore the normalized T380/T381 axial cap reduction and the Q8 obstruction have the same **global parity cancellation** on the B7 fundamental-class image.

This is a global pairing comparison only. It does not identify the individual seven northern and seven southern B7 face values with individual Q6 square values, and does not construct a local facewise cochain map.

## 4. Restricted factor-two obstruction in the existing T386.7 representative

The T386.7 chain map is rational: (F_2(U_0)=z/2), (F_2(L_0)=z/2). This half is forced if the selected anti-invariant target line is required to receive the primitive fundamental image (z).

Indeed, since pole exchange sends (U_0mapsto-L_0) and block exchange sends (zmapsto-z), an exchange-equivariant map with
[
F_2(U_0)=a z,qquad F_2(L_0)=a z
]
sends the fundamental cycle contribution (U_0+L_0) to (2a z). If the map is integral, (ainmathbb Z), so the coefficient is even. It cannot equal the primitive coefficient 1. T386.7 chooses (a=1/2).

Consequently this particular rational chain map does **not** reduce modulo 2 and does not induce the desired (mathbb F_2) cochain pullback. This is an obstruction only for this particular representative and the extra ansatz that both cap images lie in the line Qz. It is not a general obstruction to an integral B7→Q6 chain map. GEOM-BB-30 constructs an integral exchange-equivariant map by sending the two caps to the separate cycles c_L and -c_R, whose sum is the primitive z.

## 5. Status

- **EXACT_CERTIFICATE:** T381 Fano–Singer input/output and invariant uniform mode.
- **EXACT_CERTIFICATE:** axial lattice reduction (L_arepsilon	omathbb F_2) for (arepsilon
e0).
- **EXACT_CERTIFICATE:** zero global parity pairing on (z) for all eight Q8 sections.
- **RESTRICTED_NO_GO:** the particular T386.7 representative with both cap images z/2 cannot be reduced mod 2; the full integral chain-map problem is solved by GEOM-BB-30.
- **OPEN:** a local/integral B7-to-Q6 chain map with a compatible coefficient system; a facewise map from the seven Fano cap amplitudes to Q6 square defects; a genuine torsion-sensitive Cartan/Bochner operator intertwiner.

## 6. Reproduction

```bash
python scripts/audits/t381_q8_q6_coefficient_parity_bridge.py
python -m unittest tests.test_t381_q8_q6_coefficient_parity_bridge -v
```
