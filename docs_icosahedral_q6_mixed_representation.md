# Icosahedral–dodecahedral and Q6 mixed cyclic representation

## Status and scope

This note gives a finite-dimensional representation-theoretic bridge between:

1. the icosahedral rotation group acting on the dodecahedron and truncated icosahedron;
2. an independent internal three-state cyclic degree of freedom;
3. the two commuting cyclic line-position rotations on the Q6 hexagram space.

The construction proves an equivariant **representation embedding** of the 64-dimensional Q6 vertex space into a 180-dimensional mixed truncated-icosahedron/internal space. It does not prove a geometric embedding of the soccer-ball surface into Q6, an equivalence of cellular chain complexes, or an intertwining of the two graph Laplacians. Those are separate questions.

The code audit is `scripts/audit_icosahedral_q6_mixed_representation.py`; regression tests are in `tests/test_icosahedral_q6_mixed_representation.py`.

## 1. Icosahedron, dodecahedron, and truncated icosahedron

Let (I) be the icosahedral graph. It has 12 vertices, 30 edges, and 20 triangular faces.

The dodecahedron is the dual polyhedron:
- its 20 vertices correspond to the 20 triangular faces of (I);
- its 30 edges correspond to pairs of icosahedral faces sharing an edge;
- its 12 pentagonal faces correspond to the 12 vertices of (I).

Thus its Euler characteristic is (20-30+12=2).

The truncated icosahedron is built by replacing each icosahedral vertex by a pentagonal ring. Its 60 vertices can be indexed by the 60 directed edges ((u,v)) of (I). Its edges are:
- ((u,v)sim(v,u)), one for each original icosahedral edge;
- ((u,v)sim(u,w)), whenever ({u,v,w}) is an icosahedral triangular face.

This gives 60 vertices and 90 edges. The truncation has 12 pentagons and 20 hexagons, hence 32 faces and Euler characteristic (60-90+32=2).

## 2. A spatial order-three rotation

Choose a 120-degree icosahedral rotation about an axis through the centres of a pair of opposite triangular faces. Let (g) denote its permutation on the 12 vertices of (I). It has order three and no fixed icosahedral vertex.

It induces two permutation representations.

### 2.1 Dodecahedral vertices

The dodecahedral vertices are the 20 triangular faces of (I). The selected rotation fixes the two axial faces and permutes the other 18 faces in six cycles of length three.

Consequently, for the 20-dimensional permutation matrix (R_D):
[
R_D^3=I_{20},qquad operatorname{tr}R_D
=operatorname{tr}R_D^2=2.
]

For (omega=e^{2pi i/3}), define
[
P_r^D=rac13left(I+omega^{-r}R_D+
omega^{-2r}R_D^2ight),quad r=0,1,2.
]

The character multiplicities are
[
operatorname{rank}P_0^D=rac{20+2+2}{3}=8,
]
[
operatorname{rank}P_1^D
=operatorname{rank}P_2^D
=rac{20+2omega+2omega^2}{3}=6.
]

Therefore the dodecahedral vertex representation restricts to (C_3) as
[
mathbb C^{20}simeq 8chi_0oplus6chi_1oplus6chi_2.
]

### 2.2 Truncated-icosahedron vertices

The 60 directed edges ((u,v)) are permuted by
[
(u,v)longmapsto(g(u),g(v)).
]

Because (g) has no fixed original vertex, this induced action has no fixed directed edge. Its 60 vertices split into 20 cycles of length three. If (R_S) is the corresponding (60	imes60) permutation matrix, then
[
R_S^3=I_{60},qquad
operatorname{tr}R_S=operatorname{tr}R_S^2=0.
]

Its character projectors
[
P_r^S=rac13left(I+omega^{-r}R_S+
omega^{-2r}R_S^2ight)
]
therefore all have rank 20:
[
mathbb C^{60}simeq20chi_0oplus20chi_1oplus20chi_2.
]

## 3. Add an independent internal cyclic degree of freedom

Let (mathcal H_{mathrm{int}}=mathbb C^3), with
[
C=
egin{pmatrix}
0&0&1\
1&0&0\
0&1&0
end{pmatrix},qquad C^3=I_3.
]

The mixed space is
[
mathcal H_{mathrm{mix}}=mathbb C^{60}otimesmathbb C^3
simeqmathbb C^{180}.
]

The commuting operators are
[
S_{mathrm{sp}}=R_Sotimes I_3,qquad
S_{mathrm{int}}=I_{60}otimes C.
]

They generate (C_3^{mathrm{sp}}	imes C_3^{mathrm{int}}), a subgroup of
(A_5	imes C_3^{mathrm{int}}). This does **not** put (C_3	imes C_3)
inside (A_5): the second cyclic factor is internal, not a second
independent spatial icosahedral rotation.

The internal character projectors are
[
Q_s=rac13(I+omega^{-s}C+omega^{-2s}C^2).
]
Each has rank one. The nine mixed projectors are
[
mathscr P_{rs}=P_r^Sotimes Q_s,qquad r,sin{0,1,2}.
]

They are pairwise orthogonal, self-adjoint idempotents and sum to
(I_{180}). Every mixed sector has dimension
[
operatorname{rank}mathscr P_{rs}=20.
]

## 4. Q6 representation and the embedding theorem

Let
[
mathcal H_{Q6}=(mathbb C^2)^{otimes6}
=mathcal H_Totimesmathcal H_T,
]
where (mathcal H_T=(mathbb C^2)^{otimes3}). On one trigram set
[
U|b_1b_2b_3angle=|b_3b_1b_2angle.
]
Then (U^3=I_8), and
[
U_L=Uotimes I_8,qquad U_U=I_8otimes U.
]

The one-trigram character multiplicities are (4,2,2): the states
(000) and (111) are fixed, while the other six states form two
three-cycles. Hence the nine Q6 sector dimensions are
[
(d_{rs})=
egin{pmatrix}
16&8&8\
8&4&4\
8&4&4
end{pmatrix}.
]

Every (d_{rs}le20). Thus each Q6 character sector fits inside the
corresponding 20-dimensional mixed sector.

### Theorem (equivariant isometric embedding)

There exists an isometry
[
J:mathcal H_{Q6}longrightarrowmathcal H_{mathrm{mix}}
]
such that
[
S_{mathrm{sp}}J=JU_L,qquad
S_{mathrm{int}}J=JU_U,qquad J^dagger J=I_{64}.
]

**Construction.** For each ((r,s)), choose an orthonormal eigenbasis
(B^Q_{rs}) of the Q6 sector and an orthonormal eigenbasis
(B^M_{rs}) of the mixed sector, both with eigencharacters
((omega^r,omega^s)). Since (d_{rs}le20), define
[
J_{rs}=B^M_{rs}
egin{bmatrix}I_{d_{rs}}\0_{(20-d_{rs})	imes d_{rs}}end{bmatrix}
(B^Q_{rs})^dagger.
]
Then
[
J=sum_{r,s}J_{rs}
]
is an isometry and intertwines both cyclic generators.

The implementation distinguishes the normalized constant vector
\[
q_0=\frac1{8}\sum_{x\in T\times T}|x\rangle
\]
from the K'un basis state \(|000;000\rangle\). The former is the
zero mode of the connected Q6 graph Laplacian; the latter is a
distinguished invariant reference state, but is not spatially uniform.
The intertwiner is normalized by
\[
Jq_0=\Omega_{180}
=\frac1{\sqrt{180}}\sum_{v=1}^{60}\sum_{a=0}^{2}|v,a\rangle.
\]
Consequently
\[
|\langle\Omega_{180},J|000;000\rangle|=1/8,
\]
so K'un and the graph-Laplacian constant mode remain distinct.

## 5. Laplacians and invariant sectors

The truncated-icosahedron graph is 3-regular. Its graph Laplacian is
[
L_S=3I_{60}-A_S.
]
Since the chosen rotation is a graph automorphism,
[
[R_S,L_S]=0.
]

On the internal three-cycle set
[
L_{mathrm{int}}=2I_3-C-C^dagger.
]
The mixed Laplacian
[
L_{mathrm{mix}}=L_Sotimes I_3+I_{60}otimes L_{mathrm{int}}
]
commutes with both cyclic generators. Therefore
[
[L_{mathrm{mix}},mathscr P_{rs}]=0
]
for all nine sectors.

Likewise, the standard six-cube vertex Laplacian
[
L_{Q6}=6I_{64}-sum_{j=1}^{6}X_j
]
commutes with (U_L) and (U_U), so its nine Q6 sectors are invariant.

## 6. Equivariant chain-level lift

Let \(Q^{(2)}\) be the cubical 2-skeleton of the six-cube. Its
oriented chain dimensions are
\[
(\dim C_0^Q,\dim C_1^Q,\dim C_2^Q)=(64,192,240).
\]
Let \(X^{(2)}\) be the 2-skeleton of the product of the truncated
icosahedral sphere with the internal three-cycle. Its cells are:
- vertices: \(60\cdot3=180\);
- edges: \(90\cdot3+60\cdot3=450\);
- faces: \(32\cdot3+90\cdot3=366\).

Thus
\[
(\dim C_0^X,\dim C_1^X,\dim C_2^X)=(180,450,366).
\]
For a spatial edge \(e\) and internal edge \(f\), the product
boundary uses the Koszul sign:
\[
\partial(e\times f)=\partial e\times f-e\times\partial f.
\]
The audit constructs all 366 target 2-cells and checks
\(\partial_1^X\partial_2^X=0\).

Write \(B_1^Q:C_1^Q\to C_0^Q\) and
\(B_1^X:C_1^X\to C_0^X\) for the oriented graph-boundary matrices.
The six-cube and product graph are connected. Since \(J\) maps
normalized constants to normalized constants, every column of
\(JB_1^Q\) has zero sum and lies in \(\operatorname{im}B_1^X\).

Define
\[
F_0=J,\qquad
F_1=(B_1^X)^+JB_1^Q,\qquad
F_2=0,
\]
where \((B_1^X)^+\) is the Moore--Penrose pseudoinverse. Then
\[
B_1^XF_1=F_0B_1^Q.
\]
Furthermore, because \(B_1^QB_2^Q=0\),
\[
F_1B_2^Q=(B_1^X)^+JB_1^QB_2^Q=0
=B_2^XF_2.
\]
Therefore \((F_0,F_1,F_2)\) is a chain map. The pseudoinverse is
equivariant under the orthogonal signed-permutation actions, so the
chain map intertwines both cyclic generators in degrees zero and one;
the degree-two zero map is equivariant trivially.

**Crucial limitation:** this is the canonical minimum-norm boundary
lift. It annihilates every source 1-cycle:
\[
F_1\ker B_1^Q=0.
\]
In particular, it transfers none of the 129-dimensional Q6 cycle
space, nor the 111-dimensional second homology of the Q6 2-skeleton.
It is a valid equivariant chain map, but it is not a Hodge-harmonic
transfer and does not establish equivalence of the two Laplacians.
A nontrivial map on cycle and face sectors requires a further
equivariant embedding of \(\operatorname{im}B_2^Q\) into the target
2-boundary space, with separate control of harmonic 2-cycles.

The target is a 2-skeleton of \(S^2\times S^1\), while the source is
the 2-skeleton of the six-cube. Their homology is not the same; the
construction deliberately does not conceal that difference.

## 7. Dodecahedron capacity obstruction

If one uses only the 20 dodecahedral vertices and the same three-state
internal factor, the mixed sector dimensions are (8,6,6) in each
internal character column. The Q6 invariant sector has dimension 16.
Since (16>8), no isometric (C_3	imes C_3)-equivariant embedding of
the entire Q6 representation into
(mathbb C^{20}otimesmathbb C^3) exists for this selected cyclic
action.

The truncated icosahedron resolves this representation-capacity
obstruction: its spatial character multiplicities are (20,20,20),
large enough for every Q6 sector.

## 8. Interpretation and epistemic boundaries

- The dodecahedron and icosahedron are dual polyhedra.
- The truncated icosahedron is the soccer-ball geometry obtained by
  truncating the icosahedron.
- The spatial order-three symmetry is an actual icosahedral rotation.
- The second order-three symmetry is explicitly an internal degree of
  freedom. It is not a second spatial rotation of the icosahedral solid.
- The nine-sector decomposition is exact representation theory.
- The map (J) is an explicit, non-unique isometric intertwiner for
  (C_3	imes C_3), not a geometric identification of surfaces.
- Closed polyhedral topology does not by itself establish an electrical
  circuit or a physical terrestrial absorption law. An electromagnetic
  model additionally needs edge constitutive parameters, incidence-based
  current conservation, boundary/ground conditions, and an energy
  balance.

The NumPy audit verifies finite permutation, projector, commutator,
rank, and intertwining identities to floating-point tolerance. These
numerical residual checks should not be labelled an exact-arithmetic
certificate.
