# Q6–D5–D4–Liouville bridge: exact structure and remaining obstruction

**Date:** 2026-12-04  
**Status:** synthesis of existing exact results; no new physical derivation is claimed.  
**Purpose:** put the Q6 graph action, the two distinct five-mode sectors, the D4 representation, the Liouville–Bergman chart, and the proposed discrete Liouvillian scalar law into one falsifiable chain.

## 0. Executive result

The repository already contains several exact pieces:

1. A faithful (W(D_5)) action of order (1920) on the Q6 graph, fixing coordinate six.
2. A rank-five rational coexact eigenspace (E_5) of the original Q6 edge Hodge operator, at eigenvalue (12).
3. A D4-invariant M3 orbit graph on the same 64 vertices, with an exact five-dimensional vertex-Laplacian eigenspace (mathcal E_4) at eigenvalue (4).
4. An explicit orthogonal D4 representation on (mathcal E_4), which gives a valid D4-invariant five-mode Liouville–Bergman chart.
5. The exact chart density (dV_B=N(z)^{-5}dmu_L).

There is also a proved obstruction: the original (E_5) and the orbit-graph (mathcal E_4) are not equivalent D4 modules under the specified M3 action. In particular, no invertible five-dimensional intertwiner can identify them.

**Therefore the bridge exists in two exact branches, but the identification joining them is not established.** The next valid step is to finish the full D4-orbit edge Hodge complex and compare its coexact modules, not to assert an intertwiner between the two already-known sectors.

The volume factor (1920=|W(D_5)|) is exact arithmetic, but it does not yet prove that a Weyl quotient produces the Wyler volume or the electromagnetic coupling.

## 1. Q6 and the D5 Weyl action

Use the sign encoding ({0,1}^6\simeq\{-1,+1}^6). The cubical graph has
[
|V|=64,qquad |E|=192,qquad |F_2|=240.
]

On the first five coordinates take the simple roots
[
\alpha_1=e_1-e_2,\quad \alpha_2=e_2-e_3,\quad
\alpha_3=e_3-e_4,\quad \alpha_4=e_4-e_5,\quad
\alpha_5=e_4+e_5.
]
The corresponding reflections generate
[
W(D_5)\cong (\mathbb Z_2)^4\rtimes S_5,
\qquad |W(D_5)|=2^4 5!=1920.
]
Embed each reflection as (s_i\oplus[1]) on six coordinates. The exact audit
`scripts/audit_wyler_d5_q6_embedding.py` verifies the Coxeter relations, enumerates 1920 distinct matrices, and checks preservation of Q6 vertices and edges.

This is an exact finite graph action. It is not, by itself, an action on a complex bounded domain, nor a proof that a quotient volume is divided by 1920.

## 2. The original Q6 five-mode edge sector

Let (D_0,D_1) be the Q6 incidence matrices and
[
H_1=D_1^TD_1.
]
The repository's selected rational five-dimensional mode space is
[
E_5=\ker_{\mathbb Q}(H_1-12I),\qquad \dim E_5=5.
]
With the integral fundamental-cycle matrix (C\in\mathbb Z^{129\times192}) and a basis (V\in\mathbb Q^{192\times5}), the mode map is
[
\Pi_5(c)=cCV.
]
The exact audit establishes rank five, a saturated integer kernel of rank 124, and a torsion-free quotient. The pointwise Wilson weight does not descend to this quotient; the positive effective weight requires the complete fibre sum
[
W_{\rm eff}([c])=
\sum_{k\in K_{\mathbb Z}}
\prod_{e=1}^{192}
\frac{I_{|((c+k)C)_e|}(\beta_t)}{I_0(\beta_t)}.
]
No Wilson-to-Bergman limit follows from the integer quotient alone.

## 3. The independent D4 orbit-graph five-mode sector

The M3 orbit graph uses the eight directions
[
\mathscr D=\{e_1,e_2,e_3,e_4,e_5,e_6,e_1+e_3,e_2+e_3\}
\subset\mathbb F_2^6.
]
For its Cayley-graph Laplacian,
[
(\Delta f)(v)=\sum_{d\in\mathscr D}(f(v)-f(v+d)),
]
the Walsh characters (\chi_k(v)=(-1)^{k\cdot v}) satisfy
[
\Delta\chi_k=2m(k)\chi_k,
\quad
m(k)=\sum_{d\in\mathscr D}(k\cdot d\bmod2).
]
Exactly five characters have (m(k)=2), giving
[
\mathcal E_4=\ker(\Delta-4I),\qquad\dim\mathcal E_4=5.
]
In the ordered character basis ((D,E,A,B,C)), the two M3 generators act by
[
\rho(R)=
\begin{pmatrix}
0&1&0&0&0\\-1&0&0&0&0\\0&0&1&0&0\\0&0&0&1&0\\0&0&0&0&-1
\end{pmatrix},
\quad
\rho(S)=
\operatorname{diag}(-1,1,1,1,-1).
]
They satisfy
[
\rho(R)^4=\rho(S)^2=I,\qquad
\rho(S)\rho(R)\rho(S)=\rho(R)^{-1},
]
and are orthogonal. Thus this is a genuine D4 representation on a five-dimensional real mode space.

## 4. The exact obstruction: the two five-mode spaces are not interchangeable

On the original Q6 coexact five-mode sector, the common generator (S) acts as
[
\rho_{\rm old}(S)=-I_5.
]
On the M3 orbit-graph five-character sector,
[
\rho_{\rm orbit}(S)=\operatorname{diag}(-1,1,1,1,-1).
]
If an intertwiner (T) existed, it would obey
[
T(-I_5)=\rho_{\rm orbit}(S)T,
\quad
(\rho_{\rm orbit}(S)+I_5)T=0.
]
The matrix on the left has rank 3 and kernel dimension 2, so
[
\operatorname{rank}T\le2.
]
No invertible five-dimensional intertwiner exists. The independent edge-transport audit also finds that the M3 rotation sends part of the old sector outside the original 192-edge subspace.

This is a no-go for the *natural identification* of these two specified modules. It does not invalidate either construction separately and does not exclude a different quotient, induced module, or bundle map.

## 5. Liouville–Bergman law on the five-mode chart

For an isotropic five-mode Hamiltonian
[
H_5(q,\pi)=\frac{\|\pi\|^2}{2\beta_{\rm eff}}
+\frac{\beta_{\rm eff}\lambda_{\rm eff}}2\|q\|^2,
\qquad \Omega=\sqrt{\lambda_{\rm eff}},
]
define
[
z_j=\frac{\sqrt{\beta_{\rm eff}\Omega}\,q_j
+i\pi_j/\sqrt{\beta_{\rm eff}\Omega}}{\sqrt{20}},
\qquad j=1,\ldots,5.
]
Then the chart Jacobian gives
[
d\mu_L=\prod_{j=1}^5dq_j\,d\pi_j=20^5d^{10}z.
]
On the type-IV domain
[
D_5=\{z:N(z)>0,\ |z^Tz|<1\},
\qquad
N(z)=1-2z^\dagger z+|z^Tz|^2,
]
the repository's Bergman density in this chart is
[
\boxed{dV_B=N(z)^{-5}d\mu_L.}
]

The exponent five is the genus in this realization. The canonical Liouville measure and the Bergman density are distinct measures; the displayed formula is their explicit density relation in the declared chart.

For every real orthogonal five-dimensional matrix (U), acting diagonally by ((q,\pi)\mapsto(Uq,U\pi)) and (z\mapsto Uz), one has
[
U^*\omega=\omega,\quad U^*d\mu_L=d\mu_L,\quad N(Uz)=N(z).
]
Consequently (U^*dV_B=dV_B). Applying this to the explicit ρ(R), ρ(S) above proves D4 invariance of the *orbit-graph five-mode chart*.

This is not yet a proof that the original Q6 coexact sector carries this D4 action, because Section 4 rules out that direct identification.

## 6. The project's Bergman–Liouville law (the central bridge)

The law referred to in this programme is not merely the classical statement that Hamiltonian flow preserves phase-space volume. It is the explicit **Bergman–Liouville pullback law** established in the Q6–D5 work (T002 and the earlier Q6–D5 chart record):

[
H_5(q,\pi)=\frac12\left(\beta\lambda\,q^Tq+
\beta^{-1}\pi^T\pi\right),\qquad
\omega_0=\sum_{j=1}^5dq_j\wedge d\pi_j,
\qquad
d\mu_L=\frac{\omega_0^5}{5!}.
]
Put (\Omega=\sqrt{\beta\lambda}) and define the normalized complex chart
[
\Phi(q,\pi)=z,qquad
z_j=\frac{\sqrt{\Omega}\,q_j+
i\pi_j/\sqrt{\Omega}}{\sqrt{20}},
\quad j=1,\ldots,5.
]
The real Jacobian of this symplectic scaling is
[
d\mu_L=20^5\,d^{10}z.
]
For
[
N(z)=1-2z^\dagger z+|z^Tz|^2,
\qquad
g_{i\bar j}=-5\,\partial_i\partial_{\bar j}\log N,
]
the exact determinant identity is
[
\det(g_{i\bar j})=10^5N(z)^{-5}.
]
With the declared Kähler/Riemannian volume convention this gives
[
\boxed{\Phi^*(dV_{B,D_5})
=N(\Phi(q,\pi))^{-5}\,d\mu_L.}
]
This is the project's **Bergman–Liouville law**: it explicitly relates the canonical five-pair Liouville volume to the D5 Bergman volume through the nonconstant generic-norm density (N^{-5}). The exponent, determinant, and chart Jacobian are all explicit; this is substantially more informative than citing Liouville's theorem alone.

For the isotropic oscillator generated by (H_5), the normalized complex flow is
[
z(t)=e^{-i\Omega t}z(0).
]
Since both (z^\dagger z) and (|z^Tz|^2) are invariant under a common phase rotation, (N(z(t))=N(z(0))). Together with Hamiltonian Liouville preservation, this proves preservation of the full density (N^{-5}d\mu_L) for this isotropic flow. It must not be generalized to arbitrary anisotropic Hamiltonians or to a PSU evolution not yet identified with this Hamiltonian flow.

Three results must remain logically distinct:

1. **T001, classical Liouville theorem:** Hamiltonian flow preserves (\omega_0^5/5!).
2. **T002, the project's Bergman–Liouville law:** the D5 metric determinant and chart Jacobian give (\Phi^*dV_{B,D_5}=N(\Phi)^{-5}d\mu_L).
3. **T010/T011, para-Kähler extension:** the same volume-preservation theorem follows conditionally from para-Kähler data; the PSU–Anti-Twin realization still requires its hypotheses to be checked.

The law is an established geometric identity in the declared five-mode chart. The remaining Q6 problem is not to rediscover this density, but to derive the *correct five-mode representation and chart from the Q6/D4 construction* and then determine whether the Wilson fibre marginal converges to it. T004 supplies a geometric Riemann-sum theorem; T008 supplies a quantitative sufficient criterion; neither proves that the actual Wilson weights satisfy that criterion.


## 7. Corrected D5 / type-IV statement

The identity
[
|W(D_5)|=1920=2^4 5!
]
is exact. The quoted Wyler factor (\pi^5/(2^4 5!)) is also recorded in the literature. But three separate claims must not be conflated:

- the Euclidean volume convention used in the Wyler expression;
- the invariant Bergman volume of a specified bounded symmetric domain;
- a quotient/fundamental-chamber factor from a (W(D_5)) action.

The prior PR #779 discussion incorrectly identified the type-IV domain's automorphism group with (SO^*(10)). That identification must not be retained: for the type-IV domain of complex dimension five the connected conformal automorphism group is associated with (SO_0(2,5)); its complexified Lie algebra is of type (B_3), not (D_5). Thus the equality (1920=|W(D_5)|) is not explained by saying that (W(D_5)) is the Weyl group of this type-IV domain. A separate Q6-derived action and quotient theorem would be needed.

Also, the normalization (dV_B=N^{-5}d\mu_L) is a density relation in the declared chart; it does not by itself establish the numerical total volume (\pi^5/1920) in Wyler's convention. The measure, domain, scale, and boundary normalization must be fixed from the original construction.

## 8. What is required to close the bridge

### 8.1 Discrete geometry / D4

Run and certify the already-written full orbit-edge audit:
[
E_{\rm orb}=\{\{g(u),g(v)\}:\{u,v\}\in E(Q_6),\ g\in D_4\},
\qquad |E_{\rm orb}|=256.
]
Retain distinct labelled square cycles even when they have the same four vertices. Build integer boundary maps (B_1,B_2), verify (B_1B_2=0), and compute
[
H_1^{\rm orb}=B_1^TB_1+B_2B_2^T,
\qquad
H_{1,co}^{\rm orb}=B_2B_2^T.
]
Then compute the D4 character on each exact eigenspace. Do not pre-assume that a five-dimensional coexact eigenspace exists.

### 8.2 D5 / complex domain

Specify a map from a Q6-derived object to the five-complex-dimensional domain, prove equivariance for the actual group action, and calculate the pushforward/pullback measure. If a quotient factor (1920) is claimed, prove generic freeness or include stabilizer corrections and equal-measure chamber decomposition.

### 8.3 Electromagnetic coupling

A geometric density does not automatically normalize the QED kinetic term. The required derivation must start from a gauge-invariant action and produce
[
S_{\rm eff}[A]\supset
-\frac{1}{4g_{\rm eff}^2}
\int F_{\mu\nu}F^{\mu\nu}\sqrt{-g}\,d^4x.
]
The coefficient (g_{\rm eff}^{-2}) must emerge from the same Q6-derived operator/measure, with no insertion of the target α. One must then specify the renormalization scale and scheme before comparing (\alpha=g_{\rm eff}^2/(4\pi)) with experiment.

The proposed formal route is therefore
[
Q_6\xrightarrow{\text{equivariant chain complex}}
\mathcal E_5
\xrightarrow{\text{complex/symplectic chart}}
(D_5,\omega,N)
\xrightarrow{\text{gauge action}}
g_{\rm eff}^{-2}
\xrightarrow{\text{renormalization}}
\alpha(\mu).
]
Every arrow is a separate theorem obligation. The current repository proves only selected finite and chart-level pieces.

## 9. Epistemic ledger

| Claim | Status |
|---|---|
| Q6 counts and cubical incidence data | Exact finite combinatorics |
| Faithful (W(D_5)) action on Q6 graph, order 1920 | EXACT_CERTIFICATE |
| Original Q6 coexact five-mode sector (E_5), eigenvalue 12 | Exact repository result |
| M3 orbit-graph five-mode sector ε(_4), eigenvalue 4 | Exact finite Fourier calculation |
| Explicit D4 representation on ε(_4) | Exact |
| No invertible intertwiner between the specified old and orbit sectors | Exact no-go |
| D4-invariant Liouville–Bergman chart on ε(_4) | Exact conditional on the declared chart; representation itself explicit |
| (dV_B=N^{-5}d\mu_L) | Exact chart density relation |
| Discrete scalar law (f(x)=1/2+x/120+x^2/240) as a consequence of Q6/D5/D4 | Candidate; source theorem/domain/operator identification still required |
| (\pi^5/1920) as the relevant Wyler volume in the required convention | Requires primary-source/normalization audit |
| (W(D_5)) quotient explains the volume denominator | Open |
| Q6-derived volume fixes the Maxwell kinetic coefficient | Open |
| Derivation of physical running α | Open |

## 10. Reproduction entry points

Existing source records:
- `docs/Q6_D5_D4_LIOUVILLE_BRIDGE.md`
- `theorems/T001-liouville-theorem.md`
- `theorems/T010-para-kahler-liouville-psu.md`
- `theorems/T011-para-kahler-liouville-psu.md`
- `research/WYLER_D5_WEYL_VOLUME_Q6_AUDIT_2026-12-03.md`
- `collaborations/pellis/05_q6_green_kubo_liouville_golden_synthesis.md`

Existing audits:
- `scripts/audit_wyler_d5_q6_embedding.py`
- `audits/audit_q6_d5_m3_d4_intertwiner_obstruction.py`
- `audits/audit_m3_d4_orbit_edge_hodge.py` (execution status must be checked; this document does not claim it passed).

The present note is a synthesis and correction of status, not a new proof of the open continuum, Bergman-volume, or QED-coupling arrows.
