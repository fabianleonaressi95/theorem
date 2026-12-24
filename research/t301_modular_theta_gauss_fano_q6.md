# T301-A/B/C — Modular theta, Gauss sums mod 7, and the explicit Q6–Fano quotient

**Parent:** T301 / PR #1694  
**Scope:** exact arithmetic and representation interfaces. This continues the same research branch; it does not merge the parent PR.  
**Status:** exact formulas below are PROVED; analytic modularity uses the classical theta-series theorem; no identification of F7 with F8 is made.

## A. Recovering the pre-existing theta work

The repository already contains **T078 — Phase–Theta–Zeta–Barycentric Spectral Bridge**, at the path theorems/T078-phase-theta-zeta-barycentric-spectral-bridge.md. T078 establishes a Dirichlet barycentric characteristic function, distinguishes it from a global theta lattice sum, and explains that a theta function requires a specified integer winding/charge lattice with a positive quadratic weight. T301 uses a different arithmetic source of a theta series: the rank-two Eisenstein integer lattice.

Keep the constructions distinct:
- T078: barycentric phase characteristic function and, conditionally, a global winding theta sum;
- T301: theta series of the positive-definite binary quadratic form Q(x,y)=x²−xy+y².

They can be compared only after an explicit common lattice/operator is defined.

## B. T301-A — exact modular form of the Eisenstein lattice

Put q=exp(2πiτ), Im(τ)>0, and define
\[
\theta_{\mathcal O}(\tau)=\sum_{a,b\in\mathbb Z}q^{a^2-ab+b^2}.
\]
The Gram matrix in the convention Q(x)=½xᵀAx is
\[
A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
\quad \det A=3,\quad
A^{-1}=\frac13\begin{pmatrix}2&1\\1&2\end{pmatrix}.
\]
The least positive N for which NA⁻¹ is integral with even diagonal is N=3. The rank is 2, so the theta weight is 1. The quadratic character is
\[
\chi(d)=\left(\frac{(-1)^1\det A}{d}\right)
=\left(\frac{-3}{d}\right)=\chi_{-3}(d).
\]
Thus the classical theta-series theorem gives
\[
\boxed{\theta_{\mathcal O}\in M_1(\Gamma_0(3),\chi_{-3}).}
\]
The theta-series theorem for positive-definite integral quadratic forms gives weight half the rank, level determined by the even-integral dual Gram matrix, and the associated quadratic character.

Because Z[ω] has class number one and six units, the coefficient of qⁿ, for n>0, is
\[
r_Q(n)=6\sum_{d\mid n}\chi_{-3}(d),
\quad
\chi_{-3}(d)=
\begin{cases}
0&3\mid d,\\
1&d\equiv1\pmod3,\\
-1&d\equiv2\pmod3.
\end{cases}
\]
Consequently
\[
\boxed{\theta_{\mathcal O}(\tau)=
1+6\sum_{n\ge1}\left(\sum_{d\mid n}\chi_{-3}(d)\right)q^n.}
\]
The first coefficients are
\[
1+6q+0q^2+6q^3+6q^4+0q^5+0q^6
+12q^7+0q^8+6q^9+0q^{10}+0q^{11}+6q^{12}+\cdots.
\]
The coefficient 12 at q⁷ reflects the two prime ideals above 7, each with six generators; it is not 6.

For p=(2−ω), the ideal lattice is the scaled/rotated copy (2−ω)Z[ω], and its norm form is 7Q. Hence
\[
\theta_{\mathfrak p}(\tau)=\theta_{\mathcal O}(7\tau).
\]
The scaled quadratic form has Gram matrix 7A and level 21. Its induced character is χ₋₃ on units modulo 21. Thus it is an oldform at level 21:
\[
\theta_{\mathfrak p}\in M_1(\Gamma_0(21),\chi_{-3}).
\]
The conjugate ideal has the same unweighted theta series:
\[
\theta_{\bar{\mathfrak p}}(\tau)=\theta_{\mathfrak p}(\tau),
\]
because complex conjugation is an isometry. Scalar theta alone therefore does **not** distinguish the two conjugate ideal channels. A distinction requires residue-twisted theta series or another explicitly defined phase/character observable.

### Mellin transform and Dedekind zeta

For Re(s)>1, Tonelli/Fubini and
\[
\int_0^\infty e^{-\pi t n}t^{s-1}dt=\Gamma(s)(\pi n)^{-s}
\]
give
\[
\int_0^\infty(\theta_{\mathcal O}(it/2)-1)t^{s-1}dt
=\Gamma(s)\pi^{-s}\sum_{\alpha\in\mathcal O\setminus\{0\}}N(\alpha)^{-s}.
\]
Each nonzero principal ideal has exactly six generators, so
\[
\boxed{
\int_0^\infty(\theta_{\mathcal O}(it/2)-1)t^{s-1}dt
=6\Gamma(s)\pi^{-s}\zeta_{\mathbb Q(\sqrt{-3})}(s).
}
\]
For p, the right-hand side is multiplied by 7⁻ˢ. This is the precise theta-to-Dedekind-zeta bridge for this lattice, in the stated normalization. The integral converges absolutely for Re(s)>1; continuation and functional equation follow from theta transformation/standard Dedekind zeta theory, not from termwise use of the integral outside its convergence domain.

## C. T301-B — exact character arithmetic modulo 7

Let ζ=exp(2πi/7), and let χ₇ be the quadratic character modulo 7:
\[
\chi_7(0)=0,\quad
(\chi_7(1),\ldots,\chi_7(6))=(1,1,-1,1,-1,-1).
\]
Since 7≡3 mod 4, the quadratic Gauss sum is
\[
G(\chi_7)=\sum_{a\in\mathbb F_7}\chi_7(a)\zeta^a
=i\sqrt7,\qquad G(\chi_7)^2=-7.
\]
The sign in i√7 uses the standard embedding ζ=exp(2πi/7). The algebraic identity G²=−7 is independent of decimal approximation. The quadratic Jacobi sum is
\[
J(\chi_7,\chi_7)=\sum_{a\in\mathbb F_7}\chi_7(a)\chi_7(1-a)
=-\chi_7(-1)=1.
\]

For the normalized additive Fourier matrix
\[
F_7=(7^{-1/2}\zeta^{ab})_{a,b\in\mathbb F_7},
\]
orthogonality of additive characters gives
\[
F_7^*F_7=I,\qquad F_7^2f(x)=f(-x),\qquad F_7^4=I.
\]
With this convention, tr(F₇)=i, tr(F₇²)=1, and the eigenvalue multiplicities are
\[
m_1=2,\quad m_{-1}=2,\quad m_i=2,\quad m_{-i}=1.
\]
These multiplicities follow from the traces and the fact that the eigenvalues lie in {1,−1,i,−i}.

### The unresolved f3 candidate from issue #1614

The earlier research issue records, but does not source-certify, the candidate period-seven vector
\[
(1,-(1+\alpha),-\alpha,\alpha,1+\alpha,-1,0),
\qquad \alpha=(2\cos(2\pi/7))^{-1}.
\]
Set x=2cos(2π/7). Then
\[
x^3+x^2-2x-1=0,\qquad
\alpha^3+2\alpha^2-\alpha-1=0.
\]
The vector has zero sum. These facts are exact, but they do not identify the vector as a multiplicative character, an eigenvector of F₇, or a specific Dirichlet series. Those claims remain OPEN until its original construction is recovered and its DFT/character transforms are computed. The field generated by α is the real cubic subfield of Q(ζ₇); it is not Q(√7).

## D. T301-C — an explicit linear syndrome from Q6 to Fano

Represent a trigram by a vector in F₂³, and write
\[
Q_6=F_2^3\oplus F_2^3,\qquad v=(L,R).
\]
Define the linear map
\[
H:Q_6\to F_2^3,\qquad H(L,R)=L+R.
\]
It has rank 3 and kernel
\[
\ker H=\{(L,L):L\in F_2^3\},\qquad |\ker H|=8.
\]
Every syndrome has exactly 8 preimages. The zero syndrome has 8 preimages and is excluded from projectivization; the seven nonzero syndromes are the seven points of PG(2,2), each with 8 preimages. Thus 64=8+7·8. Since the only nonzero scalar in F₂ is 1, each nonzero syndrome is already a unique projective point.

This map is invariant under left/right exchange: H(R,L)=H(L,R). It is equivariant under the diagonal subgroup
\[
GL(3,2)_{\rm diag}=\{(g,g):g\in GL(3,2)\},
\quad H(gL,gR)=gH(L,R).
\]
It is **not** equivariant under the full independent product GL(3,2)L×GL(3,2)R. Independent actions generally do not descend through H, because the kernel {(L,L)} is not preserved by arbitrary independent pairs (gL,gR).

### Explicit Singer labeling and the Fano difference set

Let
\[
F_8=F_2[u]/(u^3+u+1),\quad g=u.
\]
The powers gᵏ, in the basis (1,u,u²), are
\[
(1,2,4,3,6,7,5),\quad k=0,1,2,3,4,5,6,
\]
when a vector is encoded by its three binary coefficients. Since g³=g+1,
\[
1+g+g^3=0.
\]
Therefore the triples {gᵏ,gᵏ⁺¹,gᵏ⁺³}, k∈Z/7Z, are the seven lines of the Fano plane. This identifies the syndrome's seven nonzero vectors with cyclic Fano labels via a chosen bijection.

**Important:** this is a C₇-equivariant labeling of the seven nonzero vectors by powers of a Singer element. It does not identify F₇ with F₈, and it does not turn the Eisenstein residue field into the Fano vector space. The residue field F₇, the Singer group C₇, and the syndrome space F₂³ remain distinct structures.

### What the map proves and what it does not

PROVED:
- a surjective linear map H of rank 3;
- eight states in each syndrome fibre;
- eight diagonal states in the zero fibre;
- a well-defined Fano point for every state outside that zero fibre;
- invariance under channel exchange;
- equivariance under the diagonal GL(3,2).

NOT PROVED:
- compatibility with the full product group GL(3,2)L×GL(3,2)R;
- compatibility with the Eisenstein residue maps ρ₂,ρ₄;
- a spectral intertwiner between the arithmetic Fourier operator on C[F₇] and a Q6 operator;
- a physical interpretation of the quotient as spacetime or causal projection.

## E. Reproducible exact audit

Run:
python3 scripts/audits/t301_mod7_fano_q6_audit.py

The script uses only the Python standard library and checks:
1. the coefficient formula for the first 40 Eisenstein theta coefficients against direct enumeration of a²−ab+b²=n;
2. the exact quadratic-character values, Jacobi sum, and the Gauss-sum square in Z[ζ₇], reducing modulo 1+X+⋯+X⁶;
3. the seven Fano lines and pair-incidence counts;
4. the H(L,R)=L+R fibres, channel-swap invariance and diagonal linear equivariance for an explicit generating set of GL(3,2);
5. the Singer powers and identity 1+g+g³=0.

A passing script certifies only these finite/exact checks; it does not certify the analytic modular transformation theorem or any open intertwiner.

## References

- T078 repository source: theorems/T078-phase-theta-zeta-barycentric-spectral-bridge.md.
- Theta series of positive-definite integral lattices: weight, level and nebentypus from the dual lattice; Magma Handbook, “Theta Series as Modular Forms”: https://docs.magma-maths.org/LatticesQuadraticForms/Lattices/theta_modfrm.html.
- Binary quadratic theta series: weight one, level determined by the discriminant/level and quadratic character; Magma Handbook, “Modular Generators and q-Expansions”: https://magma.maths.usyd.edu.au/magma/handbook/text/1673.
- General theta-series theorem and character convention: https://link.springer.com/chapter/10.1007/978-3-030-56694-4_40.
