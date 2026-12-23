# T301 — Eisenstein prime ideals, theta lattices, and the residue field F_7

**Status:** research specification with exact algebraic identities; analytic modularity and Q6 intertwiners remain open.  
**Branch:** `research/t301-eisenstein-ideal-theta-mod7`  
**Parent research record:** [Issue #1614](https://github.com/fabianleonaressi95/theorem/issues/1614)  
**Epistemic labels:** PROVED for the elementary algebra below; CONDITIONAL for maps that require a chosen representation; OPEN for spectral identifications.

## 1. Ring, norm, and splitting of 7

Let
\[
\omega=e^{2\pi i/3},\qquad \omega^2+\omega+1=0,
\qquad \mathcal O=\mathbb Z[\omega].
\]
For \(a,b\in\mathbb Z\),
\[
N(a+b\omega)=(a+b\omega)(a+b\bar\omega)
=a^2-ab+b^2.
\]
Set
\[
\pi=2-\omega,\qquad \bar\pi=2-\bar\omega.
\]
Then
\[
N(\pi)=N(\bar\pi)=7,\qquad
\pi\bar\pi=(2-\omega)(2-\bar\omega)=7.
\]
Thus, for \(\mathfrak p=(\pi)\) and \(\bar{\mathfrak p}=(\bar\pi)\),
\[
(7)=\mathfrak p\bar{\mathfrak p},\qquad
N(\mathfrak p)=N(\bar{\mathfrak p})=7.
\]
The two prime ideals are distinct: modulo \(\mathfrak p\), \(\omega\equiv2\), whereas modulo \(\bar{\mathfrak p}\), \(\omega\equiv4\).

## 2. The exact residue maps to F_7

Define
\[
\rho_2:\mathcal O\to\mathbb F_7,
\qquad \rho_2(a+b\omega)=a+2b\pmod7.
\]
This is a ring homomorphism because the relation \(\omega^2+\omega+1=0\) maps to
\(2^2+2+1=7=0\) in \(\mathbb F_7\). It is surjective, and its kernel is
\((2-\omega)=\mathfrak p\). Hence
\[
\boxed{\mathcal O/\mathfrak p\simeq\mathbb F_7.}
\]
Similarly,
\[
\rho_4(a+b\omega)=a+4b\pmod7,
\qquad \ker(\rho_4)=\bar{\mathfrak p},
\]
so \(\mathcal O/\bar{\mathfrak p}\simeq\mathbb F_7\).

These are two conjugate residue maps. They provide a genuine arithmetic pair of channels; they are not yet the left/right Q6 channels. Any identification with Q6 must be supplied by a separate map and checked for equivariance.

## 3. The Eisenstein theta lattice

Use the Euclidean embedding \(\mathcal O\subset\mathbb C\simeq\mathbb R^2\). Define
\[
\Theta_{\mathcal O}(t)
=\sum_{\alpha\in\mathcal O}e^{-\pi t|\alpha|^2}
=\sum_{a,b\in\mathbb Z}e^{-\pi t(a^2-ab+b^2)},
\qquad t>0.
\]
Since \(\mathfrak p=\pi\mathcal O\) and \(|\pi|^2=7\),
\[
\boxed{\Theta_{\mathfrak p}(t)=\Theta_{\mathcal O}(7t).}
\]
This identity is exact and follows by the bijection \(x\mapsto\pi x\) from \(\mathcal O\) to \(\mathfrak p\).

The covolume of \(\mathcal O\), for the standard Euclidean metric on \(\mathbb C\), is \(\sqrt3/2\); therefore
\[
\operatorname{covol}(\mathfrak p)=7\sqrt3/2.
\]
Let \(L^*=\{y\in\mathbb R^2:\langle y,x\rangle\in\mathbb Z
\text{ for every }x\in L\}\) be the Euclidean dual lattice. Poisson summation gives
\[
\Theta_L(t)=\frac{1}{t\operatorname{covol}(L)}
\Theta_{L^*}(1/t)
\]
for every full rank lattice \(L\subset\mathbb R^2\). In particular,
\[
\boxed{\Theta_{\mathfrak p}(t)
=\frac{2}{7\sqrt3\,t}\Theta_{\mathfrak p^*}(1/t).}
\]
Do not replace \(\mathfrak p^*\) by \(\mathfrak p\) without proving a self-duality statement with the chosen metric and normalization.

## 4. Ideal Dirichlet series and Dedekind zeta

The field is \(K=\mathbb Q(\omega)=\mathbb Q(\sqrt{-3})\), with ring of integers \(\mathcal O\), discriminant \(-3\), and class number one. Consequently
\[
\zeta_K(s)=\zeta(s)L(s,\chi_{-3}),\qquad \Re(s)>1,
\]
where \(\chi_{-3}\) is the primitive quadratic Dirichlet character modulo 3.

The Dirichlet series over integral ideals divisible by \(\mathfrak p\) is
\[
\sum_{\substack{\mathfrak a\subseteq\mathcal O\\
\mathfrak p\mid\mathfrak a}}N(\mathfrak a)^{-s}
=7^{-s}\zeta_K(s),\qquad \Re(s)>1,
\]
because every such ideal has a unique expression \(\mathfrak a=\mathfrak p\mathfrak b\).
The analogous identity holds for \(\bar{\mathfrak p}\).

This ideal Dirichlet series must not be confused with the theta sum over lattice points: the latter counts elements, while the former counts ideals. Passing between them requires accounting for units and the principal-ideal map.

## 5. The cyclic Fano difference set and the field F_8

The cyclic difference set
\[
D=\{0,1,3\}\subset\mathbb Z/7\mathbb Z
\]
has six nonzero ordered differences, each occurring exactly once. Its seven translates
\[
D+k=\{k,k+1,k+3\}\pmod7,\qquad k=0,\ldots,6,
\]
therefore form the lines of a projective plane of order 2 (the Fano plane).

A precise vector-space realization is obtained in
\(\mathbb F_8=\mathbb F_2[u]/(u^3+u+1)\). The residue class \(g=u\) has order 7, and
\[
1+g+g^3=0.
\]
Label the seven nonzero vectors of \(\mathbb F_2^3\simeq\mathbb F_8\) by
\[
k\longmapsto g^k,\qquad k\in\mathbb Z/7\mathbb Z.
\]
Then each translate \(D+k\) corresponds to the triple
\(\{g^k,g^{k+1},g^{k+3}\}\), whose vector sum is zero. This realizes the cyclic Fano incidence by a Singer cycle.

**Important distinction:** \(\mathbb F_7\) is the residue field of an Eisenstein prime ideal; \(\mathbb F_8\) is the field model for the seven nonzero points of \(PG(2,2)\). The seven labels can be put in bijection, but \(\mathbb F_7\not\cong\mathbb F_8\), and there is no field isomorphism \(\mathbb F_7\cong\mathbb F_2^3\). The cyclic Fano presentation is an incidence construction, not a transfer of field operations from \(\mathbb F_7\).

## 6. The Q6 interface: maps to be specified, not presumed

Write
\[
Q_6=\mathbb F_2^6
=\mathbb F_2^3\oplus\mathbb F_2^3.
\]
The two coordinate blocks are the two trigram channels. A candidate Fano map may be built from a linear syndrome
\[
H: \mathbb F_2^6\to\mathbb F_2^3,
\]
followed by projectivization on the nonzero outputs:
\[
v\longmapsto[H(v)]\in PG(2,2),\qquad H(v)\ne0.
\]
A complete certificate must state the matrix and rank of \(H\), count its zero fibre, identify the fibres of each projective point, and record how the Q6 symmetries act on the quotient. The map is undefined as a projective point when \(H(v)=0\); that fibre must be treated separately.

The residue maps \(\rho_2,\rho_4\), the cyclic Fano labeling, and the syndrome \(H\) are three different maps. A commuting diagram between them is a research target, not an established identity.

## 7. Exact checks and acceptance criteria

A reproducible arithmetic audit should verify:

1. \(\omega^2+\omega+1=0\), \(N(2-\omega)=7\), and \((2-\omega)(2-\bar\omega)=7\).
2. The kernels and surjectivity of \(\rho_2\) and \(\rho_4\).
3. The covolumes and the theta scaling identity \(\Theta_{\mathfrak p}(t)=\Theta_{\mathcal O}(7t)\).
4. The six differences of \(D\) are exactly \(1,2,3,4,5,6\) modulo 7.
5. The seven Fano triples are exactly the translates \(D+k\), with every pair of points on one line.
6. The Singer labeling using \(g^3+g+1=0\) satisfies \(1+g+g^3=0\).
7. Any proposed map to Q6 is explicit, with its kernel, image, fibres, and symmetry equivariance tested.

## 8. Epistemic status

| Statement | Status |
|---|---|
| Splitting \((7)=\mathfrak p\bar{\mathfrak p}\) and ideal norms | PROVED |
| Residue field isomorphisms \(\mathcal O/\mathfrak p\simeq\mathbb F_7\) and conjugate | PROVED |
| Theta scaling \(\Theta_{\mathfrak p}(t)=\Theta_{\mathcal O}(7t)\) | PROVED |
| Poisson transformation with the dual lattice | PROVED (standard Poisson summation) |
| Ideal series over ideals divisible by \(\mathfrak p\) | PROVED |
| Cyclic difference-set presentation of Fano | PROVED |
| A specific intertwiner from the residue maps to Fano/Q6 | OPEN |
| Modular-form level, character, and newform decomposition of the ideal theta series | OPEN in this audit |
| Identification with a Q6 physical spectrum or Minkowski causal structure | OPEN |

## 9. Next research steps

1. Recover and compare the pre-existing T078 theta material before duplicating its conventions.
2. Compute the Fourier expansion of the binary quadratic theta series for \(a^2-ab+b^2\), and identify its precise modular group, weight, level, and character from a theorem or a direct proof.
3. Derive the Mellin transform with all normalization and convergence conditions explicit.
4. Compute the additive and multiplicative character transforms modulo 7, including Gauss and Jacobi sums.
5. Construct a candidate intertwiner to the Fano incidence module and then to the two Q6 trigram blocks; test equivariance rather than assuming it.
6. Keep any Minkowski interpretation downstream of an explicitly defined real embedding and a separately verified Lorentz-invariant quadratic form.

No claim in this document certifies a physical interpretation. The purpose is to isolate the exact arithmetic and theta identities that can serve as inputs to later work.
