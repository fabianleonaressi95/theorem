# Operator-valued p-adic measure for the Q6 Liouvillian–Ramanujan deformation

**Date:** 2026-12-06  
**Status:** exact theorem under the stated finite-dimensional spectral hypotheses; application to the stored Q6 spectrum is conditional only on the stated self-adjoint nonnegative Hodge operator.

## 1. Setup

Let \(\mathcal H\) be a finite-dimensional real or complex Hilbert space and let
\[
\Delta=\sum_{\lambda\in\Lambda}\lambda P_\lambda,\qquad
0=\lambda_0\leq\lambda\leq\lambda_{\max},
\]
be self-adjoint and nonnegative, with mutually orthogonal spectral projections \(P_\lambda\) summing to the identity.

For \(\theta>0\), define
\[
H_d^{(\theta)}=d^{-\theta\Delta}
=\sum_{\lambda\in\Lambda}d^{-\theta\lambda}P_\lambda
\]
and
\[
C_q^{(\theta)}(n;\Delta)
=\sum_{d\mid(q,n)}\mu(q/d)\,dH_d^{(\theta)}.
\]
On the \(\lambda\)-eigenspace this is multiplication by
\[
c_q^{(\theta\lambda)}(n)
=\sum_{d\mid(q,n)}\mu(q/d)d^{1-\theta\lambda}.
\]

The parameter \(\theta\) is a genuine rescaling of the original heat/dilation law. The original deformation is recovered at \(\theta=1\).

## 2. Scalar local measure

For \(0<\alpha\leq1\), let \(dx_p\) be normalized additive Haar measure on \(\mathbb Z_p\), and define
\[
d\nu_{p,\alpha}(x)
=\frac{1-p^{-\alpha}}{1-p^{-1}}
|x|_p^{\alpha-1}\,dx_p.
\]
At \(x=0\), the density may be assigned any value; the singleton has Haar measure zero. Decomposing \(\mathbb Z_p\setminus\{0\}\) into valuation shells gives
\[
\nu_{p,\alpha}(p^k\mathbb Z_p)=p^{-\alpha k},\qquad k\geq0,
\]
and \(\nu_{p,\alpha}(\mathbb Z_p)=1\). In particular \(\alpha=1\) gives ordinary Haar measure.

Let
\[
\widehat{\mathbb Z}\simeq\prod_p\mathbb Z_p,\qquad
\nu_\alpha=\bigotimes_p\nu_{p,\alpha}.
\]
For every positive integer \(d\), the cylinder set \(d\widehat{\mathbb Z}\) has measure
\[
\nu_\alpha(d\widehat{\mathbb Z})=d^{-\alpha}.
\]

For \(a\geq1\), put \(X_k(x)=\mathbf1_{p^k\mid x}\) and \(t=p^\alpha\). Then
\[
c_{p^a}^{(1-\alpha)}(x)
=t^{a-1}(-X_{a-1}(x)+tX_a(x)).
\]
Since \(X_jX_k=X_{\max(j,k)}\) and
\(\mathbb E_{\nu_{p,\alpha}}X_k=t^{-k}\), direct calculation gives
\[
\mathbb E_{\nu_{p,\alpha}}c_{p^a}^{(1-\alpha)}=0,
\]
\[
\mathbb E_{\nu_{p,\alpha}}
\left[c_{p^a}^{(1-\alpha)}c_{p^b}^{(1-\alpha)}\right]=0
\quad(a\ne b),
\]
and
\[
\mathbb E_{\nu_{p,\alpha}}
\left[\left(c_{p^a}^{(1-\alpha)}\right)^2\right]
=t^{a-1}(t-1)
=p^{\alpha(a-1)}(p^\alpha-1).
\]
The product measure and multiplicativity in the modulus therefore imply, for all positive integers \(r,s\),
\[
\int_{\widehat{\mathbb Z}}
c_r^{(1-\alpha)}(x)c_s^{(1-\alpha)}(x)\,d\nu_\alpha(x)
=\delta_{rs}\,\mathcal N_\alpha(r),
\]
where
\[
\mathcal N_\alpha(1)=1,\qquad
\mathcal N_\alpha(q)=
\prod_{p^a\parallel q}p^{\alpha(a-1)}(p^\alpha-1).
\]
For \(\alpha=1\), \(\mathcal N_1(q)=\varphi(q)\), recovering classical Ramanujan orthogonality.

## 3. Operator-valued probability measure

Assume
\[
0<\theta<\frac1{\lambda_{\max}}
\]
when \(\lambda_{\max}>0\). For each eigenvalue put
\[
\alpha_\lambda=1-\theta\lambda\in(0,1].
\]
Define, for Borel \(A\subseteq\widehat{\mathbb Z}\),
\[
\boxed{\quad
\mathsf N_\theta(A)
=\sum_{\lambda\in\Lambda}\nu_{\alpha_\lambda}(A)P_\lambda.
\quad}
\]
This is a positive operator-valued probability measure:
\[
\mathsf N_\theta(A)\succeq0,\qquad
\mathsf N_\theta(\widehat{\mathbb Z})=I.
\]
It is spectral-diagonal with respect to \(\Delta\). Define the corresponding operator-valued arithmetic Gram integral by
\[
\mathfrak G_{r,s}^{(\theta)}
=\int_{\widehat{\mathbb Z}}
C_r^{(\theta)}(x;\Delta)^*
\,d\mathsf N_\theta(x)\,
C_s^{(\theta)}(x;\Delta).
\]
All three factors are diagonal in the same spectral resolution, so the scalar local theorem applies on each eigenspace and yields
\[
\boxed{\quad
\mathfrak G_{r,s}^{(\theta)}=0\quad(r\ne s),
\quad}
\]
and
\[
\boxed{\quad
\mathfrak G_{q,q}^{(\theta)}
=\sum_{\lambda\in\Lambda}
\mathcal N_{1-\theta\lambda}(q)P_\lambda.
\quad}
\]
Thus the renormalized Q6 deformation has exact operator-valued Ramanujan orthogonality.

## 4. Q6 parameter choice

For the stored positive Q6 spectral values
\[
\lambda\in\{2,4,6,8,10,12\},
\]
with the zero eigenspace included separately, choose
\[
\theta=\frac1{13}.
\]
Then
\[
\alpha_\lambda=1-\frac{\lambda}{13}
\in\left\{\frac{11}{13},\frac9{13},\frac7{13},
\frac5{13},\frac3{13},\frac1{13}\right\},
\]
and \(\alpha_0=1\). All local measures are positive probability measures. The resulting \(\mathsf N_{1/13}\) is therefore well-defined and the operator-valued Gram identity above holds exactly.

This statement concerns the spectral deformation \(H_d^{(1/13)}=d^{-\Delta/13}\), not the original unscaled \(H_d=d^{-\Delta}\).

## 5. No-go theorem for the original scale

For a scalar eigenvalue \(\lambda>1\), the original deformation has
\[
c_p^{(\lambda)}(x)=-1+p^{1-\lambda}\mathbf1_{p\mid x}.
\]
If a positive probability measure \(\nu\) made this function orthogonal to the constant, it would have to satisfy
\[
0=\int c_p^{(\lambda)}\,d\nu
=-1+p^{1-\lambda}\nu(p\widehat{\mathbb Z}),
\]
hence
\[
\nu(p\widehat{\mathbb Z})=p^{\lambda-1}>1,
\]
a contradiction. Consequently no positive normalized scalar measure can provide even the constant-orthogonality condition for that eigencomponent. The same obstruction applies to any positive operator-valued probability measure that is spectral-diagonal with respect to \(\Delta\), by compression to the \(\lambda\)-eigenspace.

For Q6 all listed positive eigenvalues exceed one. Hence the original \(\theta=1\) deformation cannot be repaired by a positive normalized spectral-diagonal measure. The rescaling \(\theta=1/13\) is not a proof to the contrary; it changes the scale generator.

## 6. Epistemic status and limitations

- **PROVED:** local \(p\)-adic cylinder probabilities and local prime-power orthogonality for \(0<\alpha\leq1\).
- **PROVED:** global scalar Ramanujan orthogonality under the product measure.
- **PROVED:** operator-valued orthogonality for a finite-dimensional nonnegative self-adjoint \(\Delta\), whenever \(\theta\lambda_{\max}<1\).
- **PROVED:** positive-measure obstruction for the original scale on every eigenspace with \(\lambda>1\).
- **APPLICATION:** for the stated Q6 positive spectrum, \(\theta=1/13\) is an admissible exact parameter.
- **NOT CLAIMED:** orthogonality for the original unscaled Q6 deformation; a canonical physical interpretation of the operator-valued measure; or a derivation of the Möbius function from Q6.

## 7. References for the measure-theoretic background

The normalized Haar measure on \(\mathbb Z_p\), its cylinder masses, and the product/local-field framework are standard; see:
- [Introductory notes on \(p\)-adic numbers and Haar measure](https://math.huji.ac.il/~parzan/padic2023.pdf), especially the normalized Haar measure and \(\mu_p(p\mathbb Z_p)=p^{-1}\).
- [Haar measure on \(p\)-adic fields](https://www.math.uni-bonn.de/people/huybrech/Magni.pdf), Proposition 1.94.

The weighted density above is derived here from the required cylinder law; the references are background for Haar measure, not sources for the orthogonality theorem proved in this note.


## 8. Characterization and uniqueness under explicit symmetry axioms

The construction above admits a useful uniqueness characterization, but the hypotheses matter. Fix a prime \(p\) and \(0<\alpha\leq1\), and write \(t=p^\alpha\). Let \(\rho\) be a Borel probability measure on \(\mathbb Z_p\), and set
\[
m_k=\rho(p^k\mathbb Z_p),\qquad m_0=1.
\]
Suppose every prime-power deformation is centered:
\[
\int_{\mathbb Z_p}c_{p^a}^{(1-\alpha)}(x)\,d\rho(x)=0
\qquad(a\geq1).
\]
Using the exact prime-power identity gives
\[
0=t^{a-1}(-m_{a-1}+t m_a),
\qquad m_a=t^{-1}m_{a-1}.
\]
Induction therefore forces
\[
\boxed{\rho(p^k\mathbb Z_p)=p^{-\alpha k}\quad(k\geq0).}
\]
This is a genuine uniqueness statement for all centered cylinder masses; it does not, by itself, determine how mass is distributed within each valuation shell.

To obtain uniqueness of the full Borel probability measure, add **unit invariance**:
\[
\rho(uA)=\rho(A)\qquad(u\in\mathbb Z_p^\times,
\ A\subseteq\mathbb Z_p\text{ Borel}).
\]
The unit group acts transitively on each shell \(p^k\mathbb Z_p^\times\). Unit invariance makes the conditional distribution on each shell the normalized invariant (Haar) distribution there. Since the shell masses are
\[
\rho(p^k\mathbb Z_p^\times)
=m_k-m_{k+1}=(1-p^{-\alpha})p^{-\alpha k},
\]
these conditions uniquely determine \(\rho\), and the resulting measure is precisely
\[
\frac{1-p^{-\alpha}}{1-p^{-1}}|x|_p^{\alpha-1}\,dx_p.
\]
The point \(0\) has mass zero because \(m_k\to0\).

For the profinite product \(\widehat{\mathbb Z}=\prod_p\mathbb Z_p\), impose in addition **independence of the prime coordinates**. The local uniqueness theorem then determines every factor, and the product probability measure \(\nu_\alpha=\bigotimes_p\nu_{p,\alpha}\) is the unique measure in this class. Equivalently, its finite-coordinate cylinder probabilities factor as products of the local probabilities.

### Operator-valued characterization

Let \(\Delta=\sum_\lambda\lambda P_\lambda\) be as in Section 1 and assume \(0<\theta\lambda_{\max}<1\) (with the zero-only case understood separately). Consider POVMs constrained to the form
\[
\mathsf M(A)=\sum_\lambda \rho_\lambda(A)P_\lambda,
\]
where each \(\rho_\lambda\) is a scalar Borel probability measure. If, for every eigenvalue \(\lambda\):

1. the local measures are invariant under multiplication by \(\mathbb Z_p^\times\);
2. all prime-power coefficients with exponent \(\alpha_\lambda=1-\theta\lambda\) are centered;
3. the prime coordinates are independent;

then each \(\rho_\lambda\) is forced to be \(\nu_{\alpha_\lambda}\), and hence
\[
\boxed{\mathsf M=\mathsf N_\theta.}
\]
Thus \(\mathsf N_\theta\) is unique **within this explicitly specified class** of spectral-diagonal, locally unit-invariant, prime-coordinate-independent POVMs satisfying prime-power centering. This is not a uniqueness theorem among arbitrary POVMs; dropping unit invariance leaves freedom in the conditional distribution within valuation shells, while dropping independence of the full p-adic coordinates leaves freedom in correlations among unit parts. Section 9 shows that dependence among valuation coordinates themselves is already excluded by complete Ramanujan orthogonality.

The characterization also makes the no-go result in Section 5 structurally transparent: for \(\theta=1\) and any eigenvalue \(\lambda>1\), the required local mass would be \(p^{\lambda-1}>1\), so no probability measure in this class (indeed, no positive probability measure at all) can satisfy even the first centering condition.

**Epistemic status:** the local cylinder-mass recurrence and the stated conditional uniqueness theorem are exact proofs. Unit invariance and independence are explicit characterization axioms, not consequences silently inferred from orthogonality alone.


## 9. What full Ramanujan orthogonality itself forces

The independence hypothesis in Section 8 can be weakened substantially if the **full** family is required to be orthogonal, rather than only the prime-power subfamilies. More precisely, fix \(0<\alpha\leq1\) and let \(\rho\) be any Borel probability measure on \(\widehat{\mathbb Z}\). Write
\[
M(d)=\rho(d\widehat{\mathbb Z}),\qquad F(d)=d^\alpha M(d).
\]
For every positive integer \(q\), the deformed coefficient is
\[
c_q^{(1-\alpha)}(x)=\sum_{d\mid q}\mu(q/d)d^\alpha\mathbf1_{d\widehat{\mathbb Z}}(x),
\]
so its mean is
\[
\int c_q^{(1-\alpha)}\,d\rho
=\sum_{d\mid q}\mu(q/d)F(d)=(\mu*F)(q).
\]
If the complete orthogonality relation holds, taking one index equal to 1 gives \(\int c_q\,d\rho=0\) for every \(q>1\), while \(F(1)=M(1)=1\). Thus \(\mu*F=\varepsilon\), and Möbius inversion forces \(F=\mathbf1\). Consequently
\[
\boxed{\rho(d\widehat{\mathbb Z})=d^{-\alpha}\quad\text{for every }d\geq1.}
\]
This is stronger than merely knowing the one-prime cylinder masses. For pairwise coprime prime powers \(p_i^{k_i}\),
\[
\rho\!\left(\bigcap_i p_i^{k_i}\widehat{\mathbb Z}\right)
=\prod_i p_i^{-\alpha k_i}.
\]
The random valuation coordinates \(v_p(x_p)\) are therefore mutually independent, each with tail law \(\Pr[v_p\geq k]=p^{-\alpha k}\) and shell law \((1-p^{-\alpha})p^{-\alpha k}\). The divisibility cylinders generate the sigma-algebra of the valuation map, so this is independence of the **valuation coordinates**, not merely pairwise independence.

Conversely, the cylinder law \(M(d)=d^{-\alpha}\) gives the complete Gram identity: since
\[
\mathbf1_{d\widehat{\mathbb Z}}\mathbf1_{e\widehat{\mathbb Z}}
=\mathbf1_{\operatorname{lcm}(d,e)\widehat{\mathbb Z}},
\]
all entries of the Gram matrix are fixed by these cylinder masses, and the same finite divisor calculation as in Section 2 yields \(\delta_{rs}\mathcal N_\alpha(r)\). Therefore, for arbitrary Borel probability measures, complete Ramanujan orthogonality is equivalent to the divisibility-cylinder law above.

### Exact boundary of uniqueness

The functions \(c_q\) are measurable with respect to the valuation sigma-algebra and are blind to the unit parts of the p-adic coordinates. Hence the complete Gram identities determine the pushforward of \(\rho\) under
\[
\widehat{\mathbb Z}\longrightarrow\prod_p\mathbb N_0,\qquad
x\longmapsto(v_p(x_p))_p,
\]
but do **not** determine the full Borel measure on \(\widehat{\mathbb Z}\). Correlations or alternative conditional laws of the unit parts that preserve the valuation pushforward are invisible to every \(c_q\). The product density in Section 2 is a canonical unit-invariant product lift, not the uniquely forced full measure.

Thus the sharper conclusion is:

- **DERIVED from full orthogonality:** all divisibility-cylinder masses and mutual independence of the valuation coordinates.
- **NOT DERIVED:** unit invariance, independence of the complete p-adic coordinates, or a unique full Borel lift.
- **SUFFICIENT but not necessary for the Gram identity:** choosing the canonical product of unit-invariant local densities.

The operator-valued statement applies eigenvalue by eigenvalue. For each spectral component \(\lambda\), full operator-valued orthogonality forces the scalar measure's divisibility-cylinder masses to be \(d^{-(1-\theta\lambda)}\), and hence forces the independent valuation law. It does not fix a unique POVM on the full profinite Borel space unless additional conditions on unit parts are imposed. This is a characterization of the observable arithmetic content, not an unrestricted uniqueness theorem for POVMs.


## 10. Operator-valued divisibility-cylinder characterization

The scalar conclusion of Section 9 has a direct operator formulation. For the spectral POVM constructed in Section 3, functional calculus gives, for every integer \(d\geq1\),
\[
\begin{aligned}
\mathsf N_\theta(d\widehat{\mathbb Z})
&=\sum_{\lambda}
  \nu_{1-\theta\lambda}(d\widehat{\mathbb Z})P_\lambda\\
&=\sum_{\lambda}d^{-(1-\theta\lambda)}P_\lambda\\
&=\boxed{d^{-(I-\theta\Delta)}}.
\end{aligned}
\]
Here \(d^{-B}:=\exp[-(\log d)B]\), defined by the finite-dimensional functional calculus. This is an exact identity, not an asymptotic approximation. In particular, for Q6 at \(\theta=1/13\),
\[
\mathsf N_{1/13}(d\widehat{\mathbb Z})
=d^{-(I-\Delta/13)}.
\]

The converse has a useful formulation that does not require assuming the POVM is spectral-diagonal. Let \(\mathsf M\) be any normalized positive operator-valued measure on \(\widehat{\mathbb Z}\), and suppose its operator-valued Ramanujan Gram relation holds for all indices. For an eigenvalue \(\lambda\), a unit vector \(u\in P_\lambda\mathcal H\) defines the scalar probability measure
\[
\rho_u(A)=\langle u,\mathsf M(A)u\rangle.
\]
Because \(C_q^{(\theta)}(x;\Delta)u
=c_q^{(1-\theta\lambda)}(x)u\), the scalar Gram relation for this vector state is precisely the scalar complete orthogonality relation of Section 9. Therefore
\[
\langle u,\mathsf M(d\widehat{\mathbb Z})u\rangle
=d^{-(1-\theta\lambda)}
\]
for every unit vector \(u\in P_\lambda\mathcal H\). By homogeneity and polarization,
\[
\boxed{
P_\lambda\mathsf M(d\widehat{\mathbb Z})P_\lambda
=d^{-(1-\theta\lambda)}P_\lambda.
}
\]
Thus full operator-valued orthogonality fixes every diagonal spectral compression of every divisibility cylinder, even for a POVM not assumed to commute with \(\Delta\).

**Important boundary:** these compression identities do not by themselves force the off-diagonal blocks \(P_\lambda\mathsf M(A)P_\mu\), \(\lambda\ne\mu\), to vanish. Consequently they do not prove that an arbitrary POVM must equal \(d^{-(I-\theta\Delta)}\) on cylinders as a full operator identity. That stronger identity follows for spectral-diagonal POVMs, including the canonical construction of Section 3. This separates what orthogonality forces without extra commutation assumptions from what follows only after imposing spectral diagonality.

For each spectral sector, the induced scalar state measures have the divisibility-cylinder law \(d^{-(1-\theta\lambda)}\); hence the valuation coordinates are mutually independent in that sector. No independence assertion across different spectral sectors, and no uniqueness assertion for the full POVM or its unit-part correlations, is implied.

**Epistemic status:** **PROVED** for the canonical spectral POVM identity and for the diagonal-compression converse under the stated full Gram hypothesis; **NOT CLAIMED** for vanishing of off-diagonal spectral blocks of an arbitrary POVM.


The companion regression tests check the spectral functional-calculus expression at the Q6 eigenvalues and document why diagonal compression data alone cannot eliminate off-diagonal positive blocks.


## 11. Uniqueness after imposing full unit-group invariance

The remaining freedom in Section 9 can be removed in the scalar problem by imposing invariance under the full profinite unit group
\[
G=\widehat{\mathbb Z}^{\times}=\prod_p\mathbb Z_p^{\times},
\qquad x\longmapsto ux.
\]
Assume \(0<\alpha\leq1\), and let \(\rho\) be a Borel probability on \(\widehat{\mathbb Z}\) satisfying both:

1. the divisibility-cylinder law \(\rho(d\widehat{\mathbb Z})=d^{-\alpha}\) for every \(d\geq1\);
2. unit invariance \(u_\ast\rho=\rho\) for every \(u\in G\).

For each prime, \(\rho(v_p\geq k)=p^{-\alpha k}\to0\), so \(v_p<\infty\) almost surely. Since the primes are countable, almost every point has finite valuation at every prime and can be written uniquely coordinatewise as
\[
x_p=p^{k_p}u_p,\qquad k_p\in\mathbb N_0,\quad u_p\in\mathbb Z_p^\times.
\]
The group \(G\) acts transitively on each fiber with fixed valuation vector \(k=(k_p)_p\). Its stabilizer is trivial on that fiber. The unique \(G\)-invariant probability on the fiber is therefore the translate of normalized Haar probability on \(G\). Disintegration over the valuation map gives
\[
\boxed{
\rho=\Big(\bigotimes_p\operatorname{Geom}_0(p^{-\alpha})\Big)
\otimes
\Big(\bigotimes_p h_p\Big)
}
\]
under the measurable identification \(x_p=p^{k_p}u_p\), where
\[
\Pr(k_p=k)=(1-p^{-\alpha})p^{-\alpha k}
\]
and \(h_p\) is normalized Haar measure on \(\mathbb Z_p^\times\). In particular, conditional on the entire valuation vector, the unit parts are independent Haar variables and their conditional law does not depend on that vector. The valuation law itself is the independent product law already forced by the complete Ramanujan orthogonality in Section 9.

**Scalar uniqueness theorem.** The divisibility-cylinder law plus invariance under all of \(\widehat{\mathbb Z}^{\times}\) uniquely determines the full Borel probability measure. It is precisely the canonical product of the local unit-invariant p-adic densities from Section 2.

**Operator-valued scope.** If a POVM is assumed spectral-diagonal,
\[
\mathsf M(A)=\sum_\lambda \rho_\lambda(A)P_\lambda,
\]
and each scalar state measure is invariant under the full unit group, the preceding theorem applies to each \(\rho_\lambda\). The full spectral-diagonal POVM is then uniquely determined and equals the canonical construction. For a general POVM without spectral diagonality, scalarization determines its diagonal spectral compressions but not its off-diagonal operator-valued measures; unit invariance of the base measure alone does not establish their vanishing. Thus **unit invariance removes the scalar lift ambiguity; spectral diagonality is still needed for full operator-valued uniqueness**.

The invariance assumption is genuinely additional: Ramanujan coefficients are blind to unit parts, so their Gram identities cannot imply this symmetry. It is a natural maximal-symmetry selection principle, not a consequence of orthogonality.

**Epistemic status:** **PROVED** for scalar uniqueness under full \(\widehat{\mathbb Z}^{\times}\)-invariance and for uniqueness within the spectral-diagonal POVM class; **OPEN / NOT CLAIMED** for uniqueness among arbitrary non-spectral-diagonal POVMs.
