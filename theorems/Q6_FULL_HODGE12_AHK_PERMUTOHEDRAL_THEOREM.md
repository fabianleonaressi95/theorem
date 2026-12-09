# Q6 full Hodge-12 matroid and the type-A5 permutohedral Chow ring

**Status:** structural theorem and computational certificate verified. Source PR #255 is merged at commit `4d025fdbcdb1a62e0b90e507949442ae7af29d3b`; the final head `1acb62727b4eca60f787c1c426bb8c45b5e19e91` passed the complete GitHub Actions test job, including the test suite and lattice holonomy demonstration.

## 1. Q6 cochain operator

Let (Q_6) be the six-dimensional cube graph, with 64 vertices and 192 oriented edges. Let
[
D_0:C^0(Q_6;mathbb Q)	o C^1(Q_6;mathbb Q),qquad
D_1:C^1(Q_6;mathbb Q)	o C^2(Q_6;mathbb Q)
]
be the vertex-edge and edge-square coboundary matrices. The one-cochain Hodge Laplacian is
[
Delta_1=D_0D_0^T+D_1^TD_1.
]
The full Hodge-12 eigenspace is (E_{12}=ker(Delta_1-12I)). It is essential to use the full Laplacian: (D_1^TD_1) alone does not impose the coclosed condition and does not define the same six-dimensional eigenspace.

## 2. Exact six-axis basis

For each coordinate direction (ain{1,ldots,6}), define a 1-cochain (omega_a) as follows. It vanishes on edges not parallel to (a). On the edge parallel to (a) whose initial vertex is (x=(x_1,ldots,x_6)) with (x_a=0), set
[
omega_a(e_x)=(-1)^{sum_{b
e a}x_b}.
]
The tensor-product spectrum of the cube gives
[
Delta_1omega_a=12omega_a.
]
Their supports are disjoint, so they are linearly independent. Thus the six (omega_a) form a basis of (E_{12}) once the exact eigenspace dimension is certified to be six.

Let (f(x)=(-1)^{x_1+cdots+x_6}). With the canonical edge orientation,
[
D_0f=-2sum_{a=1}^6omega_a.
]
Consequently the exact 1-dimensional part of (E_{12}) is the diagonal line (mathbb Qsum_aomega_a), and the coexact part is
[
E_{12}^{mathrm{coex}}=
left{sum_{a=1}^6c_aomega_a:sum_{a=1}^6c_a=0ight},
]
of dimension five. In particular (E_{12}=mathbb Qoplus V_5) as the diagonal plus standard summand of the coordinate-permutation representation. This is a decomposition of the six-dimensional eigenspace; it does not assert that every symmetry of the cube acts as the full symmetric group on the coexact summand.

## 3. The represented matroid

Represent the full eigenspace by its 192 edge-coordinate functionals in the basis ((omega_1,ldots,omega_6)). Each edge parallel to axis (a) evaluates as a nonzero scalar multiple of the (a)-th coordinate functional. Therefore the ground set splits into six parallel classes, one for each axis, each of cardinality 32. One representative from each class is a basis.

It follows that the represented matroid is
[
M_{12}^{mathrm{full}}cong U_{1,32}oplus U_{1,32}oplus
U_{1,32}oplus U_{1,32}oplus U_{1,32}oplus U_{1,32}.
]
It is loopless, has rank six and 192 elements, and its simplification is (U_{6,6}). Its flats are precisely the unions of the six parallel classes. Hence its lattice of flats is the Boolean lattice (B_6), with rank distribution
[
(1,6,15,20,15,6,1),
]
and it has 64 flats, of which 62 are nonempty proper flats.

The parallel-class sizes are important for identifying the Q6 representation, but the abstract lattice of flats (and therefore the fine Bergman fan and the AHK Chow ring) depends only on the six-element simplification.

## 4. Bergman fan and permutohedral variety

A maximal cone of the fine Bergman fan is indexed by a maximal chain of nonempty proper flats. Since the flats are the nonempty proper subsets of ([6]), these chains are exactly the maximal chains in the Boolean lattice. The resulting fan is the type-(A_5) braid fan in
[
N_mathbb R=mathbb R^6/mathbb R(1,ldots,1).
]
Equivalently, it is the normal fan of the five-dimensional standard permutohedron. Its toric variety (X_{mathrm{Perm}_6}) is smooth, complete and projective.

## 5. AHK Chow ring presentation

Over (mathbb Q), the matroid Chow ring is
[
A^ast(M_{12}^{mathrm{full}})=
rac{mathbb Q[x_S:arnothing
e Ssubsetneq[6]]}
{(I_{mathrm{inc}}+J_{mathrm{lin}})},
]
where
[
I_{mathrm{inc}}=(x_Sx_T: S,T	ext{ incomparable by inclusion})
]
and
[
J_{mathrm{lin}}=
left(
sum_{S
i i}x_S-sum_{S
i j}x_S: i,jin[6]
ight).
]
This is the standard toric Chow presentation of the type-(A_5) permutohedral variety. The Hilbert vector is the Eulerian vector for (S_6):
[
dim_mathbb Q A^k=(1,57,302,302,57,1)_k.
]
In particular the top degree is five, matching the dimension of the permutohedral variety and the rank-six AHK degree (r-1=5).

## 6. Hard Lefschetz and Hodge–Riemann

Let (ellin A^1(M_{12}^{mathrm{full}})) be the class of any ample torus-invariant divisor associated with the standard permutohedron. Since (X_{mathrm{Perm}_6}) is smooth and projective, the usual toric hard Lefschetz and Hodge–Riemann theorems apply. Explicitly, for (0le kle 2),
[
ell^{5-2k}:A^klongrightarrow A^{5-k}
]
is an isomorphism. The primitive subspace is
[
P^k=ker!left(ell^{6-2k}:A^k	o A^{6-k}ight),
]
and the Hodge–Riemann bilinear form
[
(a,b)longmapsto (-1)^kdeg(a,b,ell^{5-2k})
]
is positive definite on (P^k) (with the standard real convention).

This establishes the AHK/permutohedral Lefschetz package for the full rank-six Q6 Hodge-12 matroid, the exact representation certificate and its tests are green. It is not a new proof of the general AHK theorem; it is an exact identification of the Q6 matroid to a classical smooth projective toric case.

## 7. What this does not prove

The identification above is combinatorial and algebraic. It does **not** prove that the AHK degree pairing equals the analytic Bergman metric volume or the D5 type-IV Bergman pairing. Nor does it identify the permutohedral ample class with a geometrically preferred D5/Kähler class. A comparison map
[
Psi:A^ast(M_{12}^{mathrm{full}})longrightarrow
mathcal H^ast(D^{IV}_5)
]
and proof that it preserves the relevant graded products and pairings remain open. No numerical agreement or physical interpretation should be promoted to a theorem without that construction.

## 8. Reproducibility and dependency

The exact construction, flat enumeration, A5 invariance checks, decomposition audit and rank-six assertions are maintained in:

- `fabianleonaressi95/rgs-qlg-quaternion-bridge`, PR [#255](https://github.com/fabianleonaressi95/rgs-qlg-quaternion-bridge/pull/255), file `src/q6_hodge12_matroid.py` and `tests/test_q6_hodge12_matroid.py`.
- The preceding coexact rank-five construction is in merged PR [#254](https://github.com/fabianleonaressi95/rgs-qlg-quaternion-bridge/pull/254).

Required computational gates that were required and have now passed at the merged source PR head: exact rank six; six parallel classes of size 32; no loops; 64 flats with the Boolean rank distribution above; exact (Delta_1)-eigenvalue 12; exact (1+5) decomposition; and A5 invariance of the represented subspace and its flat lattice. The source PR's CI status must be checked at the current head before merging this note as a proved theorem.
