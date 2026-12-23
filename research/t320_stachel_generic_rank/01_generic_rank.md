# T320 — Generic exact rank of the Stachel HEUREKA Jacobian

## Purpose

This audit upgrades the pointwise rank question to the rational-function field \(\mathbb Q(t)\) on the octahedral Stachel branch \(M_O\). It reconstructs the full 120-by-120 instantaneous Jacobian of eight triangular panel bodies, twelve DAP bodies, and 24 panel–DAP revolute incidences.

## Polynomial normalization

Write \(q(t)=3t^2-3t+1\). In the source reconstruction, physical coordinates contain the common factor \(1/\sqrt{2q(t)}\). Multiplying each body's three angular-velocity columns by \(\sqrt{q(t)}\), multiplying the point-constraint rows by 3, and choosing an integer basis of the plane perpendicular to each panel normal produces a polynomial matrix. All these operations are invertible for real \(t\), since \(q(t)>0\).

For a face label \(s=(s_x,s_y,s_z)\), its outward normal is proportional to
\[
n_s=(s_y s_z,s_x s_z,s_x s_y).
\]
The two angular rows use the integer perpendicular vectors
\[
q_1=(0,s_xs_y,-s_xs_z),\qquad
q_2=(-2,s_xs_y,s_xs_z).
\]
For an octahedron edge indexed by coordinates \(i<j\) and signs \(s_i,s_j\), the DAP point has edge parameter \(e=t\), except \(e=1-t\) for the \((0,2)\) family; its unnormalized coordinates are \((1-e)s_i\) in coordinate \(i\) and \(e s_j\) in coordinate \(j\). The panel centroid in the same normalization is \(s/3\).

## Exact computation

The script uses SymPy's exact polynomial domain and fraction field to compute
\[
\operatorname{rank}_{\mathbb Q(t)}J(t).
\]
It extracts a nonzero maximal minor and factors its determinant over \(\mathbb Q\). It also computes exact ranks at five rational parameter values.

## Important interpretation of exceptional values

The zeros of one selected maximal minor are **candidate** exceptional values only. At such a zero, another maximal minor may remain nonzero, so the full Jacobian rank need not drop. A complete exceptional locus requires the gcd of all maximal minors (the maximal determinantal divisor), or an equivalent exact determinantal-ideal computation. The script does not claim that the roots of its displayed minor are the complete singular set.

## Reproduction

    python scripts/audits/t320_stachel_generic_jacobian_rank.py

CI installs SymPy and runs the exact audit. No Lean is involved.

## Epistemic labels

- **EXACT_GENERIC_RANK:** rank over \(\mathbb Q(t)\), as reported by the script.
- **EXACT_SPECIALIZATIONS:** rational sample ranks.
- **CANDIDATE_EXCEPTIONAL_SET:** roots of the selected maximal minor only.
- **OPEN:** complete determinantal divisor and full exceptional rank-drop locus; nonlinear continuation through singular strata; complete \(M_O\)-to-\(M_T\) finite mechanism path.
