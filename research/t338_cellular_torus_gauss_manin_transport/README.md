# T338 — Cellular torus realization of Hesse transport

## Purpose

T337 ruled out obtaining the four T334 Hesse matrices from simplicial
automorphisms of the one fixed marked 4x3 triangulation. T338 changes the
category of the model: it uses the standard one-vertex CW decomposition
of the torus, rather than pretending those matrices are simplicial
automorphisms of the T326 triangulation.

## Cellular chain model

The standard torus CW complex has
\[
C_2=\mathbb Z,\qquad C_1=\mathbb Z^2,\qquad C_0=\mathbb Z,
\qquad d_2=d_1=0.
\]
For each \(M\in SL(2,\mathbb Z)\), define the cellular maps by
\[
F_0=1,\qquad F_1=M,\qquad F_2=\det(M)=1.
\]
These are integral chain automorphisms. The induced map on \(H_1\) is
exactly \(M\), and the oriented fundamental class is fixed.

## Exact T334 checks

The audit verifies for all four matrices:
- integral determinant one and an explicit integral inverse;
- chain-map compatibility in every degree;
- preservation of the standard intersection form;
- nontrivial unipotence, \((M_i-I)^2=0\);
- the ordered product \(M_1M_3M_2M_4=I\).

All calculations use Python integers; no floating-point arithmetic or
external algebra package is required.

## Interpretation and limits

**EXACT_CELLULAR_MAPPING_CLASS_TRANSPORT_MODEL:** the Hesse matrices are
realized as cellular mapping-class actions on the standard torus CW
complex. This provides a concrete chain-level model for the rank-two
torus local system and is compatible with the rank-two symplectic carrier
marked in T336.

**OPEN:** no chain maps have yet been constructed on the fixed T326
simplicial chain complex; no action on the fixed T326 l.s.o.p. Artinian
quotient follows; and no canonical comparison from this cellular model
to the T326 Artinian carrier or a natural Gauss-Manin connection has been
proved. The cellular CW model is a different chain model, not a hidden
resolution of T337's fixed-triangulation obstruction.

## Reproduction

\`\`\`bash
python scripts/audits/t338_cellular_torus_gauss_manin_transport.py
python -m unittest discover -s tests -p 'test_t338_*.py' -v
\`\`\`
