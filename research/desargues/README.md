# Desargues theorem — projective-coordinate proof

**Status: PROVED (within the stated coordinate model).** This is a conventional mathematical development and exact algebraic audit; it is independent of Lean and does not import the Lean formalization branch.

## Theorem

Let the projective plane be \(\mathbf P^2(K)\), where \(K\) is a field. Let
\(A,B,C\) and \(A',B',C'\) be two triangles perspective from a point \(O\):
the three lines \(AA'\), \(BB'\), \(CC'\) pass through \(O\). Assume the
corresponding side lines are distinct, so their pairwise intersections
\(X=AB\cap A'B'\), \(Y=AC\cap A'C'\), and \(Z=BC\cap B'C'\) are defined.
Then \(X,Y,Z\) are collinear.

The proof below is a coordinate proof in a Desarguesian projective plane
\(\mathbf P^2(K)\); it does not claim to prove Desargues for arbitrary
non-Desarguesian projective planes.

## Coordinate normalization

Choose projective coordinates so that \(O=(0:0:1)\). Since each pair of
corresponding vertices lies on a line through \(O\), and neither vertex
is \(O\), homogeneous rescaling lets us write

\[
\begin{aligned}
 A&=(a:b:u), & A'&=(a:b:u'),\\
 B&=(c:d:v), & B'&=(c:d:v'),\\
 C&=(e:f:w), & C'&=(e:f:w').
\end{aligned}
\]

The same first two coordinates in each pair encode perspectivity from
\(O\). The triples \((a,b)\), \((c,d)\), and \((e,f)\) are nonzero.

For homogeneous vectors \(P,Q\in K^3\), the line \(PQ\) is represented by
\(P\times Q\). The intersection of two distinct lines represented by
\(l,m\) is represented by \(l\times m\). Consequently representatives of
the three side intersections are

\[
\begin{aligned}
 X&=(A\times B)\times(A'\times B'),\\
 Y&=(A\times C)\times(A'\times C'),\\
 Z&=(B\times C)\times(B'\times C').
\end{aligned}
\]

## Algebraic identity

The collinearity condition is the vanishing of the \(3\times3\)
determinant whose columns are \(X,Y,Z\):

\[
\boxed{\det\!\left[
 (A\times B)\times(A'\times B'),\
 (A\times C)\times(A'\times C'),\
 (B\times C)\times(B'\times C')
\right]=0.}
\]

After substituting the coordinate forms above, this determinant expands
identically to the zero polynomial in
\(a,b,u,u',c,d,v,v',e,f,w,w'\). This is an exact polynomial identity over
the integers, hence remains valid over every field by specialization.
The script at scripts/audits/audit_desargues_projective_coordinates.py
recomputes the identity symbolically with SymPy; it uses no floating-point
arithmetic. The test also checks an exact rational specialization.

Thus the three intersection points lie on one projective line. This proves
Desargues' theorem for projective planes coordinatized by a field.

## Scope and caveats

- **PROVED:** the coordinate theorem above, subject to the stated
  nondegeneracy assumptions.
- **EXACT_CERTIFICATE:** the committed SymPy audit checks the full symbolic
  determinant identity and an exact rational specialization.
- **OPEN:** deriving the theorem from Pappus' axiom alone in an abstract
  incidence plane (Hessenberg's theorem) is a different result. This
  coordinate proof does not establish that implication for arbitrary
  projective planes.
- **Not claimed:** a proof in an arbitrary non-Desarguesian projective plane,
  or a proof that every abstract Pappian plane has been coordinatized here.

## Reproduce

    python -m pip install sympy
    python scripts/audits/audit_desargues_projective_coordinates.py
    python -m unittest discover -s tests -p 'test_desargues_projective_coordinates.py'

The GitHub Actions workflow runs both checks on pushes and pull requests
touching this audit.
