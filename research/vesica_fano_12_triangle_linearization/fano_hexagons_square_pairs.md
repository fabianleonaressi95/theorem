# The seven Fano points as four spherical hexagons and three antipodal square pairs

**Status: EXACT_COMBINATORIAL + exact spherical realization on the radially projected cube.**
This is the geometric refinement of the K4 cycle-space construction.

## 1. The antipodal quotient map is a two-sheeted graph covering

Take the cube graph \(Q_3\) with vertices \(\{0,1\}^3\), and identify each vertex \(v\) with its bitwise complement \(\bar v\). Choose quotient vertices
\[
A=[000],\quad B=[001],\quad C=[010],\quad D=[011].
\]
The quotient graph is \(K_4\), with edges
\[
AB,AC,AD,BC,BD,CD.
\]
Every quotient edge has two lifts, exchanged by antipodality. Thus \(Q_3\to K_4\) is a two-sheeted graph covering.

## 2. Four triangles of K4 lift to four antipodally invariant hexagons

Each 3-cycle in \(K_4\) has a connected six-edge lift in \(Q_3\). The four triangles and one explicit lift each are:

| Quotient triangle | Lifted cube 6-cycle |
|---|---|
| \(ABC\) | \(000-001-101-111-110-010-000\) |
| \(ABD\) | \(000-001-011-111-110-100-000\) |
| \(ACD\) | \(000-010-011-111-101-100-000\) |
| \(BCD\) | \(001-101-100-110-010-011-001\) |

Each cycle contains three antipodal vertex pairs. Antipodality acts on the six vertices as a half-turn (shift by three places). Under radial projection of the cube boundary to \(S^2\), each lifted cycle becomes a spherical geodesic hexagon: each cube edge lies in a plane through the origin, so its radial image is a great-circle arc.

In particular, any two selected cycles (for example \(ABC\) and \(ABD\)) give two explicitly constructed spherical hexagons. The full cube symmetry supplies four such hexagons, not just two.

## 3. Three Hamiltonian cycles of K4 lift to the three opposite square-face pairs

The remaining three nonzero elements of the binary cycle space are the three Hamiltonian 4-cycles:
\[
ACBD,\qquad ABCD,\qquad ABDC
\]
(where the cycle notation lists vertices in cyclic order).

Each Hamiltonian cycle lifts to two disjoint 4-cycles in \(Q_3\), and these are exactly one pair of opposite cube faces. The three pairs are:
- faces \(x=0\) and \(x=1\);
- faces \(y=0\) and \(y=1\);
- faces \(z=0\) and \(z=1\).

After radial projection these are the six spherical quadrilateral cells, grouped into three antipodal pairs.

Thus the seven nonzero cycles of \(K_4\) have a direct geometric interpretation:
\[
\boxed{7=4\text{ spherical hexagons}+3\text{ antipodal square-face pairs}.}
\]
The six square faces and the four hexagons are not arbitrary additions: they are the lifts of the four triangles and three Hamiltonian cycles of the same quotient graph \(K_4\).

## 4. Fano incidence is symmetric difference of these seven geometric cycles

Identify a cycle with its edge set in \(E(K_4)\). Addition in \(Z_1(K_4;\mathbb F_2)\) is symmetric difference:
\[
C_1+C_2=C_1\triangle C_2.
\]
For distinct nonzero cycles \(C_1,C_2\), the third point on their Fano line is the unique cycle
\[
C_3=C_1\triangle C_2.
\]
Therefore each Fano line is a triple of the seven geometric cycle types whose symmetric difference is empty.

This gives a geometric dictionary for all seven Fano points:
- four points represented by spherical hexagons (the lifts of quotient triangles);
- three points represented by antipodal pairs of spherical squares (the lifts of quotient Hamiltonian cycles).

The Fano lines are not asserted to be Pascal, Pappus, or Desargues incidences. Those classical theorems concern projective point-line configurations; identifying particular Pascal/Pappus/Desargues configurations with these seven cycle classes requires an additional incidence-preserving map, still to be constructed.

## 5. Relation to the six squares and two selected hexagons

The user's six-square/two-hexagon picture is now contained in a canonical symmetric structure:
- all six squares are exactly the three opposite-face pairs;
- two chosen hexagons are two of the four hexagons listed above;
- the other two hexagons are forced by the remaining two triangles of \(K_4\).

A choice of two distinguished hexagons can be made geometrically, but it is not invariant under the full cube symmetry unless additional data (for example a distinguished axis or Vesica pole pair) selects them.

## 6. Exact scope

- **EXACT_COMBINATORIAL:** \(Q_3/\{v\sim\bar v\}\cong K_4\).
- **EXACT_COMBINATORIAL:** the seven nonzero cycles of \(K_4\) split into four triangles and three Hamiltonian 4-cycles.
- **EXACT_GEOMETRIC:** the four triangles lift to four antipodally invariant spherical geodesic hexagons; the three Hamiltonian cycles lift to three pairs of opposite spherical square faces.
- **EXACT_COMBINATORIAL:** symmetric difference gives the seven Fano lines.
- **OPEN:** matching the classical Pascal/Pappus/Desargues configurations of the original Vesica construction with this cycle-space incidence structure.

The resulting unified chain is
\[
S^2\supset \rho(\partial[-1,1]^3)
\longrightarrow Q_3/\mathbb Z_2\cong K_4
\longrightarrow Z_1(K_4;\mathbb F_2)\setminus\{0\}
\cong PG(2,\mathbb F_2),
\]
with the seven Fano points realized as four hexagons and three antipodal square pairs.


## 7. Full seven-line incidence certificate

Fix the point labels:
\[
\begin{array}{c|l}
p_1&H_{ABC}\\
p_2&H_{ABD}\\
p_3&S_{ACBD}\\
p_4&H_{ACD}\\
p_5&S_{ABCD}\\
p_6&S_{ABDC}\\
p_7&H_{BCD}
\end{array}
\]
Here \(H\) denotes a lifted spherical hexagon and \(S\) an antipodal pair of opposite square faces. The seven Fano lines are exactly
\[
123,\quad145,\quad167,\quad246,\quad257,\quad347,\quad356.
\]
Their geometric meanings are:
- \(123=(H_{ABC},H_{ABD},S_{ACBD})\);
- \(145=(H_{ABC},H_{ACD},S_{ABCD})\);
- \(167=(H_{ABC},S_{ABDC},H_{BCD})\);
- \(246=(H_{ABD},H_{ACD},S_{ABDC})\);
- \(257=(H_{ABD},S_{ABCD},H_{BCD})\);
- \(347=(S_{ACBD},H_{ACD},H_{BCD})\);
- \(356=(S_{ACBD},S_{ABCD},S_{ABDC})\).

With rows ordered as \(123,145,167,246,257,347,356\), the incidence matrix is
\[
M=\begin{pmatrix}
1&1&1&0&0&0&0\\
1&0&0&1&1&0&0\\
1&0&0&0&0&1&1\\
0&1&0&1&0&1&0\\
0&1&0&0&1&0&1\\
0&0&1&1&0&0&1\\
0&0&1&0&1&1&0
\end{pmatrix}.
\]
Exact finite checks give:
- every row sum is 3 (each line has three points);
- every column sum is 3 (each point lies on three lines);
- every pair of distinct points occurs together in exactly one row;
- every pair of distinct rows intersects in exactly one column;
- \(\operatorname{rank}_{\mathbb F_2}(M)=4\).

These properties are a complete finite incidence certificate for the Fano plane under the stated point labelling. The Pascal line already obtained corresponds to \(356\), the line consisting of the three square-pair points. This is a match of one incidence triple under the edge/cycle dictionary, not a claim that the real Pascal configuration itself is a Fano subplane.

**Status: EXACT_COMBINATORIAL incidence certificate.** The construction of further real Pappus/Desargues configurations and their relation to this finite incidence certificate remains OPEN.
