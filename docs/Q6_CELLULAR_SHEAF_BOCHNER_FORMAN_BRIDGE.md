# Q6 Cellular-Sheaf Bochner–Forman Bridge

**Status:** research note; exact degree-zero construction proved under the stated hypotheses. The degree-one extension and any Q6 Forman-curvature bound remain open.

**Related work:** F. M. Guadagnuolo, A. Borgi, D. Thanou, P. Liò, “A Bochner–Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion”, arXiv:2610.28455 (2026), https://arxiv.org/abs/2610.28455.

## 1. Scope and epistemic discipline

This note records a precise bridge between the cellular-sheaf Bochner–Weitzenböck decomposition of Guadagnuolo–Borgi–Thanou–Liò and the rank-two spinorial connection on the six-cube \(Q_6\). It does **not** claim that their degree-one curvature theorem has already been established for the Q6 square complex.

We use the labels:

- **PROVED:** follows from the displayed definitions and hypotheses.
- **OPEN:** requires a separate construction, verification, or theorem.
- No numerical claim is made in this note.

The Q6 1-skeleton has \(64\) vertices and \(192\) edges, is 6-regular, and its cubical 2-skeleton has \(240\) square faces.

## 2. The block Bochner–Forman decomposition

Let \(H=(H_{uv})\) be a real symmetric block matrix with equal block size \(d\). For a real matrix \(A\), define its left matrix absolute value by
\[
|A|=(AA^\mathsf T)^{1/2}.
\]
Define
\[
B_{uv}=H_{uv}\quad(u\ne v),\qquad
B_{uu}=\sum_{v\ne u}|H_{uv}|,
\]
and
\[
F=H-B.
\]
Then \(H=B+F\), \(F\) is block diagonal, and \(B\succeq0\). The diagonal blocks of \(F\) are
\[
F_{uu}=H_{uu}-\sum_{v\ne u}|H_{uv}|.
\]
In general, \(F\) is not positive semidefinite.

For the sheaf Laplacian \(H_0=\delta_0^\ast\delta_0\) on a graph, with vertex stalks \(V_v\), edge stalks \(V_e\), and restrictions \(R_{ve},R_{ue}\) for an edge \(e=(u,v)\), the energy is
\[
x^\mathsf T H_0x
=\sum_{e=(u,v)}\|R_{ue}x_u-R_{ve}x_v\|^2.
\]
Consequently,
\[
(H_0)_{uu}=\sum_{e\ni u}R_{ue}^\mathsf T R_{ue},\qquad
(H_0)_{uv}=-R_{ue}^\mathsf T R_{ve}
\]
when \(u,v\) are joined by the edge \(e\), and the off-diagonal block is zero otherwise.

## 3. Spinorial transport as an orthogonal block connection

Let
\[
\rho:SU(2)\longrightarrow SO(4)
\]
be the realification of the fundamental complex two-dimensional representation. We identify \(\mathbb C^2\) with \(\mathbb R^4\), equipped with its standard real inner product. For each oriented Q6 edge \(e=(u,v)\), let \(A_e\in SU(2)\), and write \(U_e=\rho(A_e)\in SO(4)\).

Choose positive scalar edge weights \(w_e>0\) and define graph-sheaf restrictions
\[
R_{ue}=\sqrt{w_e}\,I_4,\qquad
R_{ve}=\sqrt{w_e}\,U_e^\mathsf T.
\]
The corresponding off-diagonal Laplacian block is
\[
(H_0)_{uv}=-w_eU_e^\mathsf T.
\]
Since \(U_e\) is orthogonal,
\[
|(H_0)_{uv}|=w_eI_4.
\]
The diagonal block is
\[
(H_0)_{uu}=\sum_{e\ni u}w_eI_4
=\sum_{v\sim u}|(H_0)_{uv}|.
\]
Thus the Forman diagonal residual vanishes:
\[
\boxed{F_0=0,\qquad B_0=H_0.}
\]

The associated quadratic form can be written, with the edge orientation convention above, as
\[
x^\mathsf T B_0x
=\sum_{e=(u,v)}w_e\|x_u-U_e^\mathsf T x_v\|^2.
\]
Equivalently, after reversing the edge convention, it is the usual squared covariant difference. This is an exact graph-level realization of the paper's Bochner block form, not a claim about a sheaf on the filled square complex.

**Result 1 — Q6 degree-zero spinorial realization (PROVED).**  
For any assignment of \(SU(2)\) edge transports and positive scalar edge weights on the Q6 1-skeleton, the above rank-four real graph sheaf has \(F_0=0\) and its sheaf Laplacian is precisely the connection energy.

The statement uses only the 1-skeleton. It does not require the plaquette holonomies to be trivial.

## 4. Kernel as the common fixed space of holonomy

Assume the Q6 graph is connected and every edge transport is invertible. A zero-energy section satisfies
\[
x_v=U_e x_u
\]
along every oriented edge (with inverse transport on the reversed edge). Choosing a base vertex, parallel transport determines all vertex values from the base value. The base value must be fixed by every cycle holonomy. Hence
\[
\ker B_0\cong
\bigcap_{\gamma\in\pi_1(Q_6^{(1)})}
\operatorname{Fix}\bigl(\rho(A_\gamma)\bigr).
\]

For the realification of the fundamental representation of \(SU(2)\), a group element has a nonzero fixed vector only if it is the identity: the complex eigenvalues of a nonidentity \(SU(2)\) matrix are \(e^{i\theta},e^{-i\theta}\), and eigenvalue \(1\) occurs only for the identity element. Therefore
\[
\dim_{\mathbb R}\ker B_0=
\begin{cases}
4,& A_\gamma=I_2\text{ for every closed walk }\gamma,\\
0,& \text{at least one closed-walk holonomy is nonidentity}.
\end{cases}
\]

**Result 2 — spinorial kernel dichotomy (PROVED).**  
The preceding \(4/0\) alternative holds for the connected Q6 graph under the stated realified fundamental \(SU(2)\) representation and invertible edge transports. It is not a statement about arbitrary orthogonal representations, where nontrivial holonomies can have nonzero fixed subspaces.

## 5. Antipodal equivariance and quotient counts

Let \(a(v)=v+\mathbf 1\) on \((\mathbb Z_2)^6\), where \(\mathbf 1=(1,1,1,1,1,1)\). This involution acts freely on vertices, edges, and square faces. Its orbit counts are
\[
64/2=32\quad\text{vertices},\qquad
192/2=96\quad\text{edges},\qquad
240/2=120\quad\text{square faces}.
\]

Suppose the edge transports obey
\[
A_i(v+\mathbf1)=R\,A_i(v)\,R^{-1}
\]
for a fixed \(R\in SU(2)\). Then the induced real transports obey the corresponding relation under \(\rho(R)\). For a square \(f=(v;i,j)\), define the oriented plaquette holonomy
\[
H_{ij}(v)=
A_j(v)^{-1}A_i(v+e_j)^{-1}A_j(v+e_i)A_i(v).
\]
The antipodal relation implies
\[
H_{ij}(v+\mathbf1)=R\,H_{ij}(v)\,R^{-1}.
\]
In particular, conjugacy-invariant quantities such as trace agree on antipodal square representatives.

This is a covariance statement. It does not imply that the holonomy is trivial.

## 6. The filled-square obstruction

There is a structural distinction between a graph sheaf and an ordinary cellular sheaf on the filled cubical 2-complex.

An ordinary cellular sheaf is a functor on the face poset. For a square \(f\) and one of its vertices \(v\), the restriction map from the vertex stalk to the face stalk must be independent of which of the two incident edge faces is used to compose the restrictions. If all these restriction maps are invertible and are identified with the prescribed parallel transports, equality of the two compositions forces the transport around the square to be the identity:
\[
H_{ij}(v)=I_2.
\]

Thus the following three requirements are incompatible whenever a nontrivial square holonomy is present:

1. an ordinary cellular sheaf on the **filled** Q6 square complex;
2. invertible restrictions along all face-poset incidences;
3. nontrivial prescribed \(SU(2)\) plaquette holonomy.

This is not a defect in the graph-level construction in Sections 3–4: that construction lives on the 1-skeleton and can carry curvature around graph cycles.

Possible research routes for a genuinely curved 2-dimensional theory are:

- retain the graph sheaf for degree zero and introduce face curvature as additional independent data;
- allow noninvertible face restrictions, while rechecking which theorems from the cited paper still apply;
- formulate a curved cochain object with an explicit curvature defect. If its differential satisfies \(\delta_1\delta_0\ne0\), it is not an ordinary cochain complex, and the Hodge/cohomology claims must be reformulated rather than imported unchanged.

**Result 3 — filled-square flatness obstruction (PROVED).**  
Under the functoriality and invertibility assumptions just stated, nontrivial square holonomy is impossible. The obstruction is categorical and independent of the numerical details of Q6.

## 7. What cannot yet be imported from the paper

The cited paper's degree-one operator has a Bochner–Weitzenböck decomposition
\[
H_1^\mathcal F
=\delta_0^\mathcal F(\delta_0^\mathcal F)^\ast
+(\delta_1^\mathcal F)^\ast\delta_1^\mathcal F,
\qquad
\operatorname{Ric}_\mathcal F=F_1^\mathcal F.
\]
Under its hypotheses, if \(F_1^\mathcal F\succeq0\), then
\[
\ker H_1^\mathcal F=\ker B_1^\mathcal F\cap\ker F_1^\mathcal F.
\]
Its low-dimensional cohomology bound requires the geometric and sheaf-theoretic hypotheses in the paper; it is not a universal bound for every finite square complex.

In particular, the Q6 square complex is not a combinatorial 2-manifold: the link of each vertex in its 2-skeleton is the complete graph \(K_6\), not a cycle. Therefore the paper's \(nd\) estimate for \(n\le3\) cannot simply be specialized to \(n=2,d=4\) to claim an upper bound of \(8\) on \(H^1\). A general bound involving the paper's local homological-dimension parameter would require computing that parameter for the precise Q6 complex and verifying all remaining hypotheses.

The following remain **OPEN**:

- construction of a compatible degree-one sheaf/cellular operator for the desired curved Q6 spinorial data;
- computation and sign analysis of \(F_1\) for that construction;
- applicability of the paper's cohomological theorem to the chosen Q6 model;
- any numerical spectrum, rank, or cohomology claim for the new degree-one model.

## 8. Verification targets

A follow-up implementation should test, independently:

1. \(U_e^\mathsf TU_e=I_4\) for all 192 oriented-edge representatives;
2. symmetry and positive semidefiniteness of the assembled \(64\cdot4\) dimensional graph Laplacian;
3. \(F_0=0\) exactly for scalar positive weights and orthogonal transports;
4. gauge covariance of the edge blocks and invariance of the spectrum;
5. antipodal covariance on all edge representatives;
6. the \(4/0\) kernel dichotomy on controlled flat and non-flat test connections;
7. all 240 square holonomies and their antipodal conjugacy relation.

No such computational results are asserted here. In particular, the full set of 240 face holonomies is a verification target, not a completed computation.

## 9. Bibliographic record

F. M. Guadagnuolo, A. Borgi, D. Thanou, P. Liò, *A Bochner–Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion*, arXiv:2610.28455, 2026. https://arxiv.org/abs/2610.28455

The present note is a Q6-specific mathematical comparison and does not claim authorship of, or priority over, the cited decomposition.
