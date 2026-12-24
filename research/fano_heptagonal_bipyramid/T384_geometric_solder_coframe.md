# T384 — Geometric edge-displacement coframe coupled to T382

**Status:** EXACT_CERTIFICATE for the algebraic face-torsion formula for the regular heptagonal bipyramid's edge-displacement coframe, coupled to the T382 edge connection in its fixed global trivialization. The trigonometric coordinates enter only through the exact edge-length identity; no floating-point geometry is used.

## 1. Embedded geometry and coframe

Let
\[
a_\pm=(0,0,\pm h),\qquad
v_i=(R\cos(2\pi i/7),R\sin(2\pi i/7),0),
\quad R,h>0.
\]
Write the actual displacement vectors
\[
n_i=v_i-a_+,\quad s_i=v_i-a_-,\quad
e_i=v_{i+1}-v_i.
\]
The Euclidean identities are exact:
\[
e_i=n_{i+1}-n_i=s_{i+1}-s_i,
\qquad e_i\ne0,\qquad
\|e_i\|=2R\sin(\pi/7).
\]

Use the global Euclidean trivialization of the rank-three fibers to record the canonical oriented edge coframe on the chosen orientations:
\[
\theta(n_i)=n_i,\quad \theta(s_i)=s_i,\quad
\theta(e_i)=e_i.
\]
For reversed edges impose the bundle-valued cochain convention from T383,
\[
\theta(\bar e)=-U(e)^{-1}\theta(e).
\]
This distinction is essential: when the connection is curved, the reverse value is not in general the negative of the forward coordinate vector in the same trivialization.

## 2. Coupling to the T382 metric connection

Keep
\[
U(n_i)=U(s_i)=I,\qquad U(e_i)=C_\varepsilon,
\]
with \(C_\varepsilon\) the T382 Cayley rotation and \(a=\varepsilon/14\). Thus
\[
C_\varepsilon=
\begin{pmatrix}
(1-a^2)/(1+a^2)&-2a/(1+a^2)&0\\
2a/(1+a^2)&(1-a^2)/(1+a^2)&0\\
0&0&1
\end{pmatrix}.
\]

Evaluate each oriented face in its apex base frame using the T383 covariant face formula.

### Northern faces

For \(a_+\to v_i\to v_{i+1}\to a_+\), the three contributions are
\[
n_i,\quad C_\varepsilon^{-1}e_i,\quad -n_{i+1}.
\]
Therefore
\[
\boxed{T_i^+=(C_\varepsilon^{-1}-I)e_i.}
\]

### Southern faces

For the outward orientation \(a_-\to v_{i+1}\to v_i\to a_-\), the three contributions, after transport to the south-apex frame, are
\[
s_{i+1},\quad -e_i,\quad -s_i.
\]
Since \(s_{i+1}-s_i=e_i\),
\[
\boxed{T_i^-=0.}
\]

The north/south asymmetry is a genuine consequence of the chosen T382 connection and the outward face orientations; it is not hidden by adding vectors in different apex frames.

## 3. Nonvanishing and exact magnitude

The planar block of \(C_\varepsilon-I\) has determinant
\[
\frac{4a^2}{1+a^2}.
\]
Hence for every \(\varepsilon\ne0\), \(C_\varepsilon^{-1}-I\) is invertible on the horizontal plane. Since every regular heptagon edge vector is horizontal and nonzero,
\[
T_i^+\ne0\quad(\varepsilon\ne0),\qquad T_i^-=0.
\]
For a planar vector \(e_i\), the exact norm relation is
\[
\|T_i^+\|^2
=\frac{4a^2}{1+a^2}\|e_i\|^2
=\frac{4a^2}{1+a^2}\,4R^2\sin^2(\pi/7).
\]
At \(\varepsilon=1\), \(a=1/14\), so
\[
\boxed{\|T_i^+\|^2=\frac{4}{197}\|e_i\|^2
=\frac{16R^2}{197}\sin^2(\pi/7).}
\]
At \(\varepsilon=0\), the connection is flat and both face torsions vanish. Unlike the auxiliary constant coframe in T383, the actual displacement coframe therefore has torsion that vanishes with the rotational connection parameter.

## 4. Singer equivariance

The regular heptagon rotation \(Q=R_z(2\pi/7)\) sends \(n_i,s_i,e_i\) to \(n_{i+1},s_{i+1},e_{i+1}\). Since \(C_\varepsilon\) commutes with \(Q\), the connection and geometric coframe are equivariant under the combined cyclic relabeling and spatial rotation. The torsion transforms as
\[
T_{i+1}^{\pm}=Q\,T_i^\pm.
\]
This is geometric \(C_7\)-equivariance, not full \(GL(3,2)\) equivariance.

## 5. Exact audit strategy and scope

The executable audit works with an arbitrary nonzero horizontal edge vector \(e=(x,y,0)\) over \(\mathbb Q\). It verifies the matrix identity
\[
T^+=(C_\varepsilon^{-1}-I)e,\qquad T^-=0
\]
and the exact quadratic norm identity. Because the derivation uses only the displacement relations \(e_i=n_{i+1}-n_i=s_{i+1}-s_i\), the result applies to every actual regular-heptagon edge without numerically approximating trigonometric coordinates.

| Claim | Status |
|---|---|
| Formula for north and south face torsion from the embedded displacement coframe | EXACT_CERTIFICATE |
| North torsion nonzero for rational \(\varepsilon\ne0\) | EXACT_CERTIFICATE |
| South torsion zero | EXACT_CERTIFICATE |
| Exact norm formula | EXACT_CERTIFICATE |
| Geometric \(C_7\)-equivariance | EXACT_CERTIFICATE |
| Jitterbug/Jessen kinematic derivation of the connection | OPEN |
| Higher-degree Cartan Bianchi identity | OPEN |
| Torsionful Bochner–Weitzenböck formula | OPEN |

Reproduce:
\`\`\`sh
python3 -m unittest tests.test_t384_geometric_solder_coframe -v
python3 scripts/audits/t384_geometric_solder_coframe.py
\`\`\`
