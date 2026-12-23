# Fano theorem and the Fano plane: exact proof

## Scope and theorem

This document proves the Fano incidence theorem in the finite projective plane
\(PG(2,2)\), and proves the precise characteristic criterion in every
Desarguesian coordinate plane \(PG(2,K)\).

The Fano theorem here means: for a complete quadrangle, the three diagonal
points (the intersections of pairs of opposite sides) are collinear. In
\(PG(2,K)\), this holds exactly when \(\operatorname{char}(K)=2\).
In particular it holds in \(PG(2,2)\), the Fano plane.

This is not a claim that the theorem holds in every projective plane
regardless of characteristic. The characteristic qualification is essential.

## 1. Construction of the Fano plane

Let \(V=\mathbb F_2^3\). A point is a one-dimensional subspace of \(V\).
Since the only nonzero scalar is 1, the seven points can be represented by
the seven nonzero vectors:
\[
100,010,001,110,101,011,111.
\]
A line is the kernel of a nonzero linear functional on \(V\). There are
seven such functionals, hence seven lines. Each line contains exactly three
points: a two-dimensional vector subspace over \(\mathbb F_2\) has
\((2^2-1)/(2-1)=3\) projective points. Dually, each point lies on three
lines.

Two distinct points span a unique two-dimensional vector subspace, hence a
unique projective line. Two distinct projective lines are distinct
two-dimensional subspaces of a three-dimensional vector space; their
intersection has vector dimension one, hence is a unique projective point.
Thus the incidence structure satisfies the projective-plane incidence
axioms. It has 7 points, 7 lines, 3 points on every line and 3 lines through
every point: this is \(PG(2,2)\), the Fano plane.

## 2. Fano theorem: coordinate proof

A complete quadrangle consists of four points, no three collinear. In
\(PG(2,K)\), a projective change of coordinates sends any such quadrangle
to
\[
 A=(1:0:0),\quad B=(0:1:0),\quad
 C=(0:0:1),\quad D=(1:1:1).
\]
Indeed, representatives of \(A,B,C\) form a basis, and the three
coordinates of \(D\) in that basis are all nonzero (otherwise \(D\)
would lie on a side); rescaling the basis makes them all 1.

The three diagonal points are the intersections of opposite sides:
\[
 X=AB\cap CD=(1:1:0),\qquad
 Y=AC\cap BD=(1:0:1),\qquad
 Z=AD\cap BC=(0:1:1).
\]
For example, \(AB\) has equation \(z=0\), while \(CD\) has equation
\(x=y\), giving \(X\). The other two follow cyclically.

The three points are collinear precisely when their coordinate determinant
vanishes:
\[
 \det\begin{pmatrix}
 1&1&0\\
 1&0&1\\
 0&1&1
 \end{pmatrix}=-2=0\quad\text{in }K.
\]
Consequently the diagonal points of every complete quadrangle in
\(PG(2,K)\) are collinear if and only if \(2=0\) in \(K\), that is,
if and only if \(\operatorname{char}(K)=2\).

Taking \(K=\mathbb F_2\) proves the Fano theorem in the Fano plane:
\(X,Y,Z\) are collinear. Their line is \(x+y+z=0\), whose three Fano
points are exactly \((1:1:0),(1:0:1),(0:1:1)\).

## 3. Exact finite certificate and reproducibility

The dedicated `audit_fano_theorem.py` enumerates all seven points and all
seven lines, identifies every complete quadrangle, and checks diagonal-point
collinearity in all seven cases. It also checks the determinant boundary
modulo 2 and modulo 3. The companion degeneracy audit separately checks the
stricter Pappus/Desargues input formats.

Run:
```sh
python scripts/audits/audit_fano_theorem.py
python -m unittest discover -s tests -p 'test_fano_theorem.py'
python scripts/audits/audit_fano_desargues_degeneracy.py
python -m unittest discover -s tests -p 'test_fano_desargues_degeneracy.py'
```

The finite audit is an exhaustive certificate for this seven-point
incidence structure. The determinant computation above is the general
coordinate proof for every field, not a conclusion inferred from testing
only small finite fields.

## 4. Epistemic status and boundary

- **PROVED:** the seven-point incidence structure is the projective plane
  \(PG(2,2)\), with the stated point/line counts and incidence axioms.
- **PROVED:** the diagonal-point theorem in \(PG(2,K)\) holds exactly in
  characteristic 2; in particular it holds in the Fano plane.
- **EXACT_CERTIFICATE:** the Python audit exhaustively checks the finite
  incidence structure and its strict-configuration boundary.
- **Not claimed:** the characteristic criterion for arbitrary abstract
  non-Desarguesian projective planes without a coordinatization.
- The Pappus-to-Desargues/Hessenberg implication is a separate theorem and
  is not needed for this proof.

## 5. Relation to the previous boundary audit

\`FANO_DEGENERACY_BOUNDARY.md\` remains the companion note explaining why
the Fano plane has no six-distinct-point Pappus inputs and no strict
seven-distinct-point AFP Desargues inputs. That degeneracy does not obstruct
the diagonal-point proof above: a complete quadrangle exists in the Fano
plane, and its three diagonal points are explicitly exhibited.
