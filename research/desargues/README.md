# Desargues theorem — projective-coordinate proof

**Status: PROVED (within the stated coordinate model).** This is a conventional mathematical development and exact algebraic audit; it is independent of Lean and does not import the Lean formalization branch.

## Theorem

Let the projective plane be \\(\\mathbf P^2(K)\\), where \\(K\\) is a field. Let
\\(A,B,C\\) and \\(A',B',C'\\) be two triangles perspective from a point \\(O\\):
the three lines \\(AA'\\), \\(BB'\\), \\(CC'\\) pass through \\(O\\). Assume the
corresponding side lines are distinct, so their pairwise intersections
\\(X=AB\\cap A'B'\\), \\(Y=AC\\cap A'C'\\), and \\(Z=BC\\cap B'C'\\) are defined.
Then \\(X,Y,Z\\) are collinear.

The proof below is a coordinate proof in a Desarguesian projective plane
\\(\\mathbf P^2(K)\\); it does not claim to prove Desargues for arbitrary
non-Desarguesian projective planes.

## Coordinate normalization

Choose projective coordinates so that \\(O=(0:0:1)\\). Since each pair of
corresponding vertices lies on a line through \\(O\\), and neither vertex
is \\(O\\), homogeneous rescaling lets us write

\\[
\\begin{aligned}
 A&=(a:b:u), & A'&=(a:b:u'),\\\\
 B&=(c:d:v), & B'&=(c:d:v'),\\\\
 C&=(e:f:w), & C'&=(e:f:w').
\\end{aligned}
\\]

The same first two coordinates in each pair encode perspectivity from
\\(O\\). The triples \\((a,b)\\), \\((c,d)\\), and \\((e,f)\\) are nonzero.

For homogeneous vectors \\(P,Q\\), the line they span is represented by
\\(P\\times Q\\). Two distinct lines represented by \\(l,m\\) meet at
the point represented by \\(l\\times m\\). Thus representatives of
the three side intersections are

\\[
\\begin{aligned}
 X&=(A\\times B)\\times(A'\\times B'),\\\\
 Y&=(A\\times C)\\times(A'\\times C'),\\\\
 Z&=(B\\times C)\\times(B'\\times C').
\\end{aligned}
\\]

## Universal algebraic identity

Collinearity is equivalent to the vanishing of the determinant with columns
\\(X,Y,Z\\). Substitution gives the polynomial identity

\\[
\\det\\!\\left[
 (A\\times B)\\times(A'\\times B'),\\
 (A\\times C)\\times(A'\\times C'),\\
 (B\\times C)\\times(B'\\times C')
\\right]=0.
\\]

The audit computes this determinant as a polynomial over \\(\\mathbb Z\\)
and requires the polynomial to be exactly zero. Therefore its specialization
vanishes over every commutative field, including fields of characteristic
two or three. This is the general algebraic step; finite-field checks are
only supplementary regression tests.

## Nondegeneracy boundary

The determinant identity alone is not enough to define a projective
configuration. The geometric interpretation additionally requires:

1. Each of the six vertex vectors is nonzero, and each triangle has
   pairwise nonproportional vertices, so its side-line cross products are
   nonzero.
2. Each corresponding pair of side-line representatives is nonproportional:
   \\(AB\\ne A'B'\\), \\(AC\\ne A'C'\\), and \\(BC\\ne B'C'\\).
   Hence each second cross product is nonzero and represents the unique
   projective intersection.
3. The concurrent-center normalization is legitimate: \\(O\\) is distinct
   from the six vertices, and the first two coordinates of each ray are not
   both zero.

The rational regression witness checks all six line representatives, all
three meet representatives, the six point-line incidences, and the final
determinant exactly. Small-characteristic regressions check the determinant
in characteristics 2, 3, 5 and 7; they do not replace the universal
integer-polynomial identity.

## Reproducibility

    python -m pip install sympy
    python scripts/audits/audit_desargues_projective_coordinates.py
    python -m unittest discover -s tests -p 'test_desargues_projective_coordinates.py'

GitHub Actions runs the audit and unit tests on pushes and pull requests
touching these files.

## Scope and epistemic status

- **PROVED:** Desargues' theorem in \\(\\mathbf P^2(K)\\), for a field
  \\(K\\), under the stated nondegeneracy assumptions. The proof is the
  universal cross-product determinant identity plus the projective
  interpretation of nonzero representatives.
- **EXACT_CERTIFICATE:** the committed symbolic audit checks the full
  determinant identity over \\(\\mathbb Z\\); rational and
  small-characteristic checks are independent regressions.
- **OPEN:** deriving Desargues from Pappus' axiom alone in an abstract
  incidence plane (Hessenberg's theorem) remains a separate problem.
  This coordinate proof does not establish that implication for arbitrary
  projective planes.
- **Not claimed:** a proof in an arbitrary non-Desarguesian projective plane,
  or a proof that every abstract Pappian plane has been coordinatized here.
