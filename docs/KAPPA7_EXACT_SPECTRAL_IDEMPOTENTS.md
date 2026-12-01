# Exact spectral idempotents and the Q6 / esagram extension boundary

## 1. Exact Galois action

Let \(K=\mathbb Q(\kappa)\), where
\[
S(X)=X^6-249X^4+171X^2-27.
\]
The six rational polynomials \(F_\sigma(X)\) in the exact audit define
\(\sigma(\kappa)=F_\sigma(\kappa)\). The script verifies
\[
S(F_\sigma(X))\equiv0\pmod{S(X)}
\]
and verifies preservation of the trace Gram matrix, all with rational
arithmetic. For the selected order-six generator \(\tau\),
\[
\tau^6=1,\qquad \tau^3(\kappa)=-\kappa.
\]
Its representation on the six embeddings is regular: character
\((6,0,0,0,0,0)\), characteristic polynomial \(X^6-1\).

## 2. Exact spectral idempotents

Since \(S\) has six distinct real roots \(\lambda_1,\ldots,\lambda_6\),
\[
K_\mathbb R=K\otimes_\mathbb Q\mathbb R\simeq\mathbb R^6.
\]
In this split algebra define
\[
e_i=\prod_{j\ne i}
\frac{\kappa\otimes1-1\otimes\lambda_j}{\lambda_i-\lambda_j}.
\]
These are the primitive idempotents given by Lagrange interpolation.
The factorization \(\prod_i(X-\lambda_i)=S(X)\) gives exactly
\[
e_i^2=e_i,\quad e_ie_j=0\ (i\ne j),\quad
\sum_i e_i=1,\quad \operatorname{Tr}(e_i)=1.
\]
Hence
\[
\operatorname{Tr}(e_i e_j)=\delta_{ij},\qquad
m_\kappa e_i=\lambda_i e_i.
\]
The primitive spectral basis is therefore exactly orthonormal for the
trace form. Galois permutes the embeddings and thus the idempotents:
\[
\sigma(e_i)=e_{\pi_\sigma(i)}.
\]
No intrinsic signs occur in this idempotent formulation; signs in
numerical eigenvectors are choices of representatives of eigenlines.

The six idempotents are canonical as an unordered set. Ordering roots,
choosing a generator, and matching its cycle to geometrically named Q6
directions remain choices. The intertwiner is canonical relative to
those choices, not absolutely canonical.

## 3. Antipodal involution

Since \(\tau^3(\kappa)=-\kappa\), the involution pairs each embedding
with the one having opposite eigenvalue:
\(\lambda\leftrightarrow-\lambda\). Under a cycle matching of the six
directions, this is \(j\mapsto j+3\pmod 6\), three antipodal pairs.
This is an exact consequence of the field automorphism.

## 4. Extension to the 64 esagrams: precise boundary

The six-dimensional result defines an orthogonal operator on the six
direction classes. It does **not** by itself define an operator on the
64 esagrams. For that extension, the actual six direction/permutation
operators \(R_j\) on the user's esagram state space must be specified,
including their action on K'un and on the \(1+7+7+49\) sectors.

If those operators are supplied and have the required C6 covariance,
one can test a lift such as
\[
\mathcal T=\sum_{j=0}^5\lambda_jR_j
\]
on each sector. This is a candidate formula, not a certified operator
until the \(R_j\) are the actual esagram permutations. Replacing them
with ordinary Boolean-cube bit flips would silently change the model,
so this audit does not do that.

In particular, the six-dimensional regular C6 module is not
automatically the seven-dimensional non-reference trigram sector.
An extension to \(1+7+7+49\) requires a specified embedding and action
on both seven-dimensional factors. No compatibility with full Q6 Hodge
operators, incidence, or prior holonomies is claimed.

## 5. Reproducibility

Run \`python audits/kappa7_exact_spectral_idempotents.py\`.
The script certifies automorphisms, trace-form preservation, group order,
and antipodal involution with exact rational arithmetic. The idempotent
identities are exact consequences of the splitting isomorphism and
Lagrange interpolation; no floating-point eigenvector calculation is
needed for them.
