# Antipodally invariant six-square / twelve-triangle cellulation from the inscribed cube

**Status: EXACT_COMBINATORIAL + exact spherical realization by radial projection.**
**Not yet a Fano derivation.**

## 1. Why replace the three-sector latitude grid

The earlier two-band chart used three equal longitude sectors per band. The antipodal map shifts longitude by half a turn, i.e. by one and a half sector widths. It therefore does not preserve those six chart-squares.

There is, however, a natural six-square cellulation of the sphere that is exactly antipodally invariant: radially project the boundary of a cube centred at the origin onto the unit sphere.

## 2. Cube vertices and spherical realization

Let
\[
C=[-1,1]^3,\qquad
V=\{(\epsilon_1,\epsilon_2,\epsilon_3):\epsilon_i\in\{-1,1\}\}.
\]
For each cube vertex define
\[
v_\epsilon=\frac{1}{\sqrt3}(\epsilon_1,\epsilon_2,\epsilon_3)\in S^2.
\]
The radial map
\[
\rho:C\setminus\{0\}\to S^2,\qquad \rho(x)=x/\|x\|
\]
maps the cube boundary homeomorphically to the sphere. Each of the six cube faces maps to a spherical quadrilateral patch. These are six spherical cells (not metric squares).

For coordinate index \(i\in\{1,2,3\}\) and sign \(\sigma\in\{-1,+1\}\), the face is
\[
F_{i,\sigma}=\{x\in C:x_i=\sigma\}.
\]
Opposite faces are paired by \(F_{i,+}\leftrightarrow F_{i,-}\).

## 3. Antipodal map

The antipodal map is
\[
A(x)=-x.
\]
On vertices it is
\[
A(v_\epsilon)=v_{-\epsilon},
\]
and on faces it is
\[
A(F_{i,+})=F_{i,-}.
\]
Thus the six spherical quadrilateral cells are paired in exactly three opposite-face pairs.

## 4. Equivariant diagonal rule

For each positive face \(F_{i,+}\), choose the diagonal joining:
- the vertex whose two coordinates other than \(i\) are both \(+1\), and
- the vertex whose two coordinates other than \(i\) are both \(-1\).

In formulas, if \(j,k\) are the two indices different from \(i\), the diagonal joins
\[
a_i=(\epsilon_i=+1,\epsilon_j=+1,\epsilon_k=+1)
\quad\text{to}\quad
d_i=(\epsilon_i=+1,\epsilon_j=-1,\epsilon_k=-1).
\]
Triangulate the positive face along this diagonal. On the opposite face choose the image diagonal \(A(a_i)A(d_i)\). This is an equivariant choice: applying \(A\) sends each triangle to exactly one triangle, not to a union of pieces.

Each of the six faces is divided into two triangles. Hence:
\[
6\text{ quadrilateral cells}\times2
=12\text{ spherical triangles}.
\]
The antipodal map acts freely on these twelve triangles, giving exactly six two-element orbits:
\[
\{T_1,A(T_1)\},\ldots,\{T_6,A(T_6)\}.
\]

Therefore the formal six-pair quotient is now genuinely induced by a geometric cellulation.

## 5. What this establishes

- Six spherical quadrilateral cells: **EXACT**.
- Twelve spherical triangular cells: **EXACT**.
- Antipodal action preserves the cellulation and pairs the twelve triangles into six pairs: **EXACT**.
- The six antipodal triangle-orbits define a six-dimensional vector space over \(\mathbb F_2\) if one takes the free vector space on the six orbits: **EXACT**.

## 6. What this does not establish

The six triangle-orbits do not, by themselves, determine a canonical linear map to \(\mathbb F_2^3\). A choice of six vectors in \(\mathbb F_2^3\) is still additional data unless it is derived from a specified incidence/boundary operator.

In particular, this cellulation alone does not prove that the seven Fano lines arise from the spherical construction. The Fano derivation remains **OPEN**.

The quotient cell structure is a triangulation of the antipodal quotient \(S^2/(x\sim -x)=\mathbb{RP}^2\), with 4 vertex-orbits, 9 edge-orbits, and 6 face-orbits. This is a useful exact combinatorial object for the next incidence calculation. It is a triangulated projective plane, not an embedding of the Fano plane in the real projective plane.

## 7. Next computation

Construct the quotient incidence data:
1. list the 4 antipodal vertex-orbits;
2. list the 9 antipodal edge-orbits;
3. list the 6 antipodal triangle-orbits;
4. form the vertex-edge and edge-face boundary matrices over \(\mathbb F_2\);
5. determine whether a canonical rank-three quotient or a natural seven-point incidence structure can be extracted.

Only if this calculation produces the seven Fano triples without arbitrary relabelling can the geometric Vesica/cube-to-Fano bridge be promoted from **OPEN** to **PROVED**.
