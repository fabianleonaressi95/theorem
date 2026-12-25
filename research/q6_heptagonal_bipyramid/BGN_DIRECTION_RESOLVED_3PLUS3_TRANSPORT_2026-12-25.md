# Direction-resolved 3+3 BGN transport on Q6

**Status:** exact algebraic construction on the certified 21-dimensional quotient.  
**Advance over the previous gauge:** the six coordinate directions are no longer assigned a single undifferentiated generator. Their transport is split into two oriented triples matching the two terms in the BGN 3-form.  
**Limit:** this is a geometrically anchored candidate, not yet a transport derived from an independent physical metric or experiment.

## 1. The intrinsic 3+3 split already present in BGN

The local BGN form is
\[
H=e^{012}-e^{345},
\qquad
K=\varepsilon(H)+\varepsilon(H)^*.
\]
The coordinates are partitioned into two ordered triples:
\[
I_+=\{1,2,3\},\qquad I_-=\{4,5,6\}.
\]
This partition is not an extra choice made for the connection: it is exactly the support decomposition of the two oriented volume terms in (H).

Let (W=\mathbb Q^{64}/N), \(\dim W=21\), be the certified minimal K-invariant quotient, and write \(\bar K\) for the induced self-adjoint operator. It obeys
\[
\bar K(\bar K^2-I)(\bar K^2-2I)=0.
\]
Thus every real eigenvalue \(\lambda\) of \(\bar K\) belongs to
\[
\{0,\pm1,\pm\sqrt2\}.
\]

## 2. Two positive transport generators

Define
\[
A_+=I_W+\frac12\bar K,
\qquad
A_-=I_W-\frac12\bar K.
\]
Their eigenvalues are respectively (1+\lambda/2) and (1-\lambda/2). Since \(|\lambda|\le\sqrt2\),
\[
1-\frac{\sqrt2}{2}>0
\]
is a common strict lower bound. Therefore both (A_+) and (A_-) are positive definite and invertible.

They are polynomials in the same self-adjoint operator, hence
\[
A_+A_-=A_-A_+,
\qquad
A_\pm\bar K=\bar K A_\pm.
\]
This gives a direction-sensitive pair of transports, with the sign fixed by the two oriented 3-form blocks.

## 3. Face-poset connection

Represent a cubical cell \(\sigma\) by the coordinates fixed to 0, fixed to 1, and free. Let
\[
n_+(\sigma)=|F_1(\sigma)\cap I_+|,
\qquad
n_-(\sigma)=|F_1(\sigma)\cap I_-|.
\]
Set
\[
g_\sigma=A_+^{n_+(\sigma)}A_-^{n_-(\sigma)}.
\]
For a face relation \(\sigma\le\tau\), the fixed-to-one set can only shrink when passing from the face to its coface, so
\[
n_\pm(\tau)\le n_\pm(\sigma).
\]
Define
\[
\rho_{\sigma\le\tau}
=g_\tau g_\sigma^{-1}
=A_+^{n_+(\tau)-n_+(\sigma)}
 A_-^{n_-(\tau)-n_-(\sigma)}.
\]
Negative powers exist because both generators are invertible.

For every composable pair of face relations,
\[
\rho_{\tau\le\upsilon}\rho_{\sigma\le\tau}
=(g_\upsilon g_\tau^{-1})(g_\tau g_\sigma^{-1})
=g_\upsilon g_\sigma^{-1}
=\rho_{\sigma\le\upsilon}.
\]
This proves all face-poset composition laws simultaneously. Every square and every higher-dimensional boundary has trivial transport holonomy. The rank-21 local system is flat and gauge-trivial.

## 4. BGN naturality and Hodge commutation

Because both generators commute with \(\bar K\), so do all restrictions:
\[
\rho_{\sigma\le\tau}\bar K
=\bar K\rho_{\sigma\le\tau}.
\]
The cellwise assignment \(\bar K_\sigma=\bar K\) is therefore a natural endomorphism of this cellular sheaf. It commutes with the cellular coboundary.

Use the transported stalk metric
\[
\langle u,v\rangle_\sigma
=\langle g_\sigma^{-1}u,g_\sigma^{-1}v\rangle_W.
\]
Then every gauge map is unitary, and the local system is unitarily equivalent to the constant rank-21 sheaf. The induced BGN endomorphism remains self-adjoint, and the sheaf Hodge Laplacians satisfy
\[
[\Delta^k_{\mathcal F},\mathscr K^k]=0
\]
for every degree (k). The Hodge spectrum agrees with that of the constant coefficient system, repeated 21 times.

## 5. What the 3+3 split contributes

The previous single-generator construction used (A=I+\frac12\bar K) in all six directions. The present construction instead records the sign distinction already present in
\[
H=H_+-H_-,
\qquad H_+=e^{012},\quad H_-=e^{345}.
\]
The first three coordinate directions use (A_+), and the last three use (A_-). Thus transport is sensitive to the oriented 3+3 decomposition while retaining exact positivity, invertibility, flatness, and BGN equivariance.

This is the strongest claim justified by the present data. It does **not** yet establish:
- that the two triples are physically realized as orthogonal spatial 3-planes;
- that the coefficient (1/2) is fixed by a metric, action principle, or measurement;
- that the connection has nonzero curvature or nontrivial holonomy;
- that its transports reproduce an independently specified optical, Kerr, or PSU connection.

Those are separate geometric/physical problems, not consequences of the algebraic quotient.

## 6. Literature alignment

The construction is an explicit cellular local system in the face-poset framework of Hansen–Ghrist, *Toward a Spectral Theory of Cellular Sheaves*, J. Appl. Comput. Topol. 3 (2019), 315–358, DOI: 10.1007/s41468-019-00038-7. The gauge formula makes functoriality automatic. The Hodge commutation follows from the self-adjoint coefficient endomorphism and the transported metric; it is not an appeal to their pushforward/ispectrality proposition, which requires a locally injective cellular map.

## 7. Status ledger

| Claim | Status |
|---|---|
| The BGN form canonically specifies the ordered 3+3 coordinate split | **PROVED from the displayed H** |
| \(A_\pm=I\pm\bar K/2\) are positive definite and invertible | **PROVED from the exact annihilator** |
| The six directions have 3+3 sign-resolved transports | **EXACT_CONSTRUCTION** |
| Face-poset composition and square compatibility | **PROVED** |
| Flatness and gauge triviality | **PROVED** |
| BGN naturality and Hodge commutation | **PROVED** |
| Physical derivation of the coefficient and 3+3 metric | **OPEN** |
| Nontrivial curvature/monodromy or Q6–Heawood Hodge equivalence | **NOT CLAIMED** |
