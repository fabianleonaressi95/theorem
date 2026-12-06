# Möbius root-dilation, Mellin shifts, scale translations, and the Q6 heat representation

**Status:** exact arithmetic identities and a finite-dimensional intertwining theorem. This revision corrects a false eigenfunction claim in the earlier draft: powers are not eigenfunctions of the root-dilation operator \(f(x)\mapsto f(x^{1/m})\). The zeta multiplier belongs instead to the distinct scale-translation representation \(f(x)\mapsto f(x/m)\).

## 1. The classical root-dilation pair

For functions on \((0,\infty)\), define
\[
(\mathcal S_{\rm root}f)(x)=\sum_{m\ge1}\frac1m f(x^{1/m}),\qquad
(\mathcal T_{\rm root}f)(x)=\sum_{m\ge1}\frac{\mu(m)}m f(x^{1/m}).
\]
Work first on
\[
\mathcal F_2=\{f:(0,\infty)\to\mathbb C:\ f(y)=0\text{ for }0<y<2\}.
\]
For each fixed \(x\), only finitely many indices contribute. Collecting terms with product \(r=mn\) gives
\[
(\mathcal T_{\rm root}\mathcal S_{\rm root}f)(x)
=\sum_{r\ge1}\frac{f(x^{1/r})}{r}\sum_{m\mid r}\mu(m)=f(x),
\]
and the reverse composition is identical. Hence
\[
\boxed{\mathcal T_{\rm root}\mathcal S_{\rm root}
=\mathcal S_{\rm root}\mathcal T_{\rm root}=I\quad\text{on }\mathcal F_2.}
\]
This is the exact prime-power/Möbius inversion pair.

## 2. Mellin transform of root dilation

For \(\mathcal Mf(s)=\int_1^\infty f(x)x^{-s-1}\,dx\), substitution \(x=y^m\) gives
\[
\mathcal M[f(x^{1/m})](s)=m\,\mathcal Mf(ms).
\]
Thus, whenever the relevant sums and integrals may be interchanged,
\[
\mathcal M[\mathcal S_{\rm root}f](s)=\sum_{m\ge1}\mathcal Mf(ms),\qquad
\mathcal M[\mathcal T_{\rm root}f](s)=\sum_{m\ge1}\mu(m)\mathcal Mf(ms).
\]
These are scale-shift operators on the Mellin variable \(s\), not pointwise multiplication by \(1/\zeta(1+s)\).

**Correction to the previous draft.** For \(f_z(x)=x^z\),
\[
f_z(x^{1/m})=x^{z/m},
\]
so the root-dilation sum is \(\sum_m m^{-1}x^{z/m}\), not \(x^z\sum_m m^{-z-1}\). In general \(x^z\) is not an eigenfunction of \(\mathcal S_{\rm root}\) or \(\mathcal T_{\rm root}\). The earlier eigenfunction statement and the resulting description of the Gram coefficients as root-dilation eigenvalues are withdrawn.

## 3. A different action: multiplicative scale translations

Define the scale-translation operators
\[
(V_m f)(x)=f(x/m),\qquad m\in\mathbb N.
\]
They form a representation of the multiplicative monoid:
\[
V_mV_n=V_{mn},\qquad V_1=I.
\]
For the power character \(e_z(x)=x^z\),
\[
V_m e_z=m^{-z}e_z.
\]
For \(\Re z>0\), the Dirichlet series converge absolutely, and therefore
\[
\mathcal A e_z
:=\sum_{m\ge1}\frac{\mu(m)}m V_m e_z
=e_z\sum_{m\ge1}\frac{\mu(m)}{m^{1+z}}
=\frac{1}{\zeta(1+z)}e_z.
\]
Similarly,
\[
\mathcal B e_z:=\sum_{m\ge1}\frac1m V_m e_z
=\zeta(1+z)e_z.
\]
Thus \(1/\zeta(1+z)\) is an eigenvalue of the **scale-translation Möbius operator** \(\mathcal A\), not of the classical root-dilation operator \(\mathcal T_{\rm root}\).

In logarithmic coordinate \(t=\log x\), \(V_m\) is translation:
\[
(V_mF)(t)=F(t-\log m).
\]
The character \(e^{zt}\) is its eigenfunction with multiplier \(m^{-z}\).

## 4. Exact intertwining with a finite Hodge Laplacian

Let \((C^\bullet,d)\) be a finite-dimensional Hilbert cochain complex, with Hodge Laplacian \(\Delta_k\) in degree \(k\). Let \(E_{k,\lambda}=\ker(\Delta_k-\lambda I)\), and let \(P_{k,\lambda}\) be the orthogonal spectral projector. On the positive spectral subspace define
\[
H_{k,m}=m^{-\Delta_k}
:=e^{-(\log m)\Delta_k}
=\sum_{\lambda>0}m^{-\lambda}P_{k,\lambda}.
\]
The Möbius-weighted heat operator is
\[
G_k=\sum_{m\ge1}\frac{\mu(m)}m H_{k,m}
=\sum_{\lambda>0}\frac{1}{\zeta(1+\lambda)}P_{k,\lambda},
\]
with \(G_k=0\) on \(\ker\Delta_k\). The series converges absolutely in operator norm on the positive spectral subspace because the positive spectrum is finite and bounded away from zero. It is not defined by the divergent scalar series \(\sum_m\mu(m)/m\) on harmonic vectors.

### Theorem 1 — Q6 spectral scale-intertwining

For each degree \(k\), define the finite spectral-character space
\[
\mathscr X_k=\bigoplus_{\lambda>0} e^{\lambda t}\otimes E_{k,\lambda}.
\]
Define \(\Phi_k:C^k_{\perp\mathcal H}\to\mathscr X_k\) by
\[
\Phi_k(v)=\sum_{\lambda>0}e^{\lambda t}\otimes P_{k,\lambda}v.
\]
On \(\mathscr X_k\), let \(V_m^{\rm spec}\) translate the scale coordinate by
\(t\mapsto t-\log m\). Then
\[
V_m^{\rm spec}\Phi_k=\Phi_k H_{k,m}.
\]
Consequently, for the absolutely convergent Möbius-weighted sums,
\[
\boxed{\mathcal A_k^{\rm spec}\Phi_k=\Phi_kG_k,\qquad
\mathcal A_k^{\rm spec}:=\sum_{m\ge1}\frac{\mu(m)}m V_m^{\rm spec}.}
\]
On each \(\lambda\)-sector, both sides act by the same scalar
\[
\sum_{m\ge1}\frac{\mu(m)}{m^{1+\lambda}}
=\frac1{\zeta(1+\lambda)}.
\]

**Proof.** On \(E_{k,\lambda}\), \(H_{k,m}\) acts as \(m^{-\lambda}\). On the corresponding character \(e^{\lambda t}\), translation by \(-\log m\) also acts as \(e^{\lambda(t-\log m)}=m^{-\lambda}e^{\lambda t}\). This proves the single-\(m\) intertwining. Summing with coefficients \(\mu(m)/m\) is permitted on the positive spectrum by absolute convergence, and yields the displayed identity. \(\square\)

This is an exact representation-theoretic bridge between **multiplicative scale translations** and Q6 heat evolution, after restricting the scale-character exponents to the positive Hodge spectrum. It is not an identification of root dilation \(x\mapsto x^{1/m}\) with Q6 incidence.

## 5. Chain-map property

The Hodge Laplacians satisfy
\[
d_k\Delta_k=\Delta_{k+1}d_k.
\]
Functional calculus therefore gives
\[
d_k e^{-t\Delta_k}=e^{-t\Delta_{k+1}}d_k
\]
and, on the positive spectral subspaces,
\[
\boxed{d_kG_k=G_{k+1}d_k.}
\]
Because \(1/\zeta(1+\lambda)>0\) for every \(\lambda>0\), with the stipulated zero value at \(\lambda=0\),
\[
\ker G_k=\ker\Delta_k=\mathcal H^k.
\]
These are finite-dimensional theorems; matrix residuals are numerical validations, not the proof.

## 6. Gram/Riemann R coefficients

The Gram series is
\[
R(e^t)=1+\sum_{k\ge1}\frac{t^k}{k\,k!\,\zeta(k+1)}.
\]
The coefficients \(1/\zeta(k+1)\) are the eigenvalues of the scale-translation Möbius operator \(\mathcal A\) on the characters \(e^{kt}=x^k\). Hence
\[
R(e^t)=1+\sum_{k\ge1}\frac{t^k}{k\,k!}\,\lambda_{\mathcal A}(k).
\]
This coefficient identity is valid in the stated positive-exponent regime. It is not a statement that the Gram series is an eigenfunction or operator exponential of the root-dilation transform.

## 7. Q6 instance and scope

For the repository's stored Q6 square 2-skeleton \(C^0\to C^1\to C^2\), use its actual incidence matrices and standard Euclidean cochain inner products to form \(\Delta_0,\Delta_1,\Delta_2\). The construction above applies degree by degree. The stored model has dimensions \(64,192,240\), and no \(D_2\) incidence is included; its degree-2 harmonic sector must not be confused with the cohomology of the fully filled six-cube.

**Proved:** the scale-translation/heat intertwining on the spectral-character space; the Möbius Dirichlet multiplier on each positive spectral sector; the chain-map identity and harmonic kernel statement.

**Numerically checked in the companion audit:** the Q6 spectra, the chain-map residuals, and truncated Möbius heat sums with explicit tail bounds.

**Open / not claimed:** a canonical map from the classical root-dilation action to Q6 incidence; a prime-counting formula from Q6; an extension of the absolutely convergent Dirichlet-series argument to the critical strip; any physical coupling or fine-structure prediction.
