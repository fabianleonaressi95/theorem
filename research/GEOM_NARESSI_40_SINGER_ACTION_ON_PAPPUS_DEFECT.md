# GEOM-NARESSI-40 — Singer actions and the quaternionic Pappus defect

**Scope:** distinguish the finite projective Singer cycle from an order-seven transport of the quaternionic Pappus commutator, and test whether the latter can factor through the binary icosahedral group.

## 1. Starting defect

In the division-ring Pappus chart of GEOM-NARESSI-39, the final incidence residual is
\[
\Delta_P(a,b)=ab-ba=[a,b].
\]
For \(a=i,\ b=j\in\mathbb H\),
\[
\Delta_P(i,j)=ij-ji=k-(-k)=2k\ne0.
\]
This is an exact non-closure witness in \(PG(2,\mathbb H)\).

## 2. The finite Singer cycle is not inside \(2I\), \(A_5\), or \(A_4\)

The Fano-plane Singer group is a subgroup \(C_7\leq GL(3,2)\) acting regularly on the seven nonzero vectors of \(\mathbb F_2^3\), equivalently on the seven points of \(PG(2,2)\). Its order is seven.

The quaternionic binary icosahedral group has order \(120\), its central quotient is \(A_5\) of order \(60\), and the harmonic/trigram rotational group \(A_4\) has order \(12\). By Lagrange's theorem, none of these three groups contains an element of order seven:
\[
7\nmid120,\qquad 7\nmid60,\qquad 7\nmid12.
\]
Consequently there is no injective homomorphism \(C_7\hookrightarrow 2I\), \(C_7\hookrightarrow A_5\), or \(C_7\hookrightarrow A_4\). In particular, the quaternionic Pappus witness cannot acquire the Fano Singer cycle by passing through the finite subgroup \(2I\) or its quotient \(A_5\).

This is a group-order obstruction, not a statement that no order-seven action can exist on quaternionic data in a larger ambient group.

## 3. An exact external \(C_7\)-action on the quaternionic defect

There is nevertheless a natural order-seven action on \(\mathbb H\) by inner automorphisms. Set
\[
q=\cos(\pi/7)+i\sin(\pi/7),\qquad
\varphi(x)=qxq^{-1}.
\]
Since \(q^7=-1\), one has \(\varphi^7=\mathrm{id}\). Since \(q^r\) is noncentral for \(1\le r\le6\), \(\varphi\) has exact order seven. Thus \(\langle\varphi\rangle\cong C_7\) in
\[
\operatorname{Aut}(\mathbb H)\cong SO(3),
\]
acting trivially on the real axis and by a \(2\pi/7\) rotation on the imaginary plane orthogonal to \(i\).

For \(\theta_r=2\pi r/7\),
\[
a_r=\varphi^r(i)=i,\qquad
b_r=\varphi^r(j)=\cos\theta_r\,j+\sin\theta_r\,k.
\]
A direct quaternion multiplication gives
\[
\begin{aligned}
\Delta_P(a_r,b_r)
&=[i,\cos\theta_r\,j+\sin\theta_r\,k]\\
&=2\bigl(\cos\theta_r\,k-\sin\theta_r\,j\bigr)\\
&=\varphi^r(2k).
\end{aligned}
\]
Therefore
\[
\boxed{\Delta_P(\varphi^r(a),\varphi^r(b))
=\varphi^r(\Delta_P(a,b))}
\]
for every \(r\), and every member of this seven-element orbit has nonzero defect. This is an exact equivariance identity: the automorphism transports the Pappus configuration and its failure together.

The implementing unit \(q\) has order \(14\), so it is not in \(2I\) (whose order is \(120\)); its projective rotation \(\varphi\) is an order-seven element of \(SO(3)\) outside the icosahedral rotation subgroup \(A_5\).

## 4. What this does — and does not — identify

The construction gives a genuine \(C_7\)-orbit of quaternionic Pappus-defect vectors. As abstract \(C_7\)-sets, this orbit and the seven Fano points are both regular, so a \(C_7\)-equivariant bijection exists after choosing one basepoint.

That bijection is not yet a projective or incidence map. No Fano lines have been defined on the quaternionic orbit, and no preservation of the Fano difference-set incidence has been proved. Therefore the external quaternionic \(C_7\) is **Singer-like only at the level of a regular seven-point orbit**; it is not yet the Singer action on \(PG(2,2)\).

The three group layers must remain distinct:

1. \(C_7\le GL(3,2)\): the genuine finite Fano Singer cycle;
2. \(C_7\le\operatorname{Aut}(\mathbb H)\cong SO(3)\): the exact external rotation transporting the nonzero Pappus defect;
3. \(2I\to A_5\): the binary icosahedral central quotient, which contains no element of order seven and therefore cannot be the source of either Singer generator.

The central quotient \(2I/\{\pm1\}\) also identifies \(k\) and \(-k\), so it erases the sign distinction between \(ij\) and \(ji\) for this particular pair. That explains why the classes of \(i,j\) commute in the quotient, but it does not make \(A_5\) abelian and does not restore Pappus in \(PG(2,\mathbb H)\).

## 5. Exact claims and open bridge

- **PROVED:** the quaternionic Pappus residual is \(2k\ne0\) for \((i,j)\).
- **EXACT_GROUP_OBSTRUCTION:** no \(C_7\) subgroup embeds in \(2I\), \(A_5\), or \(A_4\), by their orders.
- **EXACT_CERTIFICATE:** the inner automorphism \(\varphi=\operatorname{Ad}_q\) has order seven and transports the Pappus residual equivariantly through a nonzero seven-element orbit.
- **OPEN:** an incidence-preserving map from that orbit to the seven Fano points; compatibility with the Fano difference set and its seven lines; any canonical identification of the external quaternionic \(C_7\) with the finite Singer subgroup.
- **OPEN:** an operatorial realization of this \(C_7\)-equivariance on the GEOM-NARESSI-38 gradient/baricentre residual blocks.

No conclusion is drawn from the repeated numerical value \(47.33696\); that operatorial residual still requires source-level reproduction and an explicit intertwiner.
