# GEOM-BB-20 — Zuliani A1 deformation, projective quadric, and Pascal boundary

## 1. Scope and provenance

This dossier formalizes the scalar hypersurface family recovered from the Naressi–Zuliani correspondence:

\[
F(x,y,z;a,b)=x^2+yz-ax-b.
\]

It does **not** reconstruct or certify the poster's separate four-equation ideal \((f_1,f_2,f_3,f_4)\). No claim about that ideal's saturation, nilpotents, flatness, or singular scheme is made without its exact generators.

The goal is to connect the verified scalar A1 deformation to a fixed projective conic and to an exact Pascal incidence identity, while keeping the Fano/Q6 and physical interpretations explicitly conditional/open.

## 2. Normal form and discriminant

Set
\[
X=x-\frac a2,\qquad u=b+\frac{a^2}{4}.
\]
Then
\[
F=X^2+yz-u.
\]
The parameter change \((a,b)\mapsto(a,u)\) is a polynomial automorphism, with inverse \(b=u-a^2/4\). Thus \(a\) is a translation parameter and \(u\) is the essential smoothing parameter.

The critical equations are
\[
2x-a=0,\qquad z=0,\qquad y=0.
\]
The unique critical point is \((a/2,0,0)\), and its critical value is
\[
F(a/2,0,0;a,b)=-u=-\frac{a^2+4b}{4}.
\]
Consequently the fiber is singular exactly when
\[
\boxed{\Delta=a^2+4b=0.}
\]
The discriminant curve is smooth in the two-dimensional parameter plane; it is a parabola only in the displayed affine coordinates.

## 3. The A1 singularity and T1

At \((a,b)=(0,0)\), the germ is
\[
f=x^2+yz.
\]
Its Jacobian ideal is \((2x,z,y)=(x,y,z)\), and its Tjurina algebra is
\[
T^1=\frac{\mathbb C\{x,y,z\}}{(f,f_x,f_y,f_z)}\cong\mathbb C.
\]
Hence \(\mu=\tau=1\), the ordinary double point / surface singularity of type \(A_1\).

At the central parameter, the Kodaira–Spencer classes of the two coordinate directions are
\[
KS(\partial_a)=[-x]=0,\qquad KS(\partial_b)=[-1]\ne0.
\]
Therefore \(\operatorname{rank}KS=1\), and the map from the two-dimensional parameter tangent space onto \(T^1\) is surjective. Equivalently, in normal-form coordinates, \(du|_{(0,0)}=db\).

## 4. Flatness: what is and is not certified

For the scalar affine family, regard
\[
A=\mathbb C[a,b,y,z],\qquad
B=A[x]/(x^2+yz-ax-b).
\]
The defining polynomial is monic of degree two in \(x\). Division by a monic polynomial gives the explicit free A-module basis \(\{1,x\}\). Thus this scalar affine family is flat (indeed finite free of rank two) over \(\operatorname{Spec}A\), and hence flat over the parameter plane \(\operatorname{Spec}\mathbb C[a,b]\).

This statement applies only to the single hypersurface equation above. It does **not** establish flatness of the poster's four-equation scheme.

The central hypersurface is reduced: its defining polynomial is irreducible over \(\mathbb C\) (the quadratic form has rank three), so its principal ideal is prime in the polynomial UFD. In particular this scalar model has no nilpotents. A nonreduced structure could occur in a different, explicitly specified multi-equation ideal, but cannot be inferred from this hypersurface.

## 5. Projective compactification and the fixed conic

Over \(\mathbb C\), make the invertible linear change
\[
X_0=y,\qquad Y_0=ix,\qquad Z_0=z.
\]
The normal form becomes \(X_0Z_0-Y_0^2-u=0\) in the affine chart \(W=1\). Its degree-two projective compactification is
\[
\boxed{Q_u:\ X_0Z_0-Y_0^2-uW^2=0\subset\mathbb P^3.}
\]

The symmetric matrix of this quadratic form has determinant \(-u/4\). Therefore:
- for \(u\ne0\), \(Q_u\) is a smooth quadric surface;
- for \(u=0\), its unique projective singular point is the vertex \([0:0:0:1]\), an ordinary quadratic surface singularity.

The hyperplane \(W=0\) cuts every member in the same smooth conic
\[
C:\ X_0Z_0-Y_0^2=0\subset\mathbb P^2_{[X_0:Y_0:Z_0]}.
\]
It is smooth because its gradient \((Z_0,-2Y_0,X_0)\) has no projective common zero. Thus this is a fixed boundary conic for the chosen compactification, not a claim that the entire quadric is unchanged.

## 6. Exact Pascal certificate on the boundary conic

Use the Veronese parametrization
\[
P(t)=[1:t:t^2:0],\qquad t\in\mathbb C.
\]
The chord through \(P(s),P(t)\) has line coordinates
\[
\ell(s,t)=(st,-s-t,1)
\]
(up to a nonzero scalar). For six distinct parameters \(t_1,\ldots,t_6\), define the three opposite-side intersections by
\[
A=\ell(t_1,t_2)\times\ell(t_4,t_5),\quad
B=\ell(t_2,t_3)\times\ell(t_5,t_6),\quad
C=\ell(t_3,t_4)\times\ell(t_6,t_1).
\]
The exact polynomial identity
\[
\boxed{\det[A\ B\ C]=0}
\]
is Pascal's theorem in this parametrization. The companion symbolic audit expands this determinant over \(\mathbb Z[t_1,\ldots,t_6]\) and verifies it is identically zero. Distinctness ensures the six points are distinct; genericity avoids degenerate side/intersection configurations. The identity itself is polynomial and extends by continuity/algebraic closure wherever the projective construction is defined.

Every \(P(t_i)\) lies in \(W=0\), so this Pascal configuration is independent of \(u\). This is the precise sense in which Pascal incidence survives the A1 smoothing in this compactification. By projective duality the corresponding tangent-hexagon statement is Brianchon's theorem; it is not separately numerically audited here.

## 7. Boundaries to Fano, Singer, Q6, and BBGN

The fixed conic and its Pascal configurations live over \(\mathbb C\). The Fano plane is \(PG(2,2)\), over \(\mathbb F_2\). There is no automatic reduction of this complex conic to the Fano plane: characteristic two changes the behavior of quadratic forms and tangency, and any finite-field model must be specified independently.

A future bridge must provide an explicit incidence map or specialization, prove its equivariance under the relevant group action, and show how the resulting data acts on the two Q6 Majorana channels. GEOM-BB-18/19 already show why a global Fano-equivariant \(3+3\) split cannot simply be assumed; the local S4 cocycle and orientation-line data remain the correct framework.

No identification of the A1 smoothing parameter with BBGN torsion, a physical mass, a string tension, or a QFT order parameter is established here. Such an interpretation requires an action/metric and a derived effective theory, not merely the algebraic discriminant.

## 8. Physical correction: A1 is not the conifold

The isolated surface A1 singularity \(x^2+yz=0\) has complex dimension two; its Milnor fiber has the homotopy type of \(S^2\). The standard threefold conifold \(xy-zw=0\) has complex dimension three and its smoothing has a vanishing \(S^3\). These are different singularities and different vanishing-cycle dimensions.

Accordingly, an \(S^3\) volume law or a massless-state claim cannot be deduced from this A1 surface family. A metric, physical compactification, and spectrum calculation would be additional input. The poster's proposed physical dictionary remains heuristic until those data are supplied.

## 9. Epistemic status

- **PROVED:** normal form; discriminant; unique critical point; A1 type; \(T^1\cong\mathbb C\); Kodaira–Spencer surjectivity.
- **EXACT_CERTIFICATE:** scalar affine flatness by a monic free basis; projective quadric determinant and smoothness criterion; fixed smooth boundary conic; symbolic Pascal determinant identity.
- **OPEN:** reconstruction/audit of the poster's four-equation ideal; its saturation, nilpotents, and flatness; an equivariant bridge from the complex conic/Pascal data to \(PG(2,2)\), Singer action, Q6, and BBGN torsion.
- **CONDITIONAL / SPECULATIVE:** any physical interpretation in QFT, string theory, Landau–Ginzburg models, or TQFT.

## 10. Reproducibility

Run:
\
\`python scripts/audit_geom_bb_20_zuliani_a1_pascal.py\`
\
\`python -m unittest discover -s tests -p 'test_geom_bb_20_zuliani_a1_pascal.py' -v\`

The audit uses exact SymPy algebra; no floating-point tolerances are used.
