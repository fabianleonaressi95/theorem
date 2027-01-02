# GEOM-NARESSI-31 — Cubical orientation density from the Fano–Q6 coframe channels

## 1. Motivation

GEOM-NARESSI-30 gives the exact vanishing of the alternating projection of the ordered third-order Green tensor. The Green response therefore does not generate an orientation pseudoscalar. The next candidate must come from the geometric coframe soldering itself, not be inferred from the symmetric Green polynomial.

GEOM-NARESSI-19/20 define three edge cochains on the B-fibres of \(Q_6=Q_3^A\square Q_3^B\):
\[
c_i((a,b),(a,b+e_j))=\chi_i(a)=2a_i-1,
\qquad i,j\in\{0,1,2\}.
\]
All other edges are assigned zero.

## 2. Cubical top-degree observable

Orient each B-cube by the ordered frame \((e_3,e_4,e_5)\). For the cube based at \((a,b)\), define the Alexander–Whitney cubical product in this fixed order:
\[
\Omega_{31}(a,b)
=(c_0\smile c_1\smile c_2)([b,b+e_3+e_4+e_5]).
\]
Because each \(c_i\) is constant on the B-fibre and has value \(\chi_i(a)\) on every positive B-edge, the ordered cup evaluation is
\[
\boxed{\Omega_{31}(a,b)=\chi_0(a)\chi_1(a)\chi_2(a)
=(-1)^{3-|a|}.}
\]
It is independent of \(b\) and always has absolute value one. It is not a Green-response coefficient; it is a local top-degree coframe density.

## 3. Transformation laws

Under the antipodal A-complement \(J(a,b)=(a+111,b)\),
\[
\chi_i(Ja)=-\chi_i(a),\qquad
\Omega_{31}(Ja,b)=-\Omega_{31}(a,b).
\]
Thus it is odd under the Q6 pair exchange.

If the three B-coordinate axes are permuted by \(\sigma\), the oriented cube changes by \(\operatorname{sgn}(\sigma)\). The coframe labels must be transported by the same marked soldering; with this convention the top-degree observable transforms as a section of the determinant/orientation line, not as an ordinary scalar independent of frame. An odd axis permutation reverses its sign when compared in the original fixed orientation.

## 4. Relation to Fano data: conditional, not automatic

The observable supplies a canonical orientation density **once** the ordered B-cube frame and the coframe-to-B-axis soldering are fixed. GEOM-NARESSI-19/20 supply an orientation line in the Fano/Majorana-to-coframe bridge. Pairing that line with \(\Omega_{31}\) is a well-typed candidate construction.

However, this does not prove that the Fano incidence structure selects the B-cube orientation or the soldering. The marked Fano flag / binocular baseline must still identify the Fano orientation line with the cubical determinant line. Without that geometric identification, \(\Omega_{31}\) is a coframe-dependent orientation density, not an absolute Fano pseudoscalar.

## 5. Exact finite audit

The audit checks all 64 vertices and all 8 B-fibre 3-cubes, one over each A-vertex:
- exact equality of the cup-product formula with \(\chi_0\chi_1\chi_2\);
- the same local formula on each A-fibre's B 3-cube;
- values in \(\{-1,+1\}\);
- oddness under \(J\);
- sign reversal under each odd permutation of the ordered B-frame.

## 6. Epistemic status

- **EXACT_CERTIFICATE:** local cubical density \(\Omega_{31}=\chi_0\chi_1\chi_2\), its unit magnitude, B-fibre constancy (the three edge factors are constant along each B-fibre), and J-oddness.
- **PROVED (relative to a marked ordered frame):** it transforms as an orientation-line section under permutations of the B-frame.
- **CONDITIONAL:** pairing with the Fano orientation line after a specified Fano-flag-to-B-frame soldering.
- **OPEN:** whether the geometry of the marked Fano flag / binocular baseline canonically determines that soldering.
- **NOT CLAIMED:** that the vanishing Green alternating channel is nonzero or that this coframe density is already an invariant of the unmarked Fano plane.

## 7. Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_31_cubical_orientation_density.py
\`\`\`
