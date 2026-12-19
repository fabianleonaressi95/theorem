# T148 — Curvature of the original archived Q6 SO(3)/SU(2) connection

**Classification:** numerical audit of the original archived link matrices; exact finite enumeration of the 240 Q6 coordinate squares.  
**Status:** implementation added; numerical outcome remains **OPEN pending execution against the tracked NPZ archive**. No curvature value is asserted in this document before the audit runs.

## 1. Question

T143-B established that the archived link matrices are Anti-Twin equivariant and that the 240 coordinate-square holonomies are Anti-Twin invariant. That statement does not determine whether an individual face holonomy is the identity. T148 measures the face curvature directly.

## 2. Input and method

The script reads, without replacing or reconstructing them, the arrays `edges`, `R_SO3`, and `U_SU2` from `data/psu_fibre_connection_matrices.npz`.

The 240 faces are generated from the six binary coordinate directions: choose two directions and fix the other four bits. The oriented product uses the T143-B column-vector convention.

For each face holonomy:
[
H_f^{(3)}=R_{e_4}R_{e_3}R_{e_2}R_{e_1},qquad
H_f^{(2)}=U_{e_4}U_{e_3}U_{e_2}U_{e_1}.
]
The reported principal angles are
[
	heta_f^{SO(3)}=arccos!left(rac{operatorname{tr}H_f^{(3)}-1}{2}ight),
quad
alpha_f^{SU(2)}=arccos!left(rac{operatorname{Re}operatorname{tr}H_f^{(2)}}2ight).
]
The projective SU(2) angle is (min(alpha_f,pi-alpha_f)), because the double cover identifies the central elements (+I) and (-I). The audit keeps the SU(2) lift angle as a separate observable and explicitly counts (-I) faces.

## 3. Anti-Twin check

For each square (f), its image (p(f)) is obtained by XOR 7 on all four vertices. The script compares the original archived holonomy matrices directly:
[
|H_{p(f)}^{SO(3)}-H_f^{SO(3)}|_F,qquad
|H_{p(f)}^{SU(2)}-H_f^{SU(2)}|_F.
]
It also compares the conjugacy-class angles and checks the double-cover relation
[
	heta_f^{SO(3)}=2min(alpha_f^{SU(2)},pi-alpha_f^{SU(2)}).
]

## 4. Output and interpretation

The JSON report gives, separately for SO(3), SU(2) lift, and projective SU(2), the number of flat faces and the minimum, median, mean, maximum, and RMS angle. It also gives Anti-Twin residuals and sample face angles.

- **SO(3) non-flat:** at least one principal angle is larger than tolerance.
- **SU(2) lift non-identity:** at least one lift angle is larger than tolerance.
- **SU(2) projectively non-flat:** at least one projective angle is larger than tolerance.
- A face with SU(2) holonomy (-I) is lift-nontrivial but projectively flat and SO(3)-flat. The report does not conflate these cases.

Reproduction:
```bash
python scripts/audit_t148_original_q6_plaquette_curvature.py \
  --fibre data/psu_fibre_connection_matrices.npz \
  --out T148_original_q6_plaquette_curvature.json
python -m pytest -q tests/test_t148_original_q6_plaquette_curvature.py
```

The test suite checks angle conventions, the SU(2) double-cover relation on a controlled rotation, the central (-I) distinction, and summary counts. The archive-level numerical claims remain **OPEN** until the script has actually run on the original NPZ.
