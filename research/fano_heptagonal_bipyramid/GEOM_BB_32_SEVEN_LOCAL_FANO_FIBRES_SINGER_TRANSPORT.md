# GEOM-BB-32 — Seven local Fano fibres and internal Singer transport

**Parent:** GEOM-BB-30 / PR #2035.  
**Status:** exact finite construction on the rank-seven cycle-fibre module; extension to the full cubical chain complex remains open.

## 1. Seven disjoint local cycles inside Q6

For each label (i=0,ldots,6), take a 3-cube in the left coordinate block ((0,1,2)), based at the complementary offset encoded by the three bits of (i) in coordinates ((3,4,5)). Let its oriented boundary be (c_i^L).

Apply block exchange to obtain (c_i^R), the corresponding 3-cube boundary in the right coordinate block ((3,4,5)), based at the same bit offset in ((0,1,2)).

Each boundary has six square faces. The seven left supports are pairwise disjoint; the seven right supports are pairwise disjoint; left and right supports are disjoint because they use different coordinate-pair types. Thus the fourteen cycles occupy 84 distinct Q6 squares.

Every (c_i^L,c_i^R) is an integral 2-cycle.

## 2. Local B7-to-Q6 chain map

On the oriented B7 face generators define
[
F_2(U_i)=c_i^L,qquad F_2(L_i)=-c_i^R
quad (i=0,ldots,6),
]
and (F_1=0), while (F_0) collapses all B7 vertices to the Q6 origin.

Since all fourteen images are 2-cycles, (F) is an integral chain map. Block exchange sends (c_i^Lleftrightarrow c_i^R), so the map is equivariant under the B7 pole exchange with the corresponding Q6 block exchange.

The B7 fundamental cycle maps to
[
F_2(Gamma_{B7})=sum_{i=0}^6(c_i^L-c_i^R),
]
a nonzero integral cycle supported on 84 squares. Its reduction modulo two is nonzero because the fourteen supports are disjoint.

This replaces the cap-supported map of GEOM-BB-30 with a facewise assignment on all seven upper and lower Fano-labelled faces.

## 3. Singer action on B7 and transport on the fibre module

Let (E_L=operatorname{span}_{mathbb Z}{c_0^L,ldots,c_6^L}), and similarly (E_R). Define
[
P(c_i^L)=c_{i+1pmod 7}^L,qquad
P(c_i^R)=c_{i+1pmod 7}^R.
]
Then (P^7=I), and (P
e I); since 7 is prime, (P) has exact order seven. It commutes with the left/right block exchange.

Crucially, (P) is an automorphism of the rank-seven cycle-fibre modules (E_L,E_R). It is **not** asserted to be induced by a cubical automorphism of Q6. This is precisely how the construction avoids the GEOM-BB-31 obstruction (7
mid|operatorname{Aut}_{cub}(Q6)|).

## 4. Weighted Singer action: T386.7

Let (T_k=A_k^{-1}) be the exact diagonal gauge from T386.7 and let (F_k^wt=F_k T_k) be the weighted chain map. The bare Singer permutation (R_k) need not commute with the nonconstant diagonal weights. The correct action in weighted/sheaf coordinates is the conjugate

[
R_k^wt=T_k^{-1}R_kT_k.
]

The audit now verifies the two weighted source-chain identities

[
d_0^T R_1^wt=R_0^wt d_0^T,qquad
d_1^T R_2^wt=R_1^wt d_1^T,
]

and the weighted fibre intertwiner

[
F_2^wt R_2^wt= P_{14}F_2^wt,
\qquad P_{14}=operatorname{diag}(P,P).
]

It also verifies (R_k^wt)^7=I. This is an exact gauge-conjugated Singer action, not a claim that the unweighted permutation commutes with T386.7.

## 5. Standard cubical Hodge test: an exact obstruction

For the ordinary Euclidean cubical chain inner product on Q6, construct the degree-two combinatorial Hodge Laplacian

[
Delta_2=partial_2^T partial_2+partial_3 partial_3^T.
]

Let (E) be the 14-dimensional span of the seven left and seven right local cube-boundary cycles, with Gram matrix (E^TE=6I). The exact audit finds:

- (Delta_2 E) is **not** contained in (E): the residual after orthogonal projection has rank 2 and 36 nonzero entries.
- The compressed operator (H_E=E^T Delta_2 E/6) does **not** commute with the chosen cyclic Singer shift (P_L direct-sum P_R): the commutator has rank 14 and 48 nonzero entries.

Therefore the present local fibre shift is not a symmetry of the standard Q6 cubical Hodge operator, even after compression to the selected 14-cycle module. This is an **EXACT_OBSTRUCTION for this chosen embedding and shift**, not a no-go for every possible Fano fibre realization.

This calculation uses the standard unweighted cubical inner product. The T386.7-weighted Hodge Laplacian, and any Cartan-contorsion-modified operator, require their own explicitly defined metrics/adjoints and remain OPEN; gauge-conjugating the chain action alone does not establish Hodge intertwining.

## 6. Hodge-Krylov closure and obstruction to extending the prescribed Singer shift

Rather than discard the 14-cycle module, close it under the standard Hodge operator:
\[
K=\operatorname{span}\{E,\Delta_2E,\Delta_2^2E,\ldots\}.
\]
The exact finite audit gives
\[
\dim E=14,\qquad \dim K=16,
\]
and the span stabilizes after the first Hodge image:
\[
K=\operatorname{im}[E\;\Delta_2E],\qquad \Delta_2K\subseteq K.
\]
Thus a 16-dimensional Hodge-invariant subspace is obtained canonically from the chosen embedding and the standard Laplacian. This is a closure construction, not yet a Fano-canonical realization.

There is a second obstruction. If an operator \(A\) on \(K\) were to commute with \(\Delta_2\) and restrict to the original Singer shift \(P_{14}\) on \(E\), then necessarily
\[
A(Ea)=E P_{14}a,\qquad
A(\Delta_2Eb)=\Delta_2E P_{14}b.
\]
The 28 generators \([E\;\Delta_2E]\) have a 12-dimensional relation space. The candidate coefficient shift \(\operatorname{diag}(P_{14},P_{14})\) does not preserve those relations: the exact vertically stacked relation test has rank strictly greater than 16, the dimension of the Krylov closure; the executable audit emits the computed rank rather than hard-coding it. Hence this prescribed Singer action does **not** descend to a well-defined operator on the 16-dimensional Krylov closure, and in particular cannot provide the desired commuting extension.

This is an **EXACT_OBSTRUCTION for extending this specific shift while requiring Hodge commutation**. It does not rule out a different order-seven representation on the 16-dimensional closure, a different initial Fano subspace, or a different weighted/Cartan Hodge operator.

### A different C7 action does exist, but is not canonical

The restricted Hodge operator and the block-exchange involution commute and are simultaneously diagonalizable on the 16-dimensional closure. The exact joint eigenspace dimensions are:

| \(\Delta_2\) eigenvalue | exchange-even | exchange-odd |
|---:|---:|---:|
| 6 | 1 | 1 |
| 8 | 3 | 3 |
| 10 | 3 | 3 |
| 12 | 1 | 1 |

Consequently, each of the four 3-dimensional joint eigenspaces (eigenvalues 8 and 10, each exchange parity) admits an orthogonal 2-plane rotation by \(2\pi/7\), fixing its orthogonal line. Take the direct sum of these four rotations and act trivially on the four 1-dimensional joint eigenspaces. This gives an **exact order-seven orthogonal action** on the 16-dimensional closure which commutes with both \(\Delta_2\) and block exchange.

This is an **EXACT_EXISTENCE** result, not a canonical Fano construction: the four 2-planes can be chosen, but the current Fano-labelled data do not select them uniquely. It is also not an extension of the original cyclic shift \(P_{14}\) on the 14 generators; that extension has the separate exact obstruction above.

## 7. Oriented polar geometry: Settentrione and Meridione

The B7 bipyramid is to be embedded with its polar axis along the oriented North-South axis, not along an unnamed vertical coordinate. Let the oriented Cartesian frame be
\[
\mathbf e_E\times\mathbf e_N=\mathbf e_U,
\]
with East/West, North/South, and Zenith/Nadir represented by
\[
(E,W)=(+\mathbf e_E,-\mathbf e_E),\quad
(N,S)=(+\mathbf e_N,-\mathbf e_N),\quad
(U,D)=(+\mathbf e_U,-\mathbf e_U).
\]
For radius \(R\), polar height \(h>0\), and \(\theta_i=2\pi i/7\), choose
\[
N=h\mathbf e_N,\qquad S=-h\mathbf e_N,
\]
\[
q_i=R(\cos\theta_i\,\mathbf e_E-\sin\theta_i\,\mathbf e_U).
\]
The sign in the equatorial parametrization makes the cyclic orientation positive around \(+\mathbf e_N\), since \(q(0)\times q'(0)=+\mathbf e_N\). The oriented face generators are
\[
F_i^N=[N,q_i,q_{i+1}],\qquad
F_i^S=[S,q_{i+1},q_i].
\]
Thus the lower face orientation is reversed relative to the upper one, exactly as encoded by the minus sign in \(F_2(L_i)=-c_i^R\).

The pole exchange is the reflection
\[
J_N(x_E,x_N,x_U)=(x_E,-x_N,x_U).
\]
It exchanges \(N\leftrightarrow S\) and fixes every equatorial vertex. It is not the full antipodal map
\[
A(x_E,x_N,x_U)=(-x_E,-x_N,-x_U).
\]
For an odd heptagon, \(-q_i\) is not one of the seven equatorial vertices: a half-turn shifts the angular index by \(7/2\), not an integer. Therefore the full antipodal map is not an automorphism of this finite heptagonal vertex set. Do not identify the pole-exchange involution with antipodal identification on the celestial sphere or with the two-sheeted oriented projective infinity.

The exact finite symmetry relevant here is generated by the equatorial Singer rotation \(r\) and the pole exchange \(J_N\):
\[
r^7=J_N^2=1,\qquad rJ_N=J_Nr.
\]
Hence this subgroup is \(C_7\times C_2\). The Singer rotation fixes both poles; the pole exchange fixes the equator. This is the geometric meaning of the independent source actions \(R_k\) and \(J_k\) already encoded in the B7 chain matrices.

### Interpretation in Q6

The Q6 decomposition
\[
Q_6=\mathbb F_2^3{}_N\oplus\mathbb F_2^3{}_S
\]
is to be read as two Fano-labelled polar channels. The seven nonzero labels in the first copy encode the seven northern face sectors, and those in the second copy encode the seven southern sectors; mixed states occupy the 49 paired sector labels, giving \(1+7_N+7_S+49=64\). The block exchange
\[
S(\ell,s)=(s,\ell)
\]
represents the pole exchange. Its cubical chain action includes the orientation signs induced by permuting coordinate directions.

Important: the six binary cube coordinates are **internal Q6 coordinates grouped into two Fano channels**. They are not literally the six physical directions \(E,W,N,S,U,D\). The physical ENU frame orients the B7 geometry; the two Fano blocks encode its northern/southern sector data. This distinction prevents a false identification of the Q6 coordinate swap with a Euclidean rotation or with global antipodality.

### Torsion parity and a possible canonical selection of the four planes

The polar torsion candidate is
\[
H_\tau=\operatorname{vol}_N-\operatorname{vol}_S.
\]
Under pole exchange it is odd:
\[
J_N H_\tau J_N^{-1}=-H_\tau.
\]
For the induced exterior-algebra torsion operator
\[
K_\tau=\varepsilon(H_\tau)+\varepsilon(H_\tau)^*,
\]
the intended covariance is
\[
S K_\tau S^{-1}=-K_\tau.
\]
Consequently it exchanges the even and odd pole-exchange sectors. This is the right parity mechanism to couple the equal-dimensional pairs
\[
K_{\lambda,+}\longleftrightarrow K_{\lambda,-},
\qquad \lambda\in\{6,8,10,12\}.
\]
In the 16-dimensional Hodge closure their dimensions are \((1,1),(3,3),(3,3),(1,1)\), respectively.

This gives a concrete test for whether BBGN torsion can remove the noncanonicity of the four rotations:

1. First construct and certify an explicit identification/intertwiner between the cubical Hodge closure \(K\subset C_2(Q_6)\) and the relevant BBGN exterior-algebra fibre. The two spaces must not be identified merely because both arise from Q6.
2. Transport \(K_\tau\) to \(K\), and verify that it preserves \(K\), is odd under pole exchange, and has the required Hodge covariance. If it does not commute with \(\Delta_2\), determine whether a precisely defined torsion-modified Hodge operator is self-adjoint and has the same polar grading.
3. On each 3-dimensional joint eigenspace, compute the exact singular spectrum of the induced map \(K_{\lambda,+}\to K_{\lambda,-}\). A multiplicity pattern \(\rho^2\) on a 2-plane and \(\sigma^2\) on its orthogonal line, with \(\rho\ne\sigma\), would select the plane canonically. If the restriction is scalar, the torsion does not select a preferred plane.
4. Use the ENU orientation and the induced polar pairing to orient the selected 2-plane. Only then define its order-seven rotation; do not insert an arbitrary plane or an arbitrary complex structure.

The dimensions match, and the odd-parity law is structurally compatible, but the cubical-to-exterior intertwiner and the torsion singular-value calculation have not yet been established. Thus **torsion selection of the Hodge-compatible C7 planes remains OPEN**. In particular, the earlier noncanonical C7 existence result is not yet a BBGN-derived Singer symmetry.

## 8. First polar-symbol map: why the naive exterior identification loses the Fano labels

There is a natural *coordinate-symbol* map on the fourteen labelled generators, once the two Q6 coordinate blocks and their orientations have been fixed:
\[
\sigma(c_i^L)=e_0\wedge e_1\wedge e_2=:\omega_N,
\qquad
\sigma(c_i^R)=e_3\wedge e_4\wedge e_5=:\omega_S
\quad(i=0,\ldots,6).
\]
It records the oriented 3-cube direction, but forgets the complementary base offset that distinguishes the seven local fibres. Its image is exactly
\[
\operatorname{im}\sigma=\operatorname{span}\{\omega_N,\omega_S\},
\qquad \operatorname{rank}\sigma=2,
\]
so its kernel on \(E_L\oplus E_R\) has dimension 12. This is an exact rank obstruction to using the direction-only symbol as an identification with the Hodge-Krylov closure \(K\), whose dimension is 16. In particular, applying the exterior torsion operator
\[
K_\tau=\varepsilon(\omega_N-\omega_S)
       +\varepsilon(\omega_N-\omega_S)^*
\]
after this collapse cannot recover the seven Fano labels or select the four Hodge planes.

The lost information is precisely the polar-sector offset. A viable bridge must retain both the oriented 3-volume and a function of the seven complementary offsets, rather than mapping every northern cycle to one volume form and every southern cycle to the other. The next candidate is therefore a labelled symbol module (offset functions tensored with the two polar volume lines), together with an explicitly defined extension to the two extra Hodge-closure directions. It must be tested for:
- injectivity on the 16-dimensional closure (or a precisely stated quotient if injectivity is impossible);
- intertwining of block/pole exchange with the odd parity of \(H_\tau\);
- compatibility with \(\Delta_2\), or with a separately defined self-adjoint torsion-modified Hodge operator;
- whether the resulting torsion singular spectrum has a genuine repeated-pair/isolated-line split on each 3-dimensional joint eigenspace.

**Status:** the rank-two direction-symbol collapse is an exact obstruction to the naive identification. A label-retaining cubical-to-exterior intertwiner and canonical torsion selection remain **OPEN**.

## 9. Canonical real Fourier decomposition of the seven polar labels

Fix the oriented Singer cycle \(0\to1\to\cdots\to6\to0\). Its permutation representation on the real label module is
\[
\mathbb R^7=\mathbf 1\oplus V_1\oplus V_2\oplus V_3,
\qquad \dim V_k=2.
\]
Here \(\mathbf 1\) is the constant mode, and \(V_k\) is the real span of the cosine/sine modes with frequencies \(k\) and \(7-k\). Equivalently, on \(V_k\) the generator is a rotation through angle \(2\pi k/7\), up to the sign convention for the chosen cycle orientation. Since the cycle orientation is fixed geometrically by the ENU frame, this real decomposition is canonical on the labelled seven-sector module.

The orthogonal projectors are explicit polynomials in the Singer generator:
\[
\Pi_0=\frac17\sum_{j=0}^{6}P^j,\qquad
\Pi_k=\frac27\sum_{j=0}^{6}
\cos\!\left(\frac{2\pi kj}{7}\right)P^j,
\quad k=1,2,3.
\]
They satisfy exactly
\[
\Pi_a^2=\Pi_a,\quad
\Pi_a\Pi_b=0\ (a\ne b),\quad
\sum_{a=0}^{3}\Pi_a=I_7,
\]
with ranks \((1,2,2,2)\). The projector identities follow from the finite Fourier orthogonality relations for the cyclic group of prime order seven; their ranks are respectively 1, 2, 2, and 2. The executable audit records the decomposition and checks its dimension count, while the Hodge non-equivariance is independently certified by the exact commutator rank.

For the northern and southern polar fibres together, the label module is two copies of this representation:
\[
(\mathbb R^7)_N\oplus(\mathbb R^7)_S.
\]
Pole exchange interchanges the two copies. Passing to exchange parity gives one northern/southern even copy and one odd copy of \(\mathbb R^7\). This is a precise representation-theoretic formulation of the two polar channels.

However, this Fourier decomposition is **not yet a decomposition of the Hodge-Krylov closure**. The exact compressed-Hodge computation gives
\[
\operatorname{rank}[H_E,P_{14}]=14,
\]
so the compressed Hodge operator does not commute with the prescribed Singer action on the local fibre. The stronger relation test also shows that this prescribed action does not extend to the 16-dimensional Hodge closure while commuting with \(\Delta_2\).

Thus the three Fourier 2-planes are canonical in the *label module*, but cannot simply be declared to be the four planes in the 3-dimensional joint Hodge eigenspaces. The missing step is an equivariant map from the polar label module into the Hodge closure, or a new torsion-modified Hodge operator for which such an intertwiner exists. The BBGN odd polar torsion may couple the even and odd polar copies, but its ability to select Hodge planes remains unproved.

**Status:** exact real representation decomposition on the seven labels; exact obstruction to its naive Hodge transfer; canonical Singer planes inside the 16-dimensional Hodge closure remain **OPEN**.

## 10. What is and is not certified

- **EXACT_CERTIFICATE:** seven distinct local upper/lower face images, all integral 2-cycles, pairwise disjoint supports, integral chain-map identities, block-exchange equivariance, nonzero mod-2 fundamental image.
- **EXACT_CERTIFICATE:** the order-seven Singer generator acts on the full B7 cellular chain complex; the local B7→Q6 map intertwines it with the order-seven transport on the fourteen-dimensional direct sum of left/right cycle-fibre modules. The fibre transport commutes with block exchange.
- **OPEN:** identifying this internal transport with a Singer action on the full B7 chain complex via a specified source representation.
- **OPEN:** extending (P) from the cycle-fibre modules to a chain automorphism of the full Q6 cubical chain complex.
- **EXACT_CERTIFICATE:** T386.7-weighted Singer action by gauge conjugation, its two chain identities, and the weighted B7→Q6 fibre intertwiner.
- **EXACT_OBSTRUCTION:** the chosen 14-cycle fibre is not invariant under the standard Q6 cubical Hodge Laplacian, and its compressed Hodge operator fails to commute with the chosen Singer shift.
- **EXACT_CERTIFICATE:** the Hodge-Krylov closure of the chosen 14-cycle fibre has dimension 16 and is invariant under the standard \(\Delta_2\).
- **EXACT_OBSTRUCTION:** the prescribed Singer shift on the 14-cycle fibre does not extend to an operator on that 16-dimensional closure commuting with \(\Delta_2\), because it fails to preserve the generator relations.
- **EXACT_EXISTENCE (noncanonical):** another order-seven orthogonal action exists on the 16-dimensional closure and commutes with both \(\Delta_2\) and block exchange, by rotations on four 2-planes in the 3-dimensional joint eigenspaces.
- **EXACT_GEOMETRIC_DEFINITION:** the B7 polar axis is the oriented \(N/S\) axis in the ENU frame; pole exchange is distinct from full antipodality, and the heptagonal equator has no vertexwise antipodal involution.
- **EXACT_CERTIFICATE (source B7):** Singer rotation fixes both poles; pole exchange fixes the equator; the two actions commute and generate \(C_7\times C_2\).
- **OPEN:** an explicit cubical-Hodge-closure to BBGN exterior-fibre intertwiner, torsion preservation/covariance on that identified subspace, and a torsion singular-spectrum split that canonically selects the four rotation planes.

The construction is therefore a local seven-fibre chain map plus an exact internal (C_7) transport, not yet a full geometric equivalence.

## 11. Exact dimension obstruction to simultaneous Singer, Hodge, and pole-exchange symmetry

The exact joint spectrum already computed on the 16-dimensional Hodge-Krylov closure has, in **each** pole-exchange parity,
[
dim K_{6,pm}=1,quad
dim K_{8,pm}=3,quad
dim K_{10,pm}=3,quad
dim K_{12,pm}=1.
]
The labelled seven-sector module in either exchange parity is the real regular representation
[
mathbb R^7=mathbf 1oplus V_1oplus V_2oplus V_3,
qquad dim V_k=2,
]
where the three (V_k) are pairwise non-isomorphic real irreducible representations of (C_7).

Suppose an injective label-retaining map embeds this (mathbb R^7) into each exchange-parity sector of (K), and suppose its Singer action commutes with both the standard (Delta_2) and pole exchange. Commutation with pole exchange makes each parity sector invariant. Commutation with (Delta_2) then forces every (V_k) to lie in a single (Delta_2)-eigenspace (the three eigenvalues are distinct across the joint eigenspace decomposition). The one-dimensional eigenspaces at eigenvalues 6 and 12 cannot contain a two-dimensional irreducible. Each three-dimensional eigenspace at eigenvalues 8 and 10 can contain at most one such irreducible, since two distinct two-dimensional irreducibles would require dimension at least four. Thus at most two of (V_1,V_2,V_3) can occur, whereas all three are required.

Equivalently, the exact capacity count in either parity is
[
leftlfloorrac12ightfloor+
leftlfloorrac32ightfloor+
leftlfloorrac32ightfloor+
leftlfloorrac12ightfloor=2<3.
]
Therefore no such injective, exchange-compatible, standard-Hodge-commuting embedding of the full seven-label regular module exists in either parity.

**Status: EXACT_DIMENSION_OBSTRUCTION**, conditional on the stated simultaneous intertwining requirements and on retaining all seven labels injectively in each exchange parity. This is not a no-go for a torsion-modified Hodge operator, for a quotient that discards some label modes, or for a construction in which the Singer action fails to commute with pole exchange. In particular, it does not rule out BBGN torsion coupling the even and odd sectors; it identifies exactly which compatibility requirement must be relaxed or modified.

## 12. Torsion-even Hodge correction: precise next candidate

The dimension obstruction in §11 concerns the *standard* cubical Hodge operator. A torsion correction is a legitimate escape only if it is defined on the 16-dimensional closure itself and has the required covariance. The bare exterior-algebra operator on \(\Lambda^*(\mathbb R^6)\) cannot be silently identified with an operator on this cubical subspace.

Let \(K=K_+\oplus K_-\) be the pole-exchange parity decomposition, with exchange involution \(S\). Seek a real linear torsion transport
\[
T:K\longrightarrow K
\]
such that
\[
S T S^{-1}=-T,\qquad PT=TP,
\]
where \(P\) is the sought Singer action on \(K\). The first identity says that torsion exchanges the two polar parities; the second is the still-to-be-built Singer covariance. Then
\[
Q=T^*T
\]
is self-adjoint, positive semidefinite, and exchange-even:
\[
SQS^{-1}=Q.
\]
If \(T\) is Singer-equivariant, then \([Q,P]=0\) as well. This gives the torsion-even candidate
\[
\boxed{\Delta_\tau(\mu)=\Delta_2+\mu T^*T,\qquad \mu\in\mathbb R.}
\]
It is self-adjoint for real \(\mu\), and it commutes with pole exchange whenever the standard \(\Delta_2\) does. It commutes with Singer only if both \([\Delta_2,P]=0\) and \([T^*T,P]=0\); the former is exactly what failed for the prescribed old shift. Thus this formula does **not** by itself repair the old Singer action. The construction must first produce a new action \(P\) on \(K\), or a label-retaining isomorphism that transports the regular \(C_7\) action to \(K\), and then build \(T\) equivariantly for that action.

There is a sharp dimension target. Since \(\dim K_+=\dim K_-=8\), an injective copy of the seven-label regular representation in each parity would leave one additional real line:
\[
K_\pm\cong
\mathbf1^{\oplus 2}\oplus V_1\oplus V_2\oplus V_3
\]
as real \(C_7\)-modules (one trivial line from the regular representation and one residual trivial line). Hence a Singer-equivariant torsion-corrected self-adjoint operator must preserve three real 2-planes in each parity, with a two-dimensional trivial isotypic remainder. Unlike the standard-Hodge spectrum \((1,3,3,1)\), this representation type is dimensionally possible on an 8-dimensional parity sector. It is not yet geometrically constructed.

The next exact test, once the matrix of \(T\) is available, is:
1. verify \(S T S^{-1}=-T\) and \(PT=TP\);
2. compute \(Q=T^*T\) exactly and verify \([Q,S]=[Q,P]=0\);
3. form \(\Delta_\tau(\mu)\) and determine whether its eigenspaces carry the required \(1+1+2+2+2\) decomposition in each parity;
4. check whether the three 2-planes are selected by distinct singular values of \(T|_{K_+}:K_+\to K_-\), rather than by arbitrary orthonormal choices.

**Status:** the covariance identities and the torsion-even correction are an exact algebraic *criterion/candidate*, not a computed BBGN construction. The required cubical-to-exterior intertwiner, the matrix \(T\), its singular spectrum on \(K\), and a Singer action compatible with the corrected operator remain **OPEN**. In particular, the known global exterior-algebra spectrum of \(K_\tau\) is not evidence for the required singular-value pattern on this 16-dimensional space.

## 13. Explicit label-retaining Singer action on the 16D Hodge closure and Reynolds Hodge operator

The 16-dimensional closure admits a more concrete construction than the noncanonical eigenspace-plane rotations of §10. Let \(E_L,E_R\) be the two 240-by-7 matrices of the seven left/right local cycles. For pole-exchange parity \(\epsilon\in\{+1,-1\}\), define
\[
B_\epsilon=E_L+\epsilon E_R.
\]
The exact disjoint-support calculation gives
\[
B_\epsilon^TB_\epsilon=12I_7.
\]
Moreover, the orthogonal residual
\[
R_\epsilon=
\left(I-\frac1{12}B_\epsilon B_\epsilon^T\right)
\Delta_2B_\epsilon
\]
has exact rank one. Thus each 8-dimensional parity block of the Hodge closure splits orthogonally as
\[
K_\epsilon=\operatorname{im}B_\epsilon\oplus\operatorname{im}R_\epsilon,
\qquad 7+1=8.
\]
This identifies the extra Hodge direction without an arbitrary choice: it is the unique residual line generated by the Hodge image orthogonal to the seven labelled cycles.

Define \(P_K\) on each parity block by the seven-cycle on the columns of \(B_\epsilon\), and by the identity on the residual line. Since the seven labelled columns have equal norm and the residual is orthogonal, this is an orthogonal operator for the induced cubical metric. Exact matrix checks give
\[
P_K^7=I,\quad P_K\ne I,\quad
[P_K,S]=0,\quad
P_K^T G_KP_K=G_K.
\]
It therefore gives an explicit order-seven, label-retaining Singer action on the 16-dimensional closure which commutes with pole exchange.

It does **not** commute with the original standard Hodge operator:
\[
[P_K,\Delta_2|_K]\ne0.
\]
This is expected from §11; the construction does not evade the standard-Hodge dimension obstruction.

There is, however, a canonical symmetry-restoration operation: the finite-group Reynolds average
\[
\boxed{
\Delta_{C_7}=
\frac17\sum_{j=0}^{6}
P_K^j(\Delta_2|_K)P_K^{-j}.
}
\]
Because \(P_K\) is orthogonal for the induced cubical metric and commutes with pole exchange, this average is self-adjoint, positive semidefinite, and commutes with both \(P_K\) and \(S\). It differs from the original \(\Delta_2|_K\). The construction is an exact finite-dimensional operator on the same closure and retains all seven labels.

**Important distinction:** \(\Delta_{C_7}\) is a Reynolds-symmetrized Hodge candidate. It is not yet derived from the BBGN torsion, and it is not being called a torsion operator. The remaining geometric problem is to determine whether the BBGN polar torsion induces precisely this invariant correction, or a geometrically preferred deformation of it. One must still construct the cubical-to-exterior intertwiner and compare the induced torsion operator with \(\Delta_{C_7}-\Delta_2|_K\).

The executable auditor and unit test now construct and check the parity residual lines, the order-seven action, its orthogonality and exchange covariance, its noncommutation with the original Hodge operator, and the Reynolds-average identities. CI is the authority for the repository test result.

**Status:** explicit label-retaining Singer action on \(K\): **EXACT_CERTIFICATE**; positive self-adjoint Singer/exchange-invariant Reynolds Hodge candidate: **EXACT_CERTIFICATE**; identification of that candidate with BBGN torsion: **OPEN**.

## 14. Exact obstruction to identifying the Reynolds correction with a scalar torsion square

We now compare the actual correction produced in §13 with the proposed BBGN Gram term. In the 16-dimensional closure, write
\[
D_{C_7}=\Delta_{C_7}-\Delta_2|_K.
\]
The auditor computes the exact characteristic polynomial, rank and trace of the operator matrix \(D_{C_7}\) in the Krylov basis, and checks self-adjointness in the induced Gram metric \(G_K\), through \(G_KD_{C_7}=D_{C_7}^TG_K\). It verifies exactly that \(\operatorname{tr}D_{C_7}=0\) and \(D_{C_7}\ne0\). Since a self-adjoint operator has real eigenvalues, a nonzero self-adjoint operator with zero trace must have at least one positive and one negative eigenvalue. This proves indefiniteness without requiring radical sign simplification or numerical eigenvalue estimates.

Consequently \(D_{C_7}\) is indefinite. For every real linear map \(T\), the operator \(T^*T\) is positive semidefinite. Therefore, for every real scalar \(\mu\), the operator \(\mu T^*T\) is either positive semidefinite, negative semidefinite, or zero. It cannot equal an indefinite operator. Hence
\[
\boxed{
D_{C_7}\ne \mu T^*T
\quad\text{for every real }\mu
}
\]
for the Reynolds correction constructed in §13.

This is an exact obstruction to the *scalar torsion-square ansatz* in §12, not an obstruction to every torsion-modified Hodge operator. A more general self-adjoint correction could involve a signed torsion term, a commutator/cross term, or a different definition of the torsion-modified differential/Laplacian. Such alternatives must be derived geometrically, not chosen merely to fit the matrix.

The auditor records the characteristic polynomial, rank and inertia; the unit test asserts strict indefiniteness and the exclusion of every scalar multiple of a positive-semidefinite Gram square. The actual numerical inertia and polynomial are to be read from the completed CI artifact/log, not inferred from the assertion itself.

**Status:** exact no-go for \(D_{C_7}=\mu T^*T\) on this \(K\): **EXACT_OBSTRUCTION**, conditional on the explicit Reynolds operator and induced metric of §13. Identification of a different BBGN torsion correction remains **OPEN**.


## 15. Exact obstruction to the naive labelled exterior lift of the 16D Hodge closure

The direction-only symbol of §8 loses all seven-sector offsets. A more informative first attempt is to encode each complementary offset by its exterior monomial. With
\[
\omega_N=e_0\wedge e_1\wedge e_2,\qquad
\omega_S=e_3\wedge e_4\wedge e_5,
\]
the eight possible left offsets give
\[
\omega_N\wedge e_A,
\qquad A\subseteq\{3,4,5\},
\]
and the eight right offsets give
\[
\omega_S\wedge e_B,
\qquad B\subseteq\{0,1,2\}.
\]
This appears to provide sixteen generators, matching \(\dim K=16\). But the two eight-element families have the common element
\[
e_0\wedge e_1\wedge e_2\wedge e_3\wedge e_4\wedge e_5.
\]
The exact exterior-symbol matrix therefore has rank
\[
8+8-1=15,
\]
not 16. The collision is not numerical: it is the same top-degree basis vector, counted once as the full southern offset of the northern polar volume and once as the full northern offset of the southern polar volume. Thus this natural monomial completion cannot be an injective map from the 16D Hodge-Krylov closure into \(\Lambda^*(\mathbb R^6)\).

There is a second, independent failure. Apply the actual BBGN exterior torsion operator
\[
K_\tau=\varepsilon(\omega_N-\omega_S)
       +\varepsilon(\omega_N-\omega_S)^*
\]
to the 15D image of this monomial symbol. The exact exterior-basis calculation gives an outside-image leakage matrix of rank 13 with 14 nonzero entries. Hence even the 15D candidate image is not invariant under \(K_\tau\). The auditor constructs wedge multiplication with its signed exterior-basis convention and obtains the adjoint as the transpose; the rank and support assertions are exact integer/rational matrix checks.

These two facts rule out this *specific* direct exterior-monomial bridge:
- it identifies two distinct polar-channel generators with the same top form, so its rank is 15 rather than 16;
- its image is not preserved by the BBGN polar torsion operator.

They do **not** rule out every cubical-to-exterior or Clifford-module intertwiner. A valid replacement must retain a separate polar-channel degree of freedom (or use a different coefficient/module construction), resolve the missing sixteenth direction, and prove torsion invariance/intertwining rather than infer it from the global spectrum of \(K_\tau\). No such replacement is asserted here.

**Status:** exact rank-15 collision and exact torsion-leakage obstruction for the naive monomial lift: **EXACT_OBSTRUCTION**. A label-retaining, injective 16D cubical-to-BBGN exterior intertwiner remains **OPEN**.


## 16. Exchange-odd BBGN torsion Krylov closure: an exact 16D candidate

Section 15 rules out the direct untagged monomial lift: the two polar families collide in the top form and the resulting rank-15 image leaks under \(K_\tau\). The next construction keeps the two polar channels as an **antisymmetric pair** before applying torsion, with the sign fixed by the signed exterior block exchange. For each of the eight complementary offsets \(A\subseteq\{3,4,5\}\), let \(B\subseteq\{0,1,2\}\) be the matched offset under \((0\ 3)(1\ 4)(2\ 5)\), and set
\[
\epsilon_A=(-1)^{|A|},\qquad
x_A=\omega_N\wedge e_A-\epsilon_A\,\omega_S\wedge e_B,
\qquad
\omega_N=e_{012},\quad \omega_S=e_{345}.
\]
Indeed, the signed exterior exchange satisfies
\(S_{\rm ext}(\omega_N\wedge e_A)=\epsilon_A(\omega_S\wedge e_B)\), so
\(S_{\rm ext}x_A=-x_A\). For the full offset \(A=\{3,4,5\}\), the two displayed monomials coincide as the top form and \(\epsilon_A=-1\); the seed is twice that top form, not zero. The eight seed vectors are linearly independent. Unlike the untagged 16-column map of §15, this construction starts with eight paired polar generators in the actual 64-dimensional exterior algebra.

Let \(\mathcal K_\tau\) be the Krylov span generated by these seeds under the actual BBGN operator:
\[
\mathcal K_\tau
=\operatorname{span}\{x_A,K_\tau x_A,K_\tau^2x_A,\ldots\}.
\]
The exact rank profile of the first six block levels is
\[
(8,16,16,16,16,16).
\]
Thus the closure stabilizes after the first torsion image and has dimension exactly 16. Applying one further torsion image does not increase its rank:
\[
\dim\mathcal K_\tau=16,
\qquad K_\tau\mathcal K_\tau\subseteq\mathcal K_\tau.
\]
This is a genuine invariant subspace of the 64-dimensional exterior module, not a dimension match inferred from the global spectrum.

The coordinate-block exchange on \(\Lambda^*(\mathbb R^6)\) is the signed exterior action of \((0\ 3)(1\ 4)(2\ 5)\). The auditor verifies exactly that it is an involution and anticommutes with \(K_\tau\):
\[
S_{\rm ext}^2=I,
\qquad S_{\rm ext}K_\tau=-K_\tau S_{\rm ext}.
\]
The seed is exchange-odd. Since the torsion operator reverses exchange parity, the full 16-dimensional closure is not itself of one parity; its exact decomposition is
\[
\dim\mathcal K_{\tau,+}=8,
\qquad
\dim\mathcal K_{\tau,-}=8.
\]
The closure is therefore compatible with the expected two polar parity channels and has exactly the same total dimension as the cubical Hodge-Krylov space \(K\) from §13.

There is an important limitation: the construction uses **all eight** complementary offsets, whereas the Fano-labelled local fibre uses seven (labels \(0,\ldots,6\)). Repeating the same torsion-Krylov construction with only those seven seeds gives dimension 14, not 16. The eighth offset is the omitted complementary sector; it cannot be silently identified with one of the seven Fano points. Its geometric status must be fixed (for example, as the distinguished residual/null sector) before this candidate can be called a Fano lift.

**What is now exact:** an eight-generator exchange-odd seed with the parity-correct coefficients \(\epsilon_A=(-1)^{|A|}\), a 16-dimensional \(K_\tau\)-invariant Krylov closure, the anticommutation of torsion with signed block exchange, and the balanced \(8+8\) exchange-parity decomposition.

**What remains OPEN:** a canonical identification/intertwiner between this exterior closure and the cubical 16D Hodge closure of §13; the geometric interpretation of the eighth offset relative to the seven Fano labels; and a Singer action on \(\mathcal K_\tau\) that intertwines the labelled seven-cycle while preserving \(K_\tau\). Equal dimension and matching parity dimensions alone do not prove an isomorphism of the geometric structures.

**Status:** exact 16D BBGN torsion-invariant exterior subspace: **EXACT_CERTIFICATE**. Identification with the cubical Hodge closure and Fano/Singer compatibility: **OPEN**.


## 17. Exact Singer C7 action on the BBGN torsion closure

Section 16 gives a 16-dimensional invariant exterior subspace. We can now construct a nontrivial order-seven action on that subspace which commutes simultaneously with the BBGN torsion and the signed polar exchange. This is not the naive cyclic shift of all eight offsets.

Write the eight exchange-odd seed vectors as (x_0,\ldots,x_7), indexed by the masks (A\subseteq\{3,4,5\}), and use the Krylov basis
\[
\mathcal B_\tau=(x_0,\ldots,x_7,K_\tau x_0,\ldots,K_\tau x_7).
\]
In this basis the restricted torsion and its square have the exact block forms
\[
[K_\tau]=
\begin{pmatrix}0&D\\I_8&0\end{pmatrix},
\qquad
D=\operatorname{diag}(2,1,1,1,1,1,1,2),
\]
\[
[K_\tau^2]=\operatorname{diag}(D,D).
\]
The signed exchange is (-I_8\oplus I_8). Thus offsets (0) and (7) are the two distinguished eigenlines of (K_\tau^2) with eigenvalue (2), while offsets (1,\ldots,6) form its six-dimensional eigenvalue-(1) sector.

To put the seven-cycle on the latter sector, start with the augmentation representation of the oriented seven-cycle. In
\[
W=\{(a_0,\ldots,a_6)\in\mathbb R^7:\sum a_i=0\},
\]
take the basis (d_i=e_i-e_0), (i=1,\ldots,6). The cyclic permutation (e_j\mapsto e_{j+1\pmod 7}) induces the integer matrix (R\) in this basis. Its Gram matrix is
\[
A=I_6+J_6,
\]
and direct exact identities give
\[
R^7=I_6,\qquad R^TAR=A.
\]
The positive square root is
\[
L=A^{1/2}=I_6+\frac{\sqrt7-1}{6}J_6,
\qquad L^2=A.
\]
Consequently
\[
Q=LRL^{-1}
\]
is an exactly orthogonal real matrix with (Q^7=I_6\), (Q\ne I_6\). This is the real (V_1\oplus V_2\oplus V_3) part of the regular real (C_7)-module.

Now define (A_8=\operatorname{diag}(1,Q,1)) on the eight seed coordinates and
\[
P_\tau=\operatorname{diag}(A_8,A_8)
\]
on the Krylov basis. Exact matrix checks establish
\[
P_\tau^7=I_{16},\qquad P_\tau\ne I_{16},
\]
\[
[P_\tau,K_\tau|_{\mathcal K_\tau}]=0,
\qquad
[P_\tau,S_{\rm ext}|_{\mathcal K_\tau}]=0,
\]
and
\[
P_\tau^T G_\tau P_\tau=G_\tau,
\]
where (G_\tau) is the Gram matrix induced from the standard exterior monomial inner product.

The seven-dimensional summand consisting of offset (0) together with offsets (1,\ldots,6) is therefore the real regular permutation module of the oriented seven-cycle, expressed in its (1\oplus V_1\oplus V_2\oplus V_3) decomposition. Offset (7) is a second fixed line, retained as a distinguished residual sector. The action is Fourier-conjugate to the seven-label cycle; it is not a raw shift on the eight offset coordinates.

**What is now exact:** an order-seven, nontrivial, metric-orthogonal action on the BBGN 16D torsion closure, commuting with both (K_\tau) and signed exchange. This supplies the Singer symmetry missing from Section 16 at the level of the exterior closure.

**What remains OPEN:** identifying the fixed offset-0 line and the residual offset-7 line canonically with the geometric Fano data; constructing an intertwiner from the cubical Hodge-Krylov closure to this BBGN closure which transports the corresponding Singer action; and deciding whether the cubical Hodge operator must be replaced by the Reynolds-symmetrized operator or a genuinely torsion-derived Hodge operator.

**Status:** exact C7 action commuting with BBGN torsion and exchange: **EXACT_CERTIFICATE**. Canonical B7/Fano identification and cubical-to-exterior Hodge intertwining: **OPEN**.


## 18. Spectral match with cubical Hodge, and the exact Singer obstruction

The BBGN Singer action of §17 commutes with (K_\tau) and exchange, but it does not automatically provide the desired cubical Hodge intertwiner. The standard cubical Hodge-Krylov closure has, in each exchange parity, joint ((\Delta_2,S))-eigenspace dimensions
\[
(1,3,3,1)\quad\text{for }\Delta_2\text{-eigenvalues }(6,8,10,12).
\]
The BBGN torsion closure has two endpoint lines (offsets (0,7)) and the six-dimensional middle sector. The C7 action on each exchange parity is
\[
\mathbf 1\oplus\mathbf 1\oplus V_1\oplus V_2\oplus V_3,
\]
where each (V_k) is a real irreducible two-dimensional representation of (C_7).

### 18.1 A noncanonical exchange- and torsion-compatible Hodge model

In the Krylov basis of §17, define
\[
H_{\rm BBGN}^{(8)}
=\operatorname{diag}(6,8,8,8,10,10,10,12),
\qquad
H_{\rm BBGN}
=\operatorname{diag}(H_{\rm BBGN}^{(8)},H_{\rm BBGN}^{(8)}).
\]
Because (H_{\rm BBGN}^{(8)}) commutes with (D=\operatorname{diag}(2,1,1,1,1,1,1,2)), exact matrix multiplication gives
\[
[H_{\rm BBGN},K_\tau|_{\mathcal K_\tau}]=0,
\qquad
[H_{\rm BBGN},S_{\rm ext}|_{\mathcal K_\tau}]=0.
\]
It is self-adjoint for the induced exterior Gram matrix. Its joint eigenspace dimensions in each exchange parity are exactly ((1,3,3,1)), matching those of the cubical (Delta_2)-closure.

Therefore, by matching orthonormal bases in the corresponding joint eigenspaces, **there exists a real isometry**
\[
\Phi:\mathcal K_{\rm cub}\longrightarrow\mathcal K_\tau
\]
such that
\[
\Phi\Delta_2=H_{\rm BBGN}\Phi,
\qquad
\Phi S_{\rm cub}=S_{\rm ext}\Phi.
\]
This is an existence statement, not yet a canonical geometric formula for (\Phi). The displayed diagonal split of the six middle offsets into three and three is a choice.

### 18.2 Why this isometry cannot also preserve the constructed Singer action

The C7 representation on each BBGN exchange parity contains three distinct nontrivial real planes (V_1,V_2,V_3). If an operator commutes with this C7 action, each of its eigenspaces must be C7-invariant. A one-dimensional eigenspace cannot contain any (V_k), and a three-dimensional eigenspace can contain at most one such plane. For the four cubical Hodge eigenspaces, the total capacity is therefore
\[
\left\lfloor\frac12\right\rfloor
+\left\lfloor\frac32\right\rfloor
+\left\lfloor\frac32\right\rfloor
+\left\lfloor\frac12\right\rfloor
=2<3.
\]
Hence the three nontrivial real C7 planes cannot all fit. Equivalently, the explicit model above has a nonzero Singer commutator (exact rank (8), with (36) nonzero entries).

Thus no isometry can simultaneously intertwine the **standard cubical** (\Delta_2), the exchange involution, and the specific regular C7 module constructed in §17. This is an **EXACT_DIMENSION_OBSTRUCTION** for that simultaneous structure; it does not rule out a different Hodge operator, a different C7 module, or an enlarged space.

**What is now exact:** matching joint Hodge/exchange spectra; existence of a noncanonical Hodge/exchange isometry; a BBGN-side self-adjoint operator commuting with torsion and exchange; and the obstruction to making this match Singer-equivariant.

**What remains OPEN:** an explicit canonical matrix for (\Phi); a geometrically selected (3+3) split of the six middle offsets; and a torsion-derived, Singer-invariant replacement for the standard cubical Hodge operator (the Reynolds candidate remains to be identified with the BBGN geometry).

**Status:** noncanonical Hodge/exchange isometry existence: **EXACT_EXISTENCE**. Simultaneous standard-Hodge/exchange/Singer intertwiner for the §17 C7 module: **EXACT_DIMENSION_OBSTRUCTION**.
