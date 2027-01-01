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
The 28 generators \([E\;\Delta_2E]\) have a 12-dimensional relation space. The candidate coefficient shift \(\operatorname{diag}(P_{14},P_{14})\) does not preserve those relations: the exact rank of the vertically stacked relation test is 24, rather than 16. Hence this prescribed Singer action does **not** descend to a well-defined operator on the 16-dimensional Krylov closure, and in particular cannot provide the desired commuting extension.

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

## 7. What is and is not certified

- **EXACT_CERTIFICATE:** seven distinct local upper/lower face images, all integral 2-cycles, pairwise disjoint supports, integral chain-map identities, block-exchange equivariance, nonzero mod-2 fundamental image.
- **EXACT_CERTIFICATE:** the order-seven Singer generator acts on the full B7 cellular chain complex; the local B7→Q6 map intertwines it with the order-seven transport on the fourteen-dimensional direct sum of left/right cycle-fibre modules. The fibre transport commutes with block exchange.
- **OPEN:** identifying this internal transport with a Singer action on the full B7 chain complex via a specified source representation.
- **OPEN:** extending (P) from the cycle-fibre modules to a chain automorphism of the full Q6 cubical chain complex.
- **EXACT_CERTIFICATE:** T386.7-weighted Singer action by gauge conjugation, its two chain identities, and the weighted B7→Q6 fibre intertwiner.
- **EXACT_OBSTRUCTION:** the chosen 14-cycle fibre is not invariant under the standard Q6 cubical Hodge Laplacian, and its compressed Hodge operator fails to commute with the chosen Singer shift.
- **EXACT_CERTIFICATE:** the Hodge-Krylov closure of the chosen 14-cycle fibre has dimension 16 and is invariant under the standard \(\Delta_2\).
- **EXACT_OBSTRUCTION:** the prescribed Singer shift on the 14-cycle fibre does not extend to an operator on that 16-dimensional closure commuting with \(\Delta_2\), because it fails to preserve the generator relations.
- **EXACT_EXISTENCE (noncanonical):** another order-seven orthogonal action exists on the 16-dimensional closure and commutes with both \(\Delta_2\) and block exchange, by rotations on four 2-planes in the 3-dimensional joint eigenspaces.
- **OPEN:** a canonical Fano-derived selection of those planes, T386.7-weighted Hodge intertwining, and Cartan-torsion/Q8 obstruction cochain intertwining.

The construction is therefore a local seven-fibre chain map plus an exact internal (C_7) transport, not yet a full geometric equivalence.
