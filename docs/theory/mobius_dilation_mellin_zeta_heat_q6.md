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


## 8. Continuous scale semigroup: the intrinsic geometric realization

The scale action need not be introduced only at integer scales. For every real (r>0), define
[
H_{k,r}=r^{-Delta_k}:=exp[-(log r)Delta_k].
]
Then
[
H_{k,r}H_{k,s}=H_{k,rs},qquad H_{k,1}=I,
]
and
[
rac{partial}{partiallog r}H_{k,r}
=-Delta_kH_{k,r}.
]
Thus the positive Hodge Laplacian is the infinitesimal generator of a canonical representation of the multiplicative group (mathbb R_{>0}) on cochains. Restricting (r) to positive integers recovers (H_{k,m}) used in the Möbius Dirichlet series.

The scale-translation representation on logarithmic coordinates is
[
(	au_rF)(t)=F(t-log r).
]
On the spectral-character space (e^{lambda t}otimes E_{k,lambda}), it acts by (r^{-lambda}), exactly as (H_{k,r}). Therefore the intertwining holds for every (r>0), not merely for integer (m):
[
	au_rPhi_k=Phi_kH_{k,r}.
]

**Interpretation.** This gives a canonical continuous scale dynamics generated by the Q6 Hodge Laplacian. The arithmetic Möbius operator is obtained by sampling that dynamics at integer scales and applying the Möbius-weighted Dirichlet sum. The geometry supplies the scale semigroup; the arithmetic supplies the coefficients (mu(m)/m).

This still does not identify the original root-dilation action (x\mapsto x^{1/m}) with the Q6 semigroup. It also does not imply that Q6 determines the primes: the integer sampling and Möbius weights are external arithmetic input.

### Theorem 2 — Continuous multiplicative-scale intertwining

For each degree (k), on
[
mathscr X_k=igoplus_{lambda>0}e^{lambda t}otimes E_{k,lambda},
]
the map (Phi_k(v)=sum_{lambda>0}e^{lambda t}otimes P_{k,lambda}v) satisfies
[
	au_rPhi_k=Phi_k r^{-Delta_k}qquad(r>0).
]
Moreover, (partial_{log r}(Phi_kH_{k,r}v)=-Phi_kDelta_kH_{k,r}v). The representation law and generator identity follow directly from the spectral decomposition of the finite-dimensional self-adjoint operator (Delta_k). (square)

## 9. Archival source for the historical letter

The historical document discussed in the companion prime-counting audit is Srinivasa Ramanujan, *Letters to G. H. Hardy*, 1913–1914, Cambridge University Library, **MS Add. 7011** (five letters, with a 1940 covering letter by Hardy). The digital surrogate is [Cambridge University Digital Library, MS-ADD-07011](https://cudl.lib.cam.ac.uk/view/MS-ADD-07011), with the first-page viewer at [MS-ADD-07011/1](https://cudl.lib.cam.ac.uk/view/MS-ADD-07011/1). The AMS reproduction identifies the 27 February 1913 letter page as folio 5r of this manuscript. This is a provenance citation; formula-level collation requires direct inspection of the manuscript image.

## 10. Scope and open questions

**Proved:** continuous multiplicative-scale semigroup law; generator identity; scale-character intertwining; Möbius Dirichlet multiplier on positive Hodge eigenvalues; chain-map property.

**Numerically checked:** finite Q6 spectra, chain-map residuals, and truncated Möbius heat sums as recorded in the companion audit.

**Open:** whether an independently motivated geometric or combinatorial construction can recover the integer-scale sampling and Möbius weights from additional Q6 structure, rather than importing them as arithmetic data. No prime-counting identity or physical law is claimed.


## 11. Divisor-poset lift: an exact operator-valued Möbius inverse

The open question in Section 10 can be split into two separate questions: (i) can the already-defined Q6 scale semigroup carry divisor-poset inversion exactly? (ii) can Q6 itself generate the integer divisibility poset and its Möbius function? The first has a positive theorem; the second remains open.

Let
\[
(a*b)(n)=\sum_{d\mid n}a(d)b(n/d)
\]
be Dirichlet convolution, and set
\[
a(n)=n^{-1},\qquad b(n)=\mu(n)n^{-1}.
\]
The classical divisor identity gives
\[
(a*b)(n)=n^{-1}\sum_{q\mid n}\mu(q)=\delta_{n,1}.
\]
Now suppose \(H_n\) is the Q6 scale representation, so \(H_1=I\) and \(H_dH_e=H_{de}\). For the Hodge semigroup, \(H_n=n^{-\Delta}\). Define operator-valued coefficient kernels
\[
A_n=n^{-1}H_n,\qquad B_n=\mu(n)n^{-1}H_n.
\]
Then
\[
\begin{aligned}
\sum_{d\mid n}A_dB_{n/d}
&=n^{-1}\sum_{d\mid n}\mu(n/d)H_dH_{n/d}\\
&=n^{-1}H_n\sum_{q\mid n}\mu(q)
=\delta_{n,1}I.
\end{aligned}
\]
The reverse convolution is the same. Therefore these kernels are exact two-sided inverses in the algebra of operator-valued arithmetic functions, whenever the scale operators form a multiplicative representation. This is an algebraic identity, not a numerical inference.

**Interpretation:** Q6 supplies a canonical family \(H_n=n^{-\Delta}\) satisfying the required composition law. The divisor-poset incidence algebra supplies the zeta/Möbius inverse. This is a rigorous coupling of the geometric scale semigroup to arithmetic inversion.

**Crucial limitation:** the integer labels, divisibility relation, and classical \(\mu(n)\) are still external arithmetic input. This result does **not** show that Q6 incidence, its automorphism group, or its refinement maps discover the primes or derive the Möbius function. That stronger intrinsic-generation problem remains open.

The exact rational coefficient audit is implemented in `audits/q6_divisor_incidence.py`, with tests in `tests/test_q6_divisor_incidence.py` and a reproducibility note in `research/Q6_DIVISOR_INCIDENCE_MOBIUS_AUDIT_2026-12-06.md`.

## 12. Rational cubical refinement tower and the geometric divisibility poset

The previous sections coupled the Q6 heat scale semigroup to the classical divisibility-poset Möbius inverse. We can now realize that poset geometrically by rational cubical subdivisions of the same six-cube.

Let Q=[0,1]^6, and let K_n be its product grid with n equal intervals in each coordinate. Its number of k-cells is
\[
\#K_n^{(k)}={6\choose k}n^k(n+1)^{6-k}.
\]
For n=1, the dimensions in degrees 0, 1, 2 are exactly 64, 192, 240, the Q6 square 2-skeleton. The level-n grids are refinements of the same cube.

The one-dimensional vertex set is V_n={j/n: 0<=j<=n}. Exact rational containment gives
\[
V_n\subseteq V_m\Longleftrightarrow n\mid m.
\]
Therefore K_n refines K_m precisely when n divides m. This realizes the divisibility order as a geometric grid-refinement order.

For one coordinate, subdivision by a sends vertex j to aj and an oriented edge to
\[
S_a([j,j+1])=\sum_{r=0}^{a-1}[aj+r,aj+r+1].
\]
Taking the sixfold tensor product and restricting to degrees 0,1,2 gives exact integer chain maps satisfying
\[
\partial S_a=S_a\partial,\qquad S_b^{(an)}S_a^{(n)}=S_{ab}^{(n)}.
\]
The audit checks these identities cell-by-cell for factors 2 and 3, including 1->2->6, 1->3->6 and 2->4->12.

The incidence Möbius function is computed from the geometric order alone:
\[
\mu_{ref}(n,n)=1,\qquad
\mu_{ref}(n,m)=-\sum_{n\preceq r\prec m}\mu_{ref}(n,r).
\]
The recursion does not use a prime sieve or factor m/n. On tested intervals it agrees with arithmetic mu(m/n); e.g. mu_ref(1,4)=0 and mu_ref(1,6)=1.

**Strengthened conclusion:** after choosing the uniform rational refinement tower, the Möbius coefficients are recovered as the incidence inverse of the geometric scale poset; they need not be supplied as a precomputed arithmetic sequence. **Remaining limitation:** the unscaled Q6 complex does not itself select the family of integer uniform subdivisions, so the scale labels remain input. This is not a prime-prediction theorem.

Implementation: audits/q6_cubical_refinement_poset.py. Tests: tests/test_q6_cubical_refinement_poset.py. Independent report: research/Q6_CUBICAL_REFINEMENT_MOBIUS_AUDIT_2026-12-06.md. The refinement maps are chain maps; their compatibility with the existing standard-inner-product Hodge Laplacians remains open and requires a separate mass-transfer theorem.
