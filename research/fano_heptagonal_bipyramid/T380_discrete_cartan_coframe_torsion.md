# T380 — Discrete Cartan coframe torsion on the heptagonal bipyramid

**Status:** EXACT_CERTIFICATE for the finite cochain/affine model; GEOMETRIC_INDUCTION_FROM_JITTERBUG_JESSEN_OPEN.

## 1. Purpose and separation from T378/T379

T378 is the barycentric-gradient susceptibility theorem. Its displacement cochain is exact and has zero circulation.

T379 introduced an affine screw-transport prototype with rotational part Q on each equatorial edge. T380 supplies a separate, explicit discrete Cartan coframe model. It is not a claim that the T379 rotational transport is already the Levi-Civita connection or that Jitterbug/Jessen kinematics induce this coframe.

The distinction is important: in T380, the rotational connection is flat and trivial, while the solder/coframe 1-cochain is modified by a non-exact local edge assignment.

## 2. Bipyramid incidence conventions

Use vertices
\[
a_+,\ a_-,\ v_0,\ldots,v_6
\]
with indices modulo 7. Orient the equatorial edges by
\[
e_i=(v_i,v_{i+1}),
\]
and the spokes by
\[
n_i=(a_+,v_i),\qquad s_i=(a_-,v_i).
\]

Orient the northern faces by
\[
F_i^+=(a_+,v_i,v_{i+1}),
\]
and southern faces by
\[
F_i^-=(a_-,v_{i+1},v_i).
\]
Their oriented boundaries are
\[
\partial F_i^+=n_i+e_i-n_{i+1},\qquad
\partial F_i^-=s_{i+1}-e_i-s_i.
\]
Thus each equatorial edge occurs with opposite signs in the two incident faces.

## 3. Co-frame and contorsion 1-cochain

Let \(x:V\to\mathbb R^3\) be the vertex embedding of the regular heptagonal bipyramid. Its geometric edge coframe is
\[
\theta_0(u,v)=x(v)-x(u).
\]
It is a coboundary, so \(d\theta_0=0\).

Fix the polar unit vector \(e_z\) and a parameter \(\varepsilon\in\mathbb R\). Define the vector-valued edge 1-cochain \(\kappa\) by
\[
\kappa(e_i)=\frac{\varepsilon}{7}e_z,\qquad
\kappa(n_i)=\kappa(s_i)=0,
\]
with sign reversal on reversed edges. Set
\[
\theta_\varepsilon=\theta_0+\kappa.
\]

Take the discrete rotational connection \(\omega=0\). The discrete Cartan structure equations in this global frame are
\[
R_\omega=d\omega+\omega\wedge\omega=0,
\qquad
T_\varepsilon=d_\omega\theta_\varepsilon
=d\theta_\varepsilon.
\]
Since \(d\theta_0=0\),
\[
\boxed{T_\varepsilon=d\kappa.}
\]

This is a genuine coframe torsion 2-cochain in the stated discrete Cartan model. It is not the coboundary of a vertex displacement: \(\kappa\) is an edge 1-cochain, not \(d\) of a globally defined vertex vector field.

## 4. Exact face torsion and Burgers vectors

Using the face boundaries above,
\[
T_\varepsilon(F_i^+)
=\kappa(n_i)+\kappa(e_i)-\kappa(n_{i+1})
=\frac{\varepsilon}{7}e_z,
\]
and
\[
T_\varepsilon(F_i^-)
=\kappa(s_{i+1})-\kappa(e_i)-\kappa(s_i)
=-\frac{\varepsilon}{7}e_z.
\]

Therefore each face has nonzero torsion when \(\varepsilon\ne0\). The northern cap sum and southern cap sum are
\[
B_+=\sum_{i=0}^6T_\varepsilon(F_i^+)
=\varepsilon e_z,\qquad
B_-=\sum_{i=0}^6T_\varepsilon(F_i^-)
=-\varepsilon e_z.
\]
The total over the oriented closed sphere is zero:
\[
\sum_i(T_\varepsilon(F_i^+)+T_\varepsilon(F_i^-))=0.
\]

The equatorial affine translation holonomy, using edge transports \((I,\theta_\varepsilon(e_i))\), is
\[
\prod_{i=0}^6(I,\theta_\varepsilon(e_i))
=(I,\sum_i\theta_0(e_i)+\varepsilon e_z)
=(I,\varepsilon e_z),
\]
because the geometric edge vectors telescope. Hence the Burgers vector of the equator is exactly
\[
\boxed{B_{\rm Burgers}=\varepsilon e_z.}
\]
It is nonzero iff \(\varepsilon\ne0\).

There is no contradiction with the fact that the equator bounds a cap: the cap carries the nonzero torsion flux \(B_+\). The complementary cap carries the opposite flux.

## 5. Curvature, Bianchi identity, and Singer equivariance

The rotational connection is \(\omega=0\), so its curvature is exactly zero. The torsion is nonzero for \(\varepsilon\ne0\). Thus this model explicitly realizes
\[
R_\omega=0,\qquad T_\varepsilon\ne0.
\]

The discrete Bianchi closure is automatic:
\[
dT_\varepsilon=d^2\kappa=0.
\]
For the two-dimensional sphere complex there are no 3-cells; the cochain statement \(d^2=0\) is the corresponding incidence identity.

Let the Singer generator shift every index \(i\mapsto i+1\), and rotate spatial vectors by \(Q=R_z(2\pi/7)\). Then
\[
Qe_z=e_z,\quad
Q\theta_0(e_i)=\theta_0(e_{i+1}),\quad
Q\kappa(e_i)=\kappa(e_{i+1}).
\]
Hence \(\theta_\varepsilon\) and \(T_\varepsilon\) are \(C_7\)-equivariant. This is cyclic Singer equivariance only; full \(GL(3,2)\) Fano equivariance is not claimed.

## 6. What this does and does not prove

| Statement | Status |
|---|---|
| \(d\theta_0=0\) for geometric edge differences | EXACT_CERTIFICATE |
| \(T_\varepsilon(F_i^\pm)=\pm\varepsilon e_z/7\) | EXACT_CERTIFICATE |
| \(B_{\rm Burgers}=\varepsilon e_z\) | EXACT_CERTIFICATE |
| \(R_\omega=0\) while \(T_\varepsilon\ne0\) for \(\varepsilon\ne0\) | EXACT_CERTIFICATE |
| \(dT_\varepsilon=0\) | EXACT_CERTIFICATE |
| \(C_7\) Singer equivariance | EXACT_CERTIFICATE |
| Induction from the physical Jitterbug hinge motion | OPEN |
| Induction from Jessen's full 20-face linkage | OPEN |
| Compatibility with full Fano \(GL(3,2)\) action | OPEN |
| Bochner–Weitzenböck identity for the torsion-modified Hodge operator | OPEN |

The construction is deliberately a coframe/translation-sector model. It should not be described as a nonzero \(\mathfrak{so}(3)\)-valued contorsion: its nonzero Cartan torsion is carried by the modified solder form \(\theta_\varepsilon\), with flat rotational connection.

## 7. Reproduction

Run:
\`\`\`sh
python3 -m unittest tests.test_t380_discrete_cartan_coframe_torsion -v
python3 scripts/audits/t380_discrete_cartan_coframe_torsion.py
\`\`\`

All algebraic checks use exact rational arithmetic; no numerical geometry or floating-point angle approximation is used.
