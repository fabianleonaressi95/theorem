# GEOM-NARESSI-41 — Fano incidence carried by the quaternionic Singer orbit

**Parent:** GEOM-NARESSI-39 and GEOM-NARESSI-40  
**Status:** exact abstract incidence identification; geometric realization in the quaternionic projective plane remains OPEN / obstructed for the displayed orbit.

## 1. The seven quaternionic defect vectors

Let
\[
q=\cos(\pi/7)+i\sin(\pi/7),\qquad \varphi=\operatorname{Ad}_q.
\]
Then \(\varphi\) has exact order seven. For the Pappus witness \(a=i,b=j\),
\[
d_r:=\varphi^r([i,j])=\varphi^r(2k)
=2\left(-\sin\frac{2\pi r}{7}\,j+\cos\frac{2\pi r}{7}\,k\right),
\quad r\in\mathbb Z/7.
\]
These are seven distinct nonzero vectors on the Euclidean circle of radius \(2\) in the imaginary \(jk\)-plane, and
\[
\varphi(d_r)=d_{r+1}.
\]
Thus the defect orbit is a regular \(C_7\)-set.

## 2. The Fano difference-set incidence on the same labels

Set \(P=\mathbb Z/7\mathbb Z\), and define seven triples
\[
L_s=s+D,\qquad D=\{0,1,3\},\quad s\in\mathbb Z/7.
\]
Explicitly:
\[
\begin{array}{c|c}
s&L_s\\\hline
0&\{0,1,3\}\\
1&\{1,2,4\}\\
2&\{2,3,5\}\\
3&\{3,4,6\}\\
4&\{4,5,0\}\\
5&\{5,6,1\}\\
6&\{6,0,2\}
\end{array}
\]
The six ordered nonzero differences of \(D\) are
\[
D-D\setminus\{0\}=\{1,2,3,4,5,6\}\pmod7,
\]
each occurring exactly once. Hence every pair of distinct labels lies in exactly one translate \(L_s\). This is the \((7,3,1)\) difference-set design, i.e. the Fano plane. The translation \(r\mapsto r+1\) sends \(L_s\) to \(L_{s+1}\), so it is a Singer cycle of this incidence structure.

Consequently the label map
\[
f:P\longrightarrow\{d_0,\ldots,d_6\},\qquad f(r)=d_r
\]
is an equivariant bijection of regular \(C_7\)-sets. Pulling the Fano blocks across this bijection equips the seven quaternionic defect vectors with an **abstract** Fano incidence structure. This is a legitimate incidence structure on the orbit, not yet incidence inherited from \(PG(2,\mathbb H)\).

## 3. Explicit linear Fano model over \(\mathbb F_2\)

The same cyclic incidence can be realized linearly over \(\mathbb F_2\). Let
\[
M=\begin{pmatrix}
0&0&1\\
1&0&1\\
0&1&0
\end{pmatrix},\qquad v_0=\begin{pmatrix}1\\0\\0\end{pmatrix},
\qquad v_r=M^rv_0.
\]
The matrix is the companion matrix of \(t^3+t+1\), which is irreducible over \(\mathbb F_2\). Direct multiplication gives \(M^7=I\), and \(v_0,\ldots,v_6\) are exactly the seven nonzero vectors of \(\mathbb F_2^3\). Moreover
\[
v_0+v_1+v_3=0,
\]
and therefore, for every \(s\),
\[
v_s+v_{s+1}+v_{s+3}=M^s(v_0+v_1+v_3)=0.
\]
Thus the triples \(L_s\) are precisely the seven projective lines of \(PG(2,2)\), with \(M\) acting as a Singer generator. This gives an explicit incidence-preserving map from the cyclic label model to the standard vector model of the Fano plane.

The composite \(d_r\mapsto r\mapsto v_r\) is a \(C_7\)-equivariant **set bijection** from the quaternionic defect orbit to the seven Fano points. It does not assert an \(\mathbb R\)-linear, quaternionic-projective, or Pappus-configuration-preserving map.

## 4. Exact obstruction to ordinary Euclidean collinearity of the defect orbit

All \(d_r\) lie on one nondegenerate Euclidean circle in the \(jk\)-plane. A Euclidean line intersects a circle in at most two points. Hence no three distinct \(d_r\) are collinear in that plane.

Every Fano line contains three distinct points. Therefore no assignment of the Fano lines \(L_s\) to ordinary straight lines in the \(jk\)-plane can make the displayed seven defect vectors into a Euclidean point-line realization of the Fano plane.

This is an exact geometric obstruction for this particular orbit embedded as these seven vectors in the real \(jk\)-plane. It does not rule out a different projective embedding, a higher-dimensional incidence realization, or a construction using additional geometric data.

## 5. Consequence for Pappus and Singer

We now have three precisely separated facts:

1. **Pappus defect:** \([i,j]=2k\ne0\) in the quaternionic division ring.
2. **Quaternionic transport:** an external \(C_7\leq\operatorname{Aut}(\mathbb H)\) transports this defect through seven distinct vectors.
3. **Fano incidence:** the same cyclic labels support the exact Singer difference-set design and the standard \(PG(2,2)\) vector model.

The identification in item 3 is canonical once the base label and the difference set \(D=\{0,1,3\}\) are fixed. The link between items 2 and 3 is equivariant at the level of labels, but not yet a geometric morphism of projective planes. In particular, it does not turn the quaternionic Pappus failure into a Fano-plane Pappus failure: the Fano plane is over \(\mathbb F_2\), and the finite division-ring theorem forces every finite division ring to be a field.

## 6. Epistemic register

- **EXACT_CERTIFICATE:** seven distinct quaternionic defect vectors and exact \(C_7\)-transport.
- **EXACT_CERTIFICATE:** \(D=\{0,1,3\}\) gives the Fano \((7,3,1)\) design.
- **EXACT_CERTIFICATE:** the displayed \(3\times3\) binary matrix \(M\) has order seven and realizes the Fano Singer cycle.
- **EXACT_EQUIVARIANT_SET_BIJECTION:** defect orbit to Fano points, via the shared cyclic labels.
- **EXACT_OBSTRUCTION:** the seven defect vectors cannot realize Fano lines as ordinary Euclidean straight lines in their \(jk\)-plane.
- **OPEN:** a projective/geometric morphism from the quaternionic Pappus configuration to the Fano plane; an incidence construction preserving the Pappus cross-configuration; a canonical bridge to the GEOM-NARESSI-38 operatorial residual.

## 7. References

The standard cyclic Fano difference-set description \(D=\{0,1,3\}\) and its seven translates are recorded in the block-design literature; see Godsil's notes on block designs and the explicit difference table in the cited design-theory notes. The computations above are independently elementary and are encoded explicitly here.
