# PSU–Q6–Fuller multifractal reconstruction

**Date:** 2026-11-28  
**Status:** explicit finite-level reconstruction + symbolic graph-directed multifractal candidate  
**Target:** `fabianleonaressi95/theorem`, branch `rgs-q6-antitwin-spacetime-bridge`  
**Reproducibility:** `scripts/psu_q6_fuller_multifractal.py`

## 1. Scope and provenance

This note reconstructs an explicit realization of the previously discussed 8-by-8 base/fibre model. It is not recovery of the original historical coordinate file: the exact old vectors and old representation matrices were not available in the retrieved record. The formulas below are therefore a **new explicit reconstruction**, constrained to reproduce the recorded structural data: 64 states, Q6 adjacency, 13 distinct edge lengths, and the two covariance normalizations.

The construction has four layers: (i) a finite vector-valued Q6 carrier; (ii) the Fuller cuboctahedral/Vector-Equilibrium direction frame; (iii) a Markov measure and scale cocycle on the infinite path space of Q6; (iv) independent discrete connection and torsion observables.

A Euclidean graph-directed embedding, a four-dimensional Lorentzian cell complex, and a continuum gravitational limit are **not** claimed.

## 2. Base/fibre carrier and explicit golden-coordinate reconstruction

Let
\[
\mathcal B=\mathbb Z_2^3,\qquad \mathcal F=\mathbb Z_2^3,\qquad
\mathcal V=\mathcal B\times\mathcal F.
\]
Write \(b=(b_1,b_2,b_3)\) and \(s=(s_1,s_2,s_3)\), with entries in \(\{0,1\}\). Thus \(|\mathcal V|=64\).

Set
\[
\phi=\frac{1+\sqrt5}{2},\qquad \phi^2=\phi+1,
\]
and define
\[
A=\begin{pmatrix}
-\phi^{-1}&\phi^{-1}&\phi^2\\
-\phi^2&\phi^{-1}&-\phi^{-1}\\
\phi^2&\phi^{-1}&\phi^{-1}
\end{pmatrix},\qquad
t=\begin{pmatrix}1\\-1\\-\phi\end{pmatrix},
\]
\[
\Gamma=\operatorname{diag}(\gamma,\gamma,\delta),\quad
\gamma=\sqrt{\frac{5}{16+8\phi}},\quad
\delta=\sqrt{\frac58}.
\]
For \(b\in\mathbb Z_2^3\), interpreted as its 0/1 column vector, set
\[
p_b=\Gamma(t+Ab).
\]
The fibre representation is
\[
\rho(s)=\operatorname{diag}((-1)^{s_1},(-1)^{s_2},(-1)^{s_3}),
\]
and the 64-vector map is
\[
\Phi(b,s)=\rho(s)p_b=(2s-\mathbf1)\odot p_b.
\]

The eight \(p_b\) vectors, rounded to six decimals, are:

| \(b\) | \(p_{b,1}\) | \(p_{b,2}\) | \(p_{b,3}\) |
|---|---:|---:|---:|
| 000 | 0.415627 | -0.415627 | -1.279168 |
| 001 | 1.503752 | -0.672499 | -0.790569 |
| 010 | 0.672499 | -0.158755 | -0.790569 |
| 011 | 1.760624 | -0.415627 | -0.301971 |
| 100 | 0.158755 | -1.503752 | 0.790569 |
| 101 | 1.246881 | -1.760624 | 1.279168 |
| 110 | 0.415627 | -1.246881 | 1.279168 |
| 111 | 1.503752 | -1.503752 | 1.767767 |

All components are nonzero. The eight absolute profiles \(|p_b|\) are distinct, so the 8 sign choices in each fibre give 64 distinct vectors.

The Anti-Twin involution is
\[
\mathfrak A(b,s)=(b,s\oplus111),
\]
and obeys
\[
\Phi(\mathfrak A(b,s))=-\Phi(b,s),\qquad \mathfrak A^2=1.
\]
Thus the 64 states split into 32 antipodal pairs.

## 3. Exact covariance identities

Averaging over the eight fibre signs kills all off-diagonal coordinate moments:
\[
\frac18\sum_{s\in\mathbb Z_2^3}
\rho(s)p_bp_b^T\rho(s)^T
=\operatorname{diag}(p_{b,1}^2,p_{b,2}^2,p_{b,3}^2).
\]
For the above eight base vectors, direct substitution gives
\[
\frac18\sum_b\operatorname{diag}(p_{b,1}^2,p_{b,2}^2,p_{b,3}^2)
=\frac54 I_3.
\]
Consequently,
\[
C_{\rm RGS}:=\frac1{64}\sum_{b,s}\Phi(b,s)\Phi(b,s)^T
=\frac54I_3.
\]
With the recorded Q6 normalization \(X_{\rm Q6}=\Phi/\sqrt5\),
\[
C_{\rm Q6}=\frac1{64}\sum_{b,s}X_{\rm Q6}(b,s)X_{\rm Q6}(b,s)^T
=\frac14I_3.
\]
The companion script checks these identities to \(10^{-12}\).

## 4. Q6 adjacency and the 13 edge lengths

The carrier graph is the six-dimensional hypercube \(Q_6=Q_3\Box Q_3\), where the first three bits are \(b\) and the last three are \(s\). Hence
\[
|V|=64,\qquad |E|=\frac{64\cdot6}{2}=192,\qquad \deg(v)=6.
\]
The number of elementary square 2-faces is
\[
F_2=\binom62 2^{6-2}=240.
\]
For the graph as a one-dimensional CW complex,
\[
\beta_1=E-V+1=129.
\]
This is the graph cycle rank; it does not assert that the square-filled complex has the same homology or is a 4-manifold.

For a base-bit flip in direction \(j\),
\[
L^B_j=\|\Gamma A e_j\|,\qquad j=1,2,3.
\]
For a fibre-bit flip at base vertex \(b\),
\[
L^F_{b,j}=2|p_{b,j}|.
\]
The reconstruction gives the following 13 distinct dimensionless lengths (six decimals):

- base: \(0.608847,\ 1.220135,\ 2.352406\);
- fibre: \(0.317511,\ 0.603941,\ 0.831254,\ 1.344997,\ 1.581139,\ 2.493762,\ 2.558336,\ 3.007505,\ 3.521248,\ 3.535534\).

The script recomputes these from the defining formulas and asserts that there are exactly 3 base and 10 fibre values. They are dimensionless in the chosen coordinate normalization, not a calibrated physical PSU length spectrum.

## 5. Fuller Vector Equilibrium frame

The six unoriented edge axes of the cuboctahedral Vector Equilibrium can be represented by
\[
\begin{aligned}
m_1&=(1,1,0)/\sqrt2,&m_2&=(1,-1,0)/\sqrt2,\\
m_3&=(1,0,1)/\sqrt2,&m_4&=(1,0,-1)/\sqrt2,\\
m_5&=(0,1,1)/\sqrt2,&m_6&=(0,1,-1)/\sqrt2.
\end{aligned}
\]
They satisfy the tight-frame identity
\[
\sum_{a=1}^6m_am_a^T=2I_3.
\]
This is the six-axis cuboctahedral frame, not the separate six golden axes sometimes used in icosahedral projections. The two constructions must not be conflated.

For a local weighted frame operator
\[
G_v=\sum_{e\in\operatorname{Out}(v)}
c_e\,m_{\sigma(e)}m_{\sigma(e)}^T,
\]
isotropy \(G_v=\lambda_v I_3\) is a condition to test after assigning the six outgoing Q6 edges to the six Fuller axes and inserting the geometric weights. The unweighted tight-frame identity alone does not prove weighted local isotropy.

## 6. Infinite path space, scales, and Markov measure

Let \(\Sigma\) be the space of all infinite admissible directed paths in the Q6 graph. Every vertex has six outgoing transitions. For an edge \(e:v\to w\), let \(L_e\) be its length from Section 4. Choose the explicit conductance rule
\[
c_e=L_e^{-1},\qquad
P(e\mid v)=\frac{c_e}{\sum_{f\in\operatorname{Out}(v)}c_f}.
\]
This is a reconstruction choice, not a recovered historical weight matrix. It gives a positive row-stochastic transition kernel.

Choose the dimensionless parent diameter \(L_*=4\) and define
\[
r_e=\frac{L_e}{L_*}.
\]
All 13 ratios satisfy \(0<r_e<1\). For a finite path \(w=e_1\cdots e_n\), define its cylinder mass and scale by
\[
\mu([w])=\prod_{k=1}^nP(e_k\mid v_{k-1}),\qquad
r_w=\prod_{k=1}^nr_{e_k}.
\]
The consistent cylinder probabilities define a Markov probability measure on \(\Sigma\). Since the graph is finite and all edge ratios are bounded above by a number strictly below 1, cylinder scales tend to zero uniformly with path length.

**Important distinction:** this constructs a symbolic graph-directed measure and scale cocycle on \(\Sigma\). It does not yet construct a compact subset of \(\mathbb R^3\) or \(\mathbb R^4\). For that one must specify actual contraction maps (including rotations/translations), prove compatibility at shared vertices, and establish an appropriate separation or overlap theory. The symbolic path space is uncountable; this does not mean that a finite graph has acquired infinitely many independent local coordinates.

## 7. Transfer matrix and pressure

For \(q,\tau\in\mathbb R\), define the \(64\times64\) nonnegative matrix
\[
M(q,\tau)_{vw}=
\begin{cases}
P(v\to w)^q r_{vw}^{-\tau},&v\to w\text{ is an edge},\\
0,&\text{otherwise}.
\end{cases}
\]
If there are parallel edges, their contributions are summed; in this Q6 carrier the six neighbours are distinct. Define
\[
\mathcal P(q,\tau)=\log\rho(M(q,\tau)).
\]
The pressure root is determined by
\[
\rho(M(q,\tau(q)))=1.
\]
At \(q=1\), \(M(1,0)\) is the row-stochastic transition matrix, so \(\tau(1)=0\).

The accompanying SciPy audit computes the Perron spectral radius and the root \(\tau(q)\) by bracketing and Brent's method. For the stated conductance and scale choices, the computed values are:

| \(q\) | \(\tau(q)\) |
|---:|---:|
| -1.0 | -23.969042185623 |
| 0.0 | -5.144288764450 |
| 0.5 | -0.854726584552 |
| 1.0 | 0.000000000000 |
| 1.5 | 0.376094720609 |
| 2.0 | 0.592198013885 |
| 3.0 | 0.937961263331 |

The generalized dimensions, under this pressure convention, are
\[
D_q=\frac{\tau(q)}{q-1}\quad(q\ne1),\qquad D_1=\tau'(1).
\]
The Legendre candidate is
\[
f(\alpha)=\inf_q(q\alpha-\tau(q)).
\]

The nonlinearity of the displayed \(\tau(q)\) is evidence for a nontrivial multifractal spectrum in this particular Markov-scale model. A full spectrum still requires controlled differentiation/Legendre evaluation and, for a Euclidean Hausdorff-spectrum interpretation, the geometric coding/separation hypotheses. The pressure formalism is established; identification with the physical PSU spectrum remains a model claim to test.

## 8. Metric transport, independent connection, and torsion observable

For \(v=(b,s)\), put
\[
D_v=\operatorname{diag}(\Phi(b,s)),\qquad h_v=D_v^TD_v.
\]
All diagonal entries are nonzero. The reference transport
\[
U_{w\leftarrow v}=D_w^{-1}D_v
\]
obeys
\[
U_{w\leftarrow v}^T h_w U_{w\leftarrow v}=h_v.
\]
It is a pure-gauge, path-telescoping reference transport and has trivial holonomy around every closed path. It is not the independent Cartan connection and does not produce torsion.

For a separate rotational connection ansatz, assign each directed edge an axis \(m_{\sigma(e)}\) and set
\[
\Omega_e=\exp\!\left(\kappa\log(r_e)[m_{\sigma(e)}]_\times\right),
\qquad \Omega_{\bar e}=\Omega_e^{-1},
\]
where \([m]_\times x=m\times x\). For a square with successive directions \(i,j\), the face holonomy is
\[
W_{ij}=\Omega_i\Omega_j\Omega_i^{-1}\Omega_j^{-1}.
\]
For small angles \(\theta_i=\kappa\log r_i\),
\[
W_{ij}=I+\theta_i\theta_j[[m_i]_\times,[m_j]_\times]+O(\|\theta\|^3).
\]
Nonparallel Fuller axes make a nontrivial commutator possible; nonzero curvature must still be checked for the actual edge assignment and face.

A discrete torsion observable must be defined using the coframe/edge displacement and the independent connection, for example as the covariant closure defect of the two transported edge vectors around an oriented square. It is not identified with the curvature commutator. A full Cartan discretization must specify the coframe variables, orientation, face transport convention, and gauge transformation laws before this expression can be promoted to a theorem.

## 9. Status ledger

| Item | Status |
|---|---|
| Explicit golden-coordinate \(p_b\) reconstruction | Constructed; new reconstruction, not recovered old file |
| 64-state sign-fibre map and Anti-Twin pairing | Algebraically verified |
| Covariance \(5I_3/4\) and normalized \(I_3/4\) | Numerically verified from explicit coordinates |
| Q6 counts \(V=64,E=192,F_2=240\), graph cycle rank 129 | Exact combinatorics |
| 13 distinct edge lengths | Numerically verified from exact formulas |
| Fuller cuboctahedral six-axis tight frame | Exact identity |
| Markov kernel and path-space measure | Defined |
| Transfer matrix and pressure root | Defined; numerical \(\tau(q)\) audit included |
| Nontrivial multifractal spectrum | Candidate supported by pressure data; full \(f(\alpha)\) audit pending |
| Euclidean graph-directed PSU embedding | Open |
| Weighted Fuller isotropy | Open |
| Independent Cartan connection and discrete torsion | Ansatz/observable programme; full gauge-covariant construction open |
| 4D Lorentzian complex, action variation, spin lift, Mosco/continuum limit | Open |

## 10. Reproduction

From the repository root:

```bash
python scripts/psu_q6_fuller_multifractal.py
python scripts/psu_q6_fuller_multifractal.py --spectrum
```

The script asserts the 64 distinct states, 192 undirected Q6 edges, 240 square faces, graph cycle rank 129, both covariance normalizations, the 3+10 split of the 13 edge lengths, and stochastic row sums. It computes the pressure-root table with NumPy/SciPy.

No theorem number is assigned in this note: it is a research construction and computational audit, not a proved theorem.


---

## 11. Resolved symbolic geometry: canonical ultrametric and Hilbert embedding

The symbolic path construction can be completed without pretending that the 64 vertices are a Euclidean fractal. Let \(\Sigma\) be the compact space of infinite directed paths, with the six outgoing choices at each state. For a path \(\omega=(e_1,e_2,\ldots)\), put
\[
R_0(\omega)=1,\qquad R_n(\omega)=\prod_{k=1}^n r_{e_k}.
\]
If two paths have the same initial vertex and share exactly their first \(n\) edges, define
\[
d_\Sigma(\omega,\eta)=R_n.
\]
If their initial vertices differ, set \(d_\Sigma(\omega,\eta)=1\). This is an ultrametric: the common-prefix length of any two of three paths is at least the minimum of the other two common-prefix lengths, and the scale \(R_n\) decreases along every extension. Since
\[
r_{\max}=\frac{3.535534}{4}<1,
\]
the cylinder diameters tend uniformly to zero. Finite branching therefore makes \((\Sigma,d_\Sigma)\) compact.

There is also an explicit isometric embedding into a separable infinite-dimensional Hilbert space. Let \(\mathcal W\) be the countable set of nonempty finite admissible paths and \(\{u_w:w\in\mathcal W\}\) its orthonormal basis in \(\ell^2(\mathcal W)\). For \(\omega\in\Sigma\), write \(\omega|k\) for its length-\(k\) prefix and define
\[
\boxed{
F(\omega)=\sum_{k\ge1}
\sqrt{\frac{R_{k-1}(\omega)^2-R_k(\omega)^2}{2}}\,
u_{\omega|k}.
}
\]
The series converges because its squared coefficients telescope:
\[
\|F(\omega)\|^2
=\frac12\sum_{k\ge1}(R_{k-1}^2-R_k^2)=\frac12.
\]
If two paths share exactly \(n\) edges, their Hilbert coordinates agree through level \(n\) and are orthogonal thereafter. Hence
\[
\|F(\omega)-F(\eta)\|^2
=\sum_{k>n}(R_{k-1}^2-R_k^2)=R_n^2
=d_\Sigma(\omega,\eta)^2.
\]
Thus \(F\) is an exact isometric embedding. The symbolic PSU carrier is therefore a genuine compact metric fractal in \(\ell^2\), not merely a formal list of paths. This does **not** assert an isometric or bi-Lipschitz embedding in physical \(\mathbb R^3\) or Lorentzian \(\mathbb R^{3,1}\).

## 12. Dimension theorem and scale calibration

For the stationary Markov chain, the transition kernel is reversible because the edge conductances are symmetric. Its stationary distribution is explicitly
\[
\pi_v=\frac{C_v}{\sum_u C_u},\qquad
C_v=\sum_{e\in\operatorname{Out}(v)}L_e^{-1}.
\]
Define the entropy rate and scale Lyapunov exponent
\[
h=-\sum_v\pi_v\sum_wP_{vw}\log P_{vw},
\qquad
\chi=-\sum_v\pi_v\sum_wP_{vw}\log r_{vw}.
\]
The finite-state irreducible Markov shift is ergodic (period two prevents mixing but not ergodicity). By the ergodic theorem, for \(\mu\)-almost every path,
\[
-\frac1n\log\mu([\omega|n])\to h,\qquad
-\frac1n\log\operatorname{diam}[\omega|n]\to\chi.
\]
Balls in the ultrametric are cylinders up to the finite set of adjacent scale thresholds, so the measure is exact-dimensional and
\[
\boxed{\dim_H\mu=\dim_{\rm loc}\mu=\frac h\chi.}
\]
For the default \(L_*=4\), the numerical audit gives
\[
h=1.589065043095,\quad
\chi=1.514758440464,\quad
D_1=1.049055084062.
\]
The support dimension is the pressure root
\[
\dim_H\Sigma=D_0=-\tau(0)=5.144288764450.
\]
The pressure function is analytic: the Q6 transition matrix is irreducible, its Perron root is simple even though the graph is periodic, and
\[
\partial_\tau\log\rho(M(q,\tau))
=\mathbb E_{q,\tau}[-\log r_e]>0.
\]
The implicit-function theorem therefore gives a unique analytic root \(\tau(q)\). The numerical parametric spectrum is obtained from
\[
\alpha(q)=\tau'(q),\qquad f(\alpha(q))=q\alpha(q)-\tau(q).
\]
Representative values from centered finite differences (\(\varepsilon=10^{-4}\)) are:

| \(q\) | \(\tau(q)\) | \(\alpha(q)\) | \(f(\alpha(q))\) |
|---:|---:|---:|---:|
| -1 | -23.969042 | 23.969041 | 0.000001 |
| 0 | -5.144289 | 12.436841 | 5.144289 |
| 0.5 | -0.854727 | 2.985054 | 2.347254 |
| 1 | 0 | 1.049055 | 1.049055 |
| 1.5 | 0.376095 | 0.519219 | 0.402733 |
| 2 | 0.592198 | 0.380516 | 0.168834 |
| 3 | 0.937961 | 0.327219 | 0.043696 |

This is the multifractal spectrum of the **symbolic ultrametric Markov measure**. Its interpretation as a Euclidean PSU spectrum still depends on the geometry of a physical coding map.

The default \(L_*=4\) gives \(D_0>4\), so this particular metric cannot be bi-Lipschitz embedded in four-dimensional Euclidean spacetime. This is not a contradiction in the Hilbert-space model; it is a constraint on any proposed physical embedding. The scale can be calibrated, rather than silently ignoring the obstruction. Solving
\[
\rho\!\left(\big[(L_{vw}/L_*)^D\big]_{vw}\right)=1
\]
gives:
- \(D_0=3:\quad L_*=4.666541028241\);
- \(D_0=4:\quad L_*=4.247157782298\).

These are calibration values, not predictions: the physical PSU parent diameter must eventually be fixed independently. The script now supports the options --calibrate-dimension 3 and --calibrate-dimension 4.

## 13. Fuller isotropy: separate transport probability from geometric frame weight

There are six outgoing directions at each Q6 vertex, assigned one-to-one to the six cuboctahedral axes \(m_a\). The Markov conductance remains
\[
c_e=L_e^{-1},
\]
because it determines the nonuniform transition probabilities. It is generally anisotropic when used directly as a frame weight; the maximum relative Frobenius defect from its scalar part over the 64 vertices is \(0.470859300621\).

The geometric frame weight is instead the dimensionless conductance-length product
\[
\widehat c_e:=c_eL_e=1.
\]
Consequently, at every vertex,
\[
G_v^{\rm Fuller}
=\sum_{e\in\operatorname{Out}(v)}
\widehat c_e\,m_{\sigma(e)}m_{\sigma(e)}^T
=\sum_{a=1}^6m_am_a^T
=\boxed{2I_3}.
\]
This resolves local Fuller isotropy exactly while preserving the nonuniform Markov measure. The two weights have different roles and must not be conflated: \(c_e\) controls path probabilities; \(\widehat c_e\) controls the isotropic directional frame.

## 14. Explicit gauge-covariant discrete curvature and torsion on all Q6 squares

The previous ansatz is now fixed with an orientation convention. Let \(\epsilon_e=\pm1\) change sign under edge reversal, let \(a(e)\in\{1,\ldots,6\}\) be the assigned Fuller axis, and set
\[
\Omega_e=\exp\!\left(\kappa\epsilon_e\log(r_e)[m_{a(e)}]_\times\right),
\qquad
\delta_e=\epsilon_eL_e\,m_{a(e)},\qquad \kappa=1.
\]
Then \(\Omega_{\bar e}=\Omega_e^{-1}\) and \(\delta_{\bar e}\) has the reversed orientation.

For an oriented square \(v\to v_i\to v_{ij}\) and \(v\to v_j\to v_{ij}\), define path transports
\[
P_{ij}=\Omega_{v_i v_{ij}}\Omega_{v v_i},\qquad
P_{ji}=\Omega_{v_j v_{ij}}\Omega_{v v_j},
\]
and based holonomy
\[
H_{ij}=P_{ji}^{-1}P_{ij}\in SO(3).
\]
The discrete curvature is \(H_{ij}-I\). Define the coframe closure defect, expressed in the frame at \(v\), by
\[
\boxed{
\mathcal T_{ij}(v)=
\delta_{v v_i}+\Omega_{v v_i}^{-1}\delta_{v_i v_{ij}}
-\delta_{v v_j}-\Omega_{v v_j}^{-1}\delta_{v_j v_{ij}}.
}
\]
Under a local frame change \(g_v\in SO(3)\),
\[
\Omega_{vw}\mapsto g_w\Omega_{vw}g_v^{-1},\qquad
\delta_{vw}\mapsto g_v\delta_{vw},
\]
so \(H_{ij}\mapsto g_vH_{ij}g_v^{-1}\) and
\(\mathcal T_{ij}(v)\mapsto g_v\mathcal T_{ij}(v)\). Thus curvature and torsion are distinct, gauge-covariant observables on the Q6 square complex.

The updated script evaluates each of the 240 square faces once. At \(L_*=4,\kappa=1\), it gives:
- curvature norm: minimum \(0.042936842960\), mean \(1.271928002236\), maximum \(2.755806990523\);
- torsion norm: minimum \(1.189719022194\), mean \(3.074842036111\), maximum \(5.202814451965\).

All 240 faces have nonzero curvature and nonzero torsion for this explicit ansatz. These are verified discrete observables, not yet continuum spacetime curvature/torsion.

## 15. What is now closed and what remains genuinely open

| Problem | Result |
|---|---|
| Infinite symbolic PSU geometry | **Closed:** compact ultrametric path space |
| Explicit Euclidean realization | **Closed in \(\ell^2\):** exact isometric embedding |
| Markov measure and exact information dimension | **Closed:** \(D_1=h/\chi\) |
| Symbolic support dimension | **Closed:** pressure root \(D_0=-\tau(0)\) |
| Multifractal pressure spectrum | **Numerically resolved** on the reported \(q\)-grid; analytic pressure root established |
| Fuller local isotropy | **Closed:** \(G_v^{\rm Fuller}=2I_3\) at all 64 vertices |
| Independent discrete connection | **Closed as an \(SO(3)\) edge connection** with inverse on reversed edges |
| Discrete curvature and torsion | **Closed on the 240 Q6 square faces** with gauge-covariant definitions and numerical audit |
| Physical embedding in \(\mathbb R^3\) or \(\mathbb R^{3,1}\) | **Open:** requires a dimension-compatible coding and overlap/compatibility analysis; default \(L_*=4\) is too high-dimensional for a bi-Lipschitz 4D embedding |
| 4D Lorentzian cell complex and vertex links | **Open:** Q6's square complex is not a 4-manifold |
| Lorentzian coframe, independent spin connection, and action variation | **Open:** requires a 4D oriented cell complex and a nondegenerate tetrad |
| Spin lift / Dirac operator / Mosco convergence | **Open:** requires the preceding geometric and analytic structures |

The symbolic multifractal layer, Hilbert realization, exact dimension formula, Fuller isotropy, and Q6-level Cartan observables are now explicit. The remaining items are not algebraic gaps in this finite graph: they require construction of a genuine four-dimensional spacetime complex and a compatible continuum limit.


## 16. Integration with the repository's existing Q6 audits

A repository audit found that several adjacent pieces were already implemented in the same branch. They are separate realizations and are not to be silently identified with the new \(p_b=\Gamma(t+Ab)\) reconstruction.

The existing CI run 171 on this PR completed successfully for the following pre-existing tests and audits:

1. **Oriented cubical complex.** The full Q6 cubical 6-cube has cell counts
   \[
   (C_0,\ldots,C_6)=(64,192,240,160,60,12,1),
   \]
   satisfies \(\partial_1\partial_2=0\) and \(\partial_2\partial_3=0\) exactly, and has Euler characteristic \(1\). The full cubical complex is contractible. The graph cycle rank \(129\) is a property of the 1-skeleton, not the Betti number of the filled 6-cube. The exact chain audit reports \(\operatorname{rank}B_1=63,\operatorname{rank}B_2=129,\operatorname{rank}B_3=111\); the closed 2-cochain dimension is \(129\) and the harmonic 2-cochain dimension is \(0\).

2. **Spatial Cartan and affine Bianchi.** The archived RGS seed has a gauge-covariant \(SO(3)\) edge connection and developed face-coframe closure observable on all 240 squares. Its affine \(SE(3)\) packaging has exact reverse links. The 160 elementary 3-cubes satisfy the cubical Bianchi consistency identity with maximum rotation residual \(1.75\times10^{-14}\) and translation residual \(2.62\times10^{-14}\); full \(SE(3)\) gauge covariance is at approximately \(10^{-14}\). This is a finite spatial groupoid identity, not a Lorentzian field equation or continuum Cartan limit.

3. **Golden Q6 and spin lifts.** The T129 golden \(3+3\) projection is reproduced from the centred Q6 cube with physical/internal projection residuals \(1.14\times10^{-16}\) and \(3.72\times10^{-16}\). It has 64 distinct projected states, 32 antipodal pairs, and radial shell populations \(12,20,20,12\). The existing edgewise spin lift is \(\operatorname{Spin}(3)=SU(2)\), not \(\operatorname{Spin}^{+}(1,3)\).

4. **Euclidean Clifford/Spin(6).** The existing \(\mathrm{Cl}(6)\) module has complex Dirac dimension \(8\), Weyl dimensions \(4+4\), exact Clifford anticommutator and chirality identities, and a unitary \(\operatorname{Spin}(6)\) plane lift. It does not select a physical time direction or give a Lorentzian spin representation.

5. **Graph Dirac obstruction.** The bare Q6 Clifford graph operator is anti-Hermitian and chiral, but
   \[
   D_{Q6}^2=-\frac32I_{512},\qquad
   \operatorname{spec}(iD_{Q6})=
   \{-\sqrt{3/2},+\sqrt{3/2}\},
   \]
   with multiplicity \(256\) for each sign. The minimum absolute eigenvalue is \(1.22474487139\). This is a rigorous finite obstruction to treating the identity-link operator as a massless Dirac discretization. The gauge-covariant Anti-Twin sheet exchange does not remove this gap.

6. **T161 zonotope.** The golden internal projection is the exact Minkowski sum of six segments. The 20 generator triples are numerically independent (minimum absolute determinant \(0.02078134689\)); the resulting rhombic triacontahedron has \(32\) vertices, \(60\) edges and \(30\) rhombic facets. This is not an IVM/FCC isomorphism and does not establish a Lorentzian continuum limit.

These results strengthen the finite Q6 geometry and spatial Cartan layers. They also sharpen the remaining boundary: the repository currently has exact cubical topology, spatial \(SO(3)/SE(3)\) Cartan transport, \(\operatorname{Spin}(3)\), and Euclidean \(\operatorname{Spin}(6)\), but not a derived \(\operatorname{Spin}^{+}(1,3)\) tetrad geometry or a gapless continuum Dirac operator.

The new multifractal reconstruction is a distinct 8-by-8 vector-fibre realization of the same abstract 64-state Q6 graph. It must not be conflated with the T129 golden cut-and-project coordinates or the archived RGS coframe seed. A future bridge must provide an explicit map and state which structures it preserves.


**CI confirmation:** workflow run 176 completed with conclusion success on the updated PR merge commit. It executed the new NumPy-only multifractal audit with the --spectrum option, together with the existing cubical, Cartan/SE(3), SU(2), Spin(6), Anti-Twin, graph-Dirac and T161 checks. All workflow steps passed. This validates the reproducibility scripts and finite algebraic identities; it does not upgrade the explicitly open continuum/Lorentzian claims to theorems.


## 17. Lorentzian spin-connection closure: T169

The next finite obstruction was addressed by T169. It combines the T163 \(4\times6\) Lorentzian cut-project frame, the T146 spatial \(SU(2)\) link lift (with the T129 bit relabelling), and the \(SL(2,\mathbb C)\) boost representation from T165. The boost rapidity for each of the six Q6 axes is fixed by the internal-time/spatial tilt of that projected edge:
\[
\chi_j=\operatorname{artanh}\!\left(\frac{(\Pi_4)_{0j}}{\|(\Pi_4)_{1:4,j}\|}\right).
\]
The combined link \(A_{gh}=B_jU_{gh}\) is in \(SL(2,\mathbb C)\); reverse links are exact inverses. The induced vector links lie in \(SO^+(1,3)\).

The coframe is the T163 affine edge difference \(X_4(h)-X_4(g)\). Face curvature and the developed coframe closure defect are separately defined and gauge covariant. The six path orderings on each of the 160 Q6 3-cubes give the discrete cubical Bianchi identity.

The audit verifies:
- \(SL(2,\mathbb C)\) determinant residual below \(7\times10^{-16}\);
- Lorentz metric residual below \(3\times10^{-15}\);
- all 240 faces have nonzero curvature and torsion;
- all 160 cubical Bianchi residuals below \(1.3\times10^{-11}\);
- face holonomy and torsion gauge covariance below \(3.4\times10^{-13}\).

The code is in scripts/audit_q6_lorentzian_sl2c_cartan.py, its unit tests in tests/test_q6_lorentzian_sl2c_cartan.py, and its theorem record is T169.

**Integrated CI run 191 passed** on the branch after the NumPy-only import fix. It executed both the new multifractal audit and the T169 Lorentzian SL(2,C) tests and audit, in addition to the pre-existing Q6 cubical, Cartan, Spin(3), Spin(6), Anti-Twin and T161 checks.

T169 closes the finite Lorentzian link-assignment problem on the branched complex. It does not resolve T166: the raw 4-skeleton still has non-manifold vertex links. It also does not derive a gravitational action, solve the axial \(U(1)\) anomaly gate in T148, close the continuum Dirac gap, or prove Mosco/Sakharov convergence.


## 18. T170: a global homological no-go for preserving the raw Q6 4-skeleton

The vertex-link obstruction in T166 is not the only obstruction. T170 computes the integral homology of the truncated cubical 4-skeleton \(K=I^6_{(4)}\) using exact rational boundary ranks:
\[
(C_0,\ldots,C_4)=(64,192,240,160,60),\qquad
(\operatorname{rank}\partial_1,\ldots,\operatorname{rank}\partial_5)
=(63,129,111,49,11).
\]
Since the 5-cells are omitted from \(K\),
\[
\boxed{H_4(K;\mathbb Z)\cong\mathbb Z^{11}},
\qquad
(H_0,\ldots,H_4)=(\mathbb Z,0,0,0,\mathbb Z^{11}).
\]
A connected compact 4-manifold has top integral homology rank at most one: zero with boundary, and either zero or one when closed. Therefore **no connected compact PL 4-manifold can be homotopy equivalent to the unmodified Q6 cubical 4-skeleton**.

This sharpens the design constraint for T164. A successful manifold resolution cannot merely repair the vertex links while preserving the full 4-skeleton homotopy type: it must change the 4D topology and remove/identify the eleven independent top-dimensional homology classes. T167's handlebody avoids the obstruction precisely because it retains only the Q6 square 2-skeleton as a spine; it does not retain the 160 triple 3-faces and 60 four-cells.

T170 is recorded in theorems/T170-q6-4skeleton-homological-manifold-obstruction.md and reproduced by scripts/audit_q6_q6_4skeleton_homology_t170.py. Integrated CI run 200 passed, including the exact rational homology test, the multifractal audit, the Lorentzian SL(2,C) Cartan audit and the existing Q6 checks.

The remaining PL task is now sharply specified: either construct a topology-changing resolution with certified vertex links, or extend the T167 square-spine manifold by new higher-cell attaching maps. Preserving the raw 60/160 cubical 4-skeleton homotopy type is ruled out.
