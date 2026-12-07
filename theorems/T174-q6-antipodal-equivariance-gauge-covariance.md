# T174 — Q6 antipodal equivariance and discrete gauge covariance

**Status:** propositions P1–P2 are **PROVED / EXACT** (rational/numerical certificates, §5); propositions P3–P4 are **NUMERICALLY VERIFIED** as finite Monte Carlo identities and follow *exactly* from the gauge law once the Wilson action is adopted (T175). No confinement, mass-gap, chiral-symmetry or continuum claim is made. The adjoint-representation caveat of §4 is part of the statement, not an afterthought.

**Scope warning:** this record concerns the finite Q6 two-skeleton at refinement \(n=1\) with structure group \(SU(2)\) on oriented links. It does *not* define a quantum field theory, does not prove the Wilson theory has the claimed symmetries beyond the displayed identities, and does not identify the \(\mathbb Z_2\) grading with a physical chiral symmetry.

## 1. The three distinct objects (kept separate by design)

\[
\underbrace{P_v}_{\text{vertex antipode}},\qquad
\underbrace{\Gamma_v=SZ^{\otimes6}}_{\text{Hamming-parity mirror}},\qquad
\underbrace{\Theta_6=\Gamma_vP_vK}_{\text{antiunitary}} .
\]

- \(P_v\) acts on vertex functions as \((P_vf)(x)=f(1-x)\) and satisfies \(P_v|_{V_k}=(-1)^k I\).
- \(\Gamma_v=\operatorname{diag}((-1)^{|x|})\) maps \(V_k\to V_{6-k}\): it is the spectral mirror \(k\leftrightarrow6-k\) of the combinatorial Laplacian, **not** a pencil symmetry (its naive edge lift fails \(M_1\)-isometry, T173 §5).
- \(\Theta_6\) is antiunitary with \(\Theta_6^2=+I\); its unitary part is \(M_6=\Gamma_vP_v\) exactly.

Only \(P_v\) has been lifted to the edge complex, and only through the *signed* action \(A_1=-P\). The mirror factor \(\Gamma_v\) has no known edge realization (**OPEN**, T173 §7.2). This separation is essential before introducing Dirac operators or chiral symmetries.

## 2. Proposition P1 — exact intertwining

With \(d_0:\mathbb R^{64}\to\mathbb R^{192}\) the vertex coboundary and \(A_1=-P\) the signed edge antipode ([q6_edge_antipode.py](../scripts/q6_edge_antipode.py)),

\[
\boxed{d_0\,P_v \;=\; A_1\,d_0}
\]

holds with floating-point residual \(0.0\), certified by [audit_q6_antipodal_intertwining.py](../scripts/audit_q6_antipodal_intertwining.py). The bit-complement is order-reversing on canonical edge tuples, which is the origin of the overall sign: the cochain action is \(A_1=-P\), not \(P\).

## 3. Proposition P2 — grading transport

For every \(k=1,\dots,6\):
\[
P_v|_{V_k}=(-1)^k I
\;\Longrightarrow\;
A_1\big|_{E_{\mu(k)}}=(-1)^k I ,
\]
where \(E_{\mu(k)}\) is the edge eigenspace at \(\mu(k)=l_0(k)/m_0(k)\) of T173. The vertex side is exact (\(\chi_T(1-x)=(-1)^{|T|}\chi_T(x)\)); the edge-side uniformity on each *full* eigenspace is numerically verified cluster-by-cluster (traces \(\pm\dim\) to \(10^{-13}\)); promotion to an exact certificate is an open obligation (T173 §7.4).

## 4. Propositions P3–P4 — central \(SU(2)\) gauge covariance

**Link variables.** Orient every edge canonically \(a\to b\), \(a<b\), and assign \(U_e\in SU(2)\). The vertex gauge element
\[
g(x)=s(x)I,\qquad s(x)=(-1)^{|x|}\in\{\pm1\},
\]
is a legitimate \(SU(2)\)-valued gauge transformation because \(-I\in SU(2)\) (\(\det(-I)=+1\) in dimension two): it is the nontrivial **central** element.

**P3 (link factor).** Since Q6 is bipartite, adjacent vertices have opposite parity, hence
\[
U_{xy}\longmapsto g(x)U_{xy}g(y)^{-1}=s(x)s(y)\,U_{xy}=-U_{xy}
\qquad\text{for every edge.}
\]
Certified exactly: \(s(x)s(y)=-1\) on all \(192\) edges, and the factor \(\sigma_e=s(x)s(y)\) coincides numerically with the signed-antipode cochain sign of P1.

**P4 (plaquette invariance).** On each square face \(f=(p_{00},p_{10},p_{11},p_{01})\), traversed cyclically,
\[
U_f=U_{12}U_{23}U_{34}U_{41}
\;\longmapsto\;
\Bigl(\prod_{e\in\partial f}\sigma_e\Bigr)U_f=(+1)\,U_f=U_f ,
\]
because each of the four links contributes \(-1\) and the factors are central. Consequently the Wilson action
\[
S_W[U]=\sum_{f}\Bigl(1-\tfrac12\operatorname{Re}\operatorname{Tr}U_f\Bigr)
\]
is invariant. Verified by Monte Carlo on \(256\) Haar-random configurations ([audit_q6_antipodal_gauge_covariance.py](../scripts/audit_q6_antipodal_gauge_covariance.py)): maximum plaquette-holonomy difference \(0.0\), maximum action difference \(0.0\); regression tests in [test_q6_antipodal_gauge_covariance.py](../tests/test_q6_antipodal_gauge_covariance.py).

**Cocycle reading.** The link factor \(\sigma_e=-1\) is the coboundary \(\delta s\) of the vertex \(\mathbb Z_2\)-cochain \(s\); being a coboundary it is automatically closed, \(\prod_{e\in\partial f}\sigma_e=+1\) on every face — the same mechanism as \(D_1D_0=0\) underlying Kirchhoff conservation.

## 5. What this does *not* say

- \(U\mapsto -U\) is a **central** gauge transformation, not a chiral symmetry: it acts identically on all link variables and does not distinguish left from right movers.
- The **adjoint representation** of \(SU(2)\) is blind to the center: \(\operatorname{Ad}(-I)=+I\), so adjoint fields (e.g. a naive lattice gauge potential) carry no trace of this grading. Any physical use must couple to the fundamental representation or to the cochain sector structure.
- Invariance of \(S_W\) under a *single* central gauge element is automatic for any bipartite lattice; the nontrivial content certified here is the **exact coincidence** of the gauge factor \(\sigma_e\) with the antipodal cochain sign \(A_1\), tying the gauge covariance to the spectral grading of T173.
- Confinement requires an area law in a family of refined complexes and a positive mass gap in the continuum limit; neither is addressed.

## 6. Reproduction

| artifact | role |
|---|---|
| [scripts/audit_q6_antipodal_intertwining.py](../scripts/audit_q6_antipodal_intertwining.py) | P1–P2 certificates |
| [scripts/audit_q6_antipodal_gauge_covariance.py](../scripts/audit_q6_antipodal_gauge_covariance.py) | P3–P4 exact checks + Haar Monte Carlo |
| [scripts/q6_edge_antipode.py](../scripts/q6_edge_antipode.py) | signed-antipode helper |
| [tests/test_q6_antipodal_gauge_covariance.py](../tests/test_q6_antipodal_gauge_covariance.py) | 3 regression tests |
| [tests/test_q6_spectral_sectors.py](../tests/test_q6_spectral_sectors.py) | T173 certificates (dependency) |

## 7. Open obligations

1. Define the sector decomposition of gauge-invariant observables (Wilson loops, Polyakov-type lines on the refinement family) under the central \(\mathbb Z_2\): which operators are even/odd, and does the grading survive refinement \(n>1\)?
2. Determine whether the cochain grading \((-1)^k\) induces a *non-central* symmetry of the gauge sector (it currently acts only on the sign factor).
3. T175: Wilson action, partition function, loop operators, and correlator conventions — see [T175](T175-q6-wilson-action-antipodal-gauge-sectors.md).
4. Any fermionic/Dirac lift must specify how \(\Gamma_v\) (the mirror, not yet realized on edges) acts; do not identify \(\Theta_6\) with \(A_1\).
