# BGN minimal quotient as a cellular-sheaf Hodge endomorphism

**Status:** exact algebraic consequence of the certified 21-dimensional observability quotient.  
**Scope:** a BGN endomorphism of a constant cellular sheaf on the cubical 2-skeleton. This is not a cubical-to-Heawood Hodge equivalence and does not make the seven-dimensional Fano observation BGN-invariant.

## 1. Input already certified

Let (V=\mathbb Q^{64}), let
\[
K=\varepsilon(e^{012}-e^{345})+\varepsilon(e^{012}-e^{345})^*,
\]
and let
\[
\pi:V\longrightarrow\mathbb Q^7
\]
be the difference/Fano observation. The exact observability map is
\[
O(v)=(\pi v,\pi Kv,\pi K^2v,\pi K^3v,\pi K^4v).
\]
The BGN polynomial identity
\[
K(K^2-I)(K^2-2I)=0
\]
implies (K^5=3K^3-2K). Therefore (N=\ker O) is the largest (K)-invariant subspace contained in (\ker\pi). The exact-rational CI certificate gives
\[
\dim N=43,\qquad W=V/N,\qquad \dim W=21.
\]
The observation descends to a surjection
\[
\bar\pi:W\twoheadrightarrow\mathbb Q^7,
\qquad \dim\ker\bar\pi=14.
\]
Write \(\bar K:W\to W\) for the induced BGN operator. The companion identity (OK=SO) proves that this operator is well-defined.

## 2. The quotient has a canonical positive inner product

The original (K) is self-adjoint for the standard Euclidean inner product on (V_\mathbb R=\mathbb R^{64}). Since (N_\mathbb R=\ker O_\mathbb R) is (K)-invariant, its orthogonal complement is also invariant:
\[
x\in N_\mathbb R^\perp,\ n\in N_\mathbb R
\quad\Longrightarrow\quad
\langle Kx,n\rangle=\langle x,Kn\rangle=0.
\]
Thus the quotient (W_\mathbb R=V_\mathbb R/N_\mathbb R) carries the quotient inner product obtained by identifying it with (N_\mathbb R^\perp), and \(\bar K\) is self-adjoint for this metric.

The exact polynomial descends:
\[
\bar K(\bar K^2-I)(\bar K^2-2I)=0.
\]
The CI rank certificate determines the total multiplicities:
\[
\begin{array}{c|ccc}
\lambda&0&\{+1,-1\}&\{+\sqrt2,-\sqrt2\}\\
\hline
\text{total multiplicity}&7&12&2.
\end{array}
\]
These totals sum to \(\dim W=21\). The two nonzero paired totals are reported without assigning their individual signs.

## 3. Constant cellular sheaf on the cubical 2-skeleton

Let (X=Q_6^{(2)}). Define the constant cellular sheaf \(\underline W\) by
\[
\underline W(\sigma)=W
\quad\text{for every cell }\sigma\in X,
\qquad
\rho_{\sigma\le\tau}=I_W
\quad(\sigma\le\tau).
\]
The identity restrictions satisfy every face-poset composition relation. Applying the same linear map \(\bar K\) at every stalk defines a natural sheaf endomorphism
\[
\mathscr K:\underline W\longrightarrow\underline W.
\]
Naturality is immediate because
\[
I_W\bar K=\bar K I_W
\]
on every face incidence. This is a genuine cellular-sheaf endomorphism, not merely a collection of unrelated cellwise matrices.

The cellular cochains identify as
\[
C^k(X;\underline W)
\cong C^k(X;\mathbb R)\otimes W_\mathbb R,
\]
and the coboundary is
\[
d^k_{\underline W}=d^k_X\otimes I_W.
\]
Consequently the induced cochain endomorphism
\[
\mathscr K^k=I_{C^k(X)}\otimes\bar K
\]
commutes with every coboundary:
\[
d^k_{\underline W}\mathscr K^k
=(d^k_X\otimes I)(I\otimes\bar K)
=(I\otimes\bar K)(d^k_X\otimes I)
=\mathscr K^{k+1}d^k_{\underline W}.
\]
This proves an exact chain-level BGN action on the cellular cochain complex with the minimal quotient coefficients.

## 4. Hodge-Laplacian commutation

Equip each cell cochain summand with the product of the standard cubical cell metric and the quotient inner product on (W_\mathbb R). Since \(\bar K\) is self-adjoint,
\[
(d^k_{\underline W})^*= (d_X^k)^*\otimes I_W.
\]
The degree-(k) sheaf Hodge Laplacian is therefore
\[
\Delta^k_{\underline W}
=d^{k-1}_{\underline W}(d^{k-1}_{\underline W})^*
 +(d^k_{\underline W})^*d^k_{\underline W}
=\Delta_X^k\otimes I_W.
\]
It follows exactly that
\[
\boxed{\Delta^k_{\underline W}\mathscr K^k
=\mathscr K^k\Delta^k_{\underline W}}
\]
for every degree (k). Hence the cellular Hodge complex splits into invariant BGN eigenspaces (over \(\mathbb R\)); each eigenspace carries a copy of the cubical cellular Hodge complex.

This is the precise Hodge-theoretic result obtained at this stage: **the BGN operator is a self-adjoint cellular-sheaf endomorphism commuting with the Q6 sheaf Hodge Laplacians.**

## 5. Cohomology dimensions and the Fano observation

For the standard cubical 2-skeleton, use the established Betti data
\[
(b_0,b_1,b_2)=(1,0,111).
\]
Since \(\underline W\) is constant,
\[
\dim H^k(X;\underline W)=b_k\dim W.
\]
Thus
\[
\boxed{(\dim H^0,\dim H^1,\dim H^2)=(21,0,2331).}
\]
The surjection \(\bar\pi:W\twoheadrightarrow\mathbb Q^7\) is a morphism of constant cellular sheaves and induces a surjection on cohomology. Its degree-two kernel has dimension
\[
(21-7)\cdot111=14\cdot111=1554.
\]
The map \(\bar\pi\) is an observation map; this statement does **not** assert that \(\bar K\) descends to a BGN operator on the seven-dimensional Fano stalk. The earlier rank-seven obstruction to that direct descent remains in force.

## 6. Literature alignment and limits

Hansen–Ghrist define a cellular sheaf on a regular cell complex by stalk vector spaces and functorial linear restriction maps on the face poset; its cochains and Hodge Laplacians are built from these data. The construction above is the constant-sheaf case, with a natural endomorphism acting on the coefficient stalk. It uses this established framework and does not claim a new general sheaf-Hodge theorem.

Their Proposition 5.10 concerns pushforward along a **locally injective cellular map** and gives a unitary Laplacian comparison. No such map from the standard cubical 2-skeleton to the Heawood graph has been constructed here. Accordingly, the present commutation theorem is internal to the Q6 constant-coefficient sheaf; it is not an isospectrality or Hodge intertwining theorem between Q6 and Heawood.

Reference: J. Hansen and R. Ghrist, “Toward a Spectral Theory of Cellular Sheaves,” *Journal of Applied and Computational Topology* 3 (2019), 315–358, DOI: 10.1007/s41468-019-00038-7.

## 7. Status ledger

| Statement | Status |
|---|---|
| Minimal K-stable quotient has dimension 21 | **EXACT_CERTIFICATE (CI)** |
| Induced operator satisfies the BGN annihilator | **PROVED** |
| Quotient inner product makes the induced operator self-adjoint | **PROVED** |
| Constant cellular sheaf \(\underline W\) is well-defined | **PROVED** |
| \(\bar K\) defines a natural sheaf endomorphism | **PROVED** |
| Cochain coboundaries commute with \(\mathscr K\) | **PROVED** |
| Q6 sheaf Hodge Laplacians commute with \(\mathscr K\) | **PROVED** |
| Betti dimensions \((21,0,2331)\) | **PROVED**, conditional on Q6 Betti data \((1,0,111)\) |
| BGN descent to the 7-dimensional Fano stalk | **OBSTRUCTED** |
| Cubical Q6–Heawood Hodge equivalence | **OPEN / NOT CLAIMED** |
| Nonconstant sheaf encoding physically justified edge transports | **OPEN** |
