# Metric-compatible C6 intertwiner: field to Q6 directions

## Result

Let
\[
K=\mathbb Q(s,t),\qquad s^2=3,\qquad t^3+t^2-2t-1=0.
\]
Then \([K:\mathbb Q]=6\), and \(\kappa_7=s(1+2t-2t^2)\).
Use the order-six Galois generator
\[
\sigma(s)=-s,\qquad \sigma(t)=t^2-2.
\]
It acts regularly on the six Q6 coordinate-direction labels by the cyclic
shift \(P e_j=e_{j+1\pmod6}\).

A normal element is
\[
\theta=(1+t)(1+s).
\]
Its conjugates \(\beta_j=\sigma^j(\theta)\), \(j=0,\ldots,5\), form a
\(\mathbb Q\)-basis of \(K\). In the rational power basis
\((1,t,t^2,s,st,st^2)\), their column matrix \(B\) has
\[
\det B=32.
\]

## Trace metric and exact Gram matrix

The trace pairing is
\[
g_K(u,v)=\operatorname{Tr}_{K/\mathbb Q}(uv).
\]
Its Gram matrix in the power basis is
\[
G=\begin{pmatrix}
6&-2&10&0&0&0\\
-2&10&-8&0&0&0\\
10&-8&26&0&0&0\\
0&0&0&18&-6&30\\
0&0&0&-6&30&-24\\
0&0&0&30&-24&78
\end{pmatrix},
\quad
\det G=4\,148\,928=2^6\,3^3\,7^4.
\]
The normal-basis Gram matrix \(H=B^TGB\) is the exact symmetric circulant
\[
H=\begin{pmatrix}
48&4&-8&-24&-8&4\\
4&48&4&-8&-24&-8\\
-8&4&48&4&-8&-24\\
-24&-8&4&48&4&-8\\
-8&-24&-8&4&48&4\\
4&-8&-24&-8&4&48
\end{pmatrix}.
\]
Thus \(HP=PH\). Since \(H\) is positive definite, its positive inverse
square root \(R=H^{-1/2}\) also commutes with \(P\).

## Constructive metric intertwiner

Let \(C=BR\). Then
\[
C^TGC=R^THR=I_6.
\]
Define
\[
\boxed{U=C^{-1}=H^{1/2}B^{-1}.}
\]
It maps field coordinates to the six orthonormal Q6 direction coordinates.
The normal-basis relation \(\sigma(B)=BP\), together with \(RP=PR\), gives
\[
\boxed{U\,\rho_K(\sigma)=P\,U},\qquad
\boxed{U^TU=G}.
\]
Therefore the two requirements—equivariance and metric compatibility—are
simultaneously satisfiable over \(\mathbb R\). This is an explicit construction,
not merely an existence argument.

The transported operator is
\[
T_{\rm dir}=U\,m_{\kappa_7}\,U^{-1}.
\]
It is real symmetric and has characteristic polynomial
\[
x^6-249x^4+171x^2-27.
\]
The script verifies the exact field matrices, normal-basis determinant,
trace Gram matrices, and characteristic polynomial with rational arithmetic;
it then verifies the whitening, metric identity, equivariance and spectrum
at 80-digit precision.

## Important obstruction and limits

There is no rational isometry from this rational power-basis metric to the
standard Euclidean lattice metric: if \(U\) were rational and \(U^TU=G\),
then \((\det U)^2=\det G\), whereas
\[
\det G=2^6\,3^3\,7^4
\]
is not a square in \(\mathbb Q\). In particular, this construction is a real
orthogonal identification, not an integral-lattice identification.

The normal element \(\theta\), the generator \(\sigma\), and the labeling of
the six cube directions are choices. Thus this produces a metric-compatible
equivariant intertwiner but does not yet prove that it is canonical under the
full cube symmetry, compatible with the Q6 Hodge operators, or compatible
with previously audited holonomies. Those are separate tests. No claim is
made that the transported operator commutes with the C6 action: it does not;
Galois conjugation permutes the multiplication operators.
