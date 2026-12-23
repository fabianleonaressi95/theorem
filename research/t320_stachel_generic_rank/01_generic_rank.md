# T320 — Exact constant rank of the Stachel HEUREKA Jacobian

## Result

The full 120-by-120 instantaneous revolute constraint matrix for the 20-body Stachel \(M_O\) construction has exact generic rank
\[
\operatorname{rank}_{\mathbb Q(t)}J(t)=113,
\qquad \dim_{\mathbb Q(t)}\ker J(t)=7.
\]

The audit now computes two distinct maximal minors. If their determinant gcd is 1, the rank is exactly 113 at every specialization \(t\), not merely generically. The script makes this final claim conditional on its exact gcd result and fails the workflow if the gcd is nonconstant.

## Matrix construction

The mechanism has eight triangular panel bodies, twelve DAP bodies, and 24 panel–DAP revolute incidences. Each incidence contributes three point-velocity constraints and two angular constraints, yielding 120 rows and 120 body-twist coordinates.

Let \(q(t)=3t^2-3t+1\), which is positive for all real \(t\). The source reconstruction has common spatial scale \(1/\sqrt{2q(t)}\). Multiplying translational twist columns by \(\sqrt2\), angular twist columns by \(\sqrt{q(t)}\), and point-constraint rows by 3 produces a polynomial matrix with unchanged rank for every real parameter.

For a face \(s=(s_x,s_y,s_z)\), the outward normal is proportional to
\[
n_s=(s_y s_z,s_x s_z,s_x s_y).
\]
The two angular rows use
\[
q_1=(0,s_xs_y,-s_xs_z),\qquad
q_2=(-2,s_xs_y,s_xs_z),
\]
which are independent and perpendicular to \(n_s\).

For each octahedron edge indexed by \(i<j\) and signs \(s_i,s_j\), its DAP point has edge parameter \(e=t\), except \(e=1-t\) for the \((0,2)\) family. Its unnormalized coordinates are \((1-e)s_i\) in coordinate \(i\) and \(e s_j\) in coordinate \(j\); the panel centroid in the same normalization is \(s/3\).

## Constant-rank certificate

The script performs exact arithmetic over the rational-function field \(\mathbb Q(t)\), obtaining the generic rank \(r\). It then extracts two distinct \(r\times r\) minors \(D_1(t)\) and \(D_2(t)\), and computes
\[
g(t)=\gcd(D_1(t),D_2(t))\in\mathbb Q[t].
\]

If \(g(t)=1\), Bézout's identity implies that \(D_1,D_2\) have no common zero, even over the algebraic closure. Thus at every specialization at least one \(r\)-minor is nonzero, giving rank at least \(r\). Since generic rank \(r\) means every \((r+1)\)-minor is identically zero, every specialization has rank at most \(r\). Therefore the specialized rank is exactly \(r\) for every \(t\).

The audit also checks exact rational specializations at \(t=0,1/4,1/3,1/2,2/3,3/4,1\).

## Reproduction

    python scripts/audits/t320_stachel_generic_jacobian_rank.py

CI installs SymPy 1.14.0 and runs the exact audit.

## Epistemic labels

- **EXACT_GENERIC_RANK:** rank over \(\mathbb Q(t)\).
- **EXACT_CONSTANT_RANK:** established for all specializations if the two-minor gcd is 1.
- **OPEN:** the nonlinear global \(M_O\)-to-\(M_T\) finite mechanism path, continuation through singular strata of the full configuration variety, and physical/CAD tolerances.
