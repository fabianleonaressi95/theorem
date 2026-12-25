# Flat rank-21 BGN-equivariant cellular sheaf on the cubical Q6 complex

**Status:** exact functorial construction from the certified minimal quotient.  
**Interpretation:** a mathematically coherent candidate transport system. Its flatness is proved; its physical identification with actual Q6 edge transport remains open.

## 1. Coefficient space

Let (W=\mathbb Q^{64}/N) be the minimal BGN-compatible Fano extension from the observability quotient, with \(\dim W=21\), and let \(\bar K\) be the induced self-adjoint operator. It satisfies
\[
\bar K(\bar K^2-I)(\bar K^2-2I)=0.
\]
Its real spectrum is contained in \(\{0,\pm1,\pm\sqrt2\}\), with total multiplicities 7, 12 and 2, respectively.

Set
\[
A=I_W+\tfrac12\bar K.
\]
The eigenvalues of (A) belong to
\[
\left\{1,\tfrac12,\tfrac32,1-\tfrac{\sqrt2}{2},1+\tfrac{\sqrt2}{2}\right\},
\]
all strictly positive. Thus (A) is positive definite and invertible. Every integer power (A^m), including negative powers, is well-defined, positive definite, and commutes with \(\bar K\).

## 2. Cells and gauge potential

Represent a cell \(\sigma\) of the standard 6-cube by a pair of disjoint sets \((F_0(\sigma),F_1(\sigma))\): coordinates fixed to 0 and coordinates fixed to 1. The remaining coordinates are free. The cells of \(Q_6^{(2)}\) are those with at most two free coordinates.

Define the integer-valued cell potential
\[
m(\sigma)=\sum_{i\in F_1(\sigma)}i,
\]
where coordinates are indexed by \(i=1,\ldots,6\). Assign the invertible gauge
\[
g_\sigma=A^{m(\sigma)}.
\]

If \(\sigma\le\tau\) in the face poset (so \(\sigma\) is a face of \(\tau\)), then every coordinate fixed to 1 on \(\tau\) is also fixed to 1 on \(\sigma\). Hence
\[
F_1(\tau)\subseteq F_1(\sigma),\qquad
m(\tau)\le m(\sigma).
\]

## 3. Restriction maps and exact square compatibility

Give every cell the stalk (W), and for each face relation \(\sigma\le\tau\) define
\[
\rho_{\sigma\le\tau}
=g_\tau g_\sigma^{-1}
=A^{m(\tau)-m(\sigma)}.
\]
For \(\sigma=\tau\), this is the identity. For every chain \(\sigma\le\tau\le\upsilon\),
\[
\rho_{\tau\le\upsilon}\rho_{\sigma\le\tau}
=(g_\upsilon g_\tau^{-1})(g_\tau g_\sigma^{-1})
=g_\upsilon g_\sigma^{-1}
=\rho_{\sigma\le\upsilon}.
\]
This is the full face-poset functoriality relation, not merely a check of selected square faces. In particular every cubical square has trivial transport holonomy. All restrictions are isomorphisms, so this is a rank-21 cellular local system.

The construction is explicitly gauge-trivial: the maps (g_\sigma^{-1}) identify it with the constant coefficient system. No nontrivial monodromy is claimed.

## 4. BGN-equivariance

Since every restriction is an integer power of (A), and (A) is a polynomial in \(\bar K\),
\[
\rho_{\sigma\le\tau}\bar K
=\bar K\rho_{\sigma\le\tau}.
\]
Therefore the cellwise maps \(\bar K_\sigma=\bar K\) form a natural sheaf endomorphism
\[
\mathscr K:\mathcal F_A\longrightarrow\mathcal F_A.
\]
For the cellular sheaf coboundary,
\[
(d^k x)_\tau
=\sum_{\sigma\prec\tau}[\sigma:\tau]\,
\rho_{\sigma\le\tau}x_\sigma,
\]
the commutation of each restriction with \(\bar K\) gives
\[
d^k\mathscr K^k=\mathscr K^{k+1}d^k.
\]

Because \(\bar K\) is self-adjoint on every stalk, the adjoint relation also commutes:
\[
(d^k)^*\mathscr K^{k+1}
=\mathscr K^k(d^k)^*.
\]
Consequently the sheaf Hodge Laplacians satisfy
\[
\boxed{[\Delta^k_{\mathcal F_A},\mathscr K^k]=0}
\]
for every degree.

## 5. Metric and spectral interpretation

There are two natural metric choices.

1. **Transported metric.** Give the stalk at \(\sigma\) the inner product
   \[
   \langle u,v\rangle_\sigma
   =\langle g_\sigma^{-1}u,g_\sigma^{-1}v\rangle_W.
   \]
   Then the gauge maps are unitary and the sheaf is unitarily equivalent to the constant rank-21 sheaf. Its Hodge spectrum is exactly the constant-sheaf spectrum, repeated 21 times. The BGN endomorphism remains self-adjoint because every (g_\sigma) commutes with \(\bar K\).

2. **Uniform stalk metric.** Use the same quotient inner product on every stalk. The restriction maps are then generally non-orthogonal, so the resulting Hodge Laplacian need not be isospectral to the constant-sheaf Laplacian. BGN commutation still holds, since the restrictions commute with the self-adjoint \(\bar K\).

The transported metric is the canonical choice if the goal is to preserve the established constant-sheaf Hodge spectrum. The uniform metric is a different weighted geometric model and would require separate spectral computation.

## 6. What remains physically open

The coordinate powers (A^i) are a coherent, BGN-equivariant choice, but the choice is presently algebraic. No independent physical derivation has yet shown that these are the actual transports associated with the six Q6 directions, nor that the cell potential (m(\sigma)) corresponds to a measured or geometric connection. The construction therefore supplies a flat candidate local system, not an experimentally or geometrically validated connection.

The direct descent obstruction to the seven-dimensional Fano stalk is unchanged: the 21-dimensional extension is necessary for the BGN action to be well-defined.

## 7. Literature alignment

The face-poset functoriality, cellular cochains and sheaf Hodge Laplacian follow the framework of Hansen–Ghrist, *Toward a Spectral Theory of Cellular Sheaves*, J. Appl. Comput. Topol. 3 (2019), 315–358, DOI 10.1007/s41468-019-00038-7. The present construction is a concrete flat rank-21 instance with an additional commuting self-adjoint endomorphism; it does not assert a new general theorem about cellular sheaves.

## 8. Status ledger

| Claim | Status |
|---|---|
| (A=I+\frac12\bar K) is positive definite and invertible | **PROVED** from the exact spectrum |
| Face-poset restrictions satisfy all composition identities | **PROVED** by the gauge formula |
| All square holonomies are trivial | **PROVED** |
| The rank-21 local system is gauge-trivial | **PROVED** |
| BGN defines a natural sheaf endomorphism | **PROVED** |
| BGN commutes with cellular coboundary and Hodge Laplacians | **PROVED** |
| Transported-metric Hodge spectrum equals constant-sheaf spectrum | **PROVED** by unitary gauge |
| Physical interpretation of the six direction transports | **OPEN** |
| Nontrivial monodromy or Q6–Heawood Hodge equivalence | **NOT CLAIMED** |
