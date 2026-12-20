# T252 research note — chain-level linking of the T117 Möbius cycle

T252 strengthens the T248→T251 excision argument by turning the unique filling coface at the selected edge into a local transverse intersection certificate.

Set \(e=(\{0\},\{0,1\})=(1,3)\). Its simplicial link is
\[
\operatorname{Lk}_{\Delta(B_6^\circ)}(e)
 =\Delta((\{0,1\},[6]))\cong\Delta(B_4^\circ)\cong S^2.
\]
The link has exact face vector \((14,36,24)\), and models the normal directions at an interior point of \(e\).

The audit reconstructs the complete boundary of the T247 24-triangle chain \(C_{24}\) over \(\mathbb F_2\) and checks \(\partial C_{24}=Z_{12}\). It then lists all 2-simplices containing \(e\). There is exactly one, with opposite vertex mask \(7\), corresponding to the normal direction \(\{0,1,2\}\).

Take a sufficiently small PL normal 2-sphere \(D_p\) around an interior point of \(e\). Only cofaces containing \(e\) meet the corresponding small normal ball. The unique selected coface therefore gives
\[
C_{24}\cdot D_p=1,\qquad
\operatorname{lk}(Z_{12},D_p)=1\pmod2.
\]
The link vertex \(\{0,1,2\}\) records the direction of this transverse intersection; it is not claimed to be the literal global intersection of the unperturbed filling with the abstract link subcomplex.

The meridian character of the standard unknotted-sphere complement sends the generator of \(\pi_1(S^4\setminus D_p)\cong\mathbb Z\) to \(-1\), and hence restricts to the T117 holonomy. This last step is a standard topological deduction, not a numerical computation.

No assertion is made that the whole T248 curvature support lies on \(D_p\), that the defect is \(S_6\)-invariant, or that it is a Sagnotti crosscap/anomaly-cancellation object.

**Status:** exact finite boundary/coface certificate plus standard PL normal-slice and complement deductions; physical identification remains OPEN.
