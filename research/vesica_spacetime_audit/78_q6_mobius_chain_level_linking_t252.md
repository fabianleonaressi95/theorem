# T252 research note — chain-level linking of the T117 Möbius cycle

T252 closes a precise gap in the T248→T251 excision argument. It does not merely repeat that one triangle of the filling is incident to the selected edge: it constructs the simplicial intersection of the actual filling chain with the normal-link sphere.

Set \(e=(\{0\},\{0,1\})=(1,3)\), and let
\[
D=\operatorname{Lk}_{\Delta(B_6^\circ)}(e)
 =\Delta((\{0,1\},[6]))\cong\Delta(B_4^\circ)\cong S^2.
\]
The link has exact face vector \((14,36,24)\), and is disjoint from the vertices of \(Z_{12}\).

The audit reconstructs the complete boundary of the T247 24-triangle chain \(C_{24}\) over \(\mathbb F_2\) and checks \(\partial C_{24}=Z_{12}\). It then lists all 2-simplices containing \(e\). There is exactly one, with opposite vertex mask \(7\), corresponding to \(\{0,1,2\}\). Thus the chain/link intersection is one point mod two:
\[
C_{24}\cap D=\{\{0,1,2\}\},\qquad C_{24}\cdot D=1.
\]
Since \(D\cap Z_{12}=\varnothing\), this gives
\[
\operatorname{lk}(Z_{12},D)=C_{24}\cdot D=1\pmod2.
\]

The meridian character of the standard unknotted-sphere complement sends the generator of \(\pi_1(S^4\setminus D)\cong\mathbb Z\) to \(-1\), and hence restricts to the T117 holonomy. This last step is a standard topological deduction, not a numerical computation.

No assertion is made that the whole T248 curvature support lies on \(D\), that the defect is \(S_6\)-invariant, or that it is a Sagnotti crosscap/anomaly-cancellation object.

**Status:** exact finite chain/link certificate plus standard PL complement deduction; physical identification remains OPEN.
