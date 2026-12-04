# Q6 compact U(1), Anti-Twin doublet, and the electrostatic sector

**Status:** exact finite construction plus explicitly open continuum/physical steps.  
**Parent manuscript:** [Q6 discrete calculus and established laws](Q6_DISCRETE_CALCULUS_AND_ESTABLISHED_LAWS.md), version 0.7.  
**Implementation:** \`src/q6_u1_antitwin_electrostatics.py\`; tests: \`tests/test_q6_u1_antitwin_electrostatics.py\`.

## 1. Scope and correction of the earlier proposal

The repository already contains \`src/q6_maxwell_kernel.py\`, implementing the real, noncompact quadratic kernel \(K=D_1^TWD_1\) and its finite gauge nullspace. This note does not duplicate that result. It adds (i) compact \(U(1)\) link variables and the Wilson action, (ii) an explicit two-sheet representation with opposite integer charges, and (iii) the finite graph Poisson problem. These are three distinct finite constructions.

They do **not** yet derive the physical elementary charge, the value of \(\varepsilon_0\), a three-dimensional Coulomb kernel, or continuum QED.

## 2. Finite Q6 cochain data

Use the repository orientation and incidence convention
\[
D_0\in\mathbb Z^{192\times64},\quad
D_1\in\mathbb Z^{240\times192},\quad D_1D_0=0.
\]
For a vertex function \(\alpha\in(\mathbb R/2\pi\mathbb Z)^{64}\), an edge connection
\(a\in(\mathbb R/2\pi\mathbb Z)^{192}\), and a face curvature \(F\), set
\[
a\mapsto a+D_0\alpha\pmod{2\pi},\qquad
F=D_1a\pmod{2\pi}.
\]
The exact chain identity implies \(F\mapsto F\) modulo \(2\pi\).

## 3. Compact gauge action

For \(\beta\ge0\), define
\[
S_W[a]=\beta\sum_{f=1}^{240}(1-\cos F_f).
\]
Since \(D_1D_0=0\), each plaquette angle is unchanged modulo \(2\pi\) by a vertex gauge transformation, and therefore \(S_W\) is exactly gauge invariant. This is the finite compact \(U(1)\) Wilson action on the square-filled Q6 2-complex. It is not the same object as the noncompact quadratic Maxwell action, although
\[
1-\cos F_f=\tfrac12F_f^2+O(F_f^4)
\]
for small representatives \(F_f\). The quadratic Maxwell kernel is recovered as the small-field Hessian with the selected face weights.

## 4. Anti-Twin doublet as opposite representations

Let \(\tau_1,\tau_3\) be Pauli matrices. On each oriented edge define
\[
U_e(a)=\exp(i a_e\tau_3)
=\begin{pmatrix}e^{ia_e}&0\\0&e^{-ia_e}\end{pmatrix},
\quad
g_v(\alpha)=\exp(i\alpha_v\tau_3).
\]
With the incidence convention \((D_0\alpha)_e=\alpha_{\rm head}-\alpha_{\rm tail}\), the link law is
\[
U_e\mapsto g_{\rm head}\,U_e\,g_{\rm tail}^{-1}.
\]
For a closed face, the vertex factors telescope, so the plaquette holonomy transforms by conjugation; its trace and Wilson action are gauge invariant. The two diagonal components have integer weights \(+1\) and \(-1\). More generally, integer representation weight \(n\) gives \(e^{\pm ina_e}\).

Sheet exchange obeys
\[
\tau_1U_e(a)\tau_1=U_e(a)^{-1},\qquad
\tau_1\tau_3\tau_1=-\tau_3.
\]
Thus the exchange maps the two opposite representations into one another. This is an exact algebraic realization of a charge-conjugating \(Z_2\) action on the chosen doublet. It does not identify the sheets with physical matter/antimatter, nor does it establish that this involution is a local gauge redundancy.

**Charge quantization boundary.** Integer weights arise because continuous one-dimensional representations of compact \(U(1)\) are characters \(z\mapsto z^n\), \(n\in\mathbb Z\). The construction therefore gives an integer representation lattice. It does not select which integer is the electron, nor derive the SI value \(e=1.602\ldots\times10^{-19}\,\mathrm C\). That requires a physical normalization and identification of the matter representation.

## 5. Discrete electrostatic Poisson problem

For positive edge conductances \(W_1\), define
\[
L_0=D_0^TW_1D_0.
\]
Then \(L_0\) is symmetric positive semidefinite and
\[
V^TL_0V=(D_0V)^TW_1(D_0V)\ge0,\qquad L_0\mathbf1=0.
\]
On connected Q6, \(\ker L_0=\operatorname{span}\{\mathbf1\}\). The equation
\[
L_0V=\rho
\]
is solvable iff \(\mathbf1^T\rho=0\). The potential is unique after imposing \(\mathbf1^TV=0\). The implementation solves the augmented nonsingular system
\[
\begin{pmatrix}L_0&\mathbf1\\\mathbf1^T&0\end{pmatrix}
\begin{pmatrix}V\\\lambda\end{pmatrix}
=
\begin{pmatrix}\rho\\0\end{pmatrix}.
\]
Multiplication by \(V^T\) gives the nonnegative electrostatic energy
\[
\mathcal E(\rho)=\tfrac12V^TL_0V=\tfrac12\rho^TV.
\]
The finite Green operator is \(G_0=L_0^\dagger\), with \(V=G_0\rho\). Its kernel is a graph Green function on 64 vertices; it is **not** \(1/(4\pi r)\).

## 6. What is required to obtain Gauss and Coulomb physically

The finite Poisson equation is an exact graph equation, but the static scalar potential is not yet derived from the compact spatial Wilson action alone. A dynamical lattice gauge theory needs a time direction (or a Hamiltonian electric-field degree of freedom), a temporal link \(a_0\), and a source coupling. In a continuum-style cochain action, one would introduce spacetime curvature
\[
F=dA,\qquad S[A]=\frac12\langle F,\star F\rangle-\langle A,J\rangle.
\]
Variation gives
\[
\delta\star dA=J,
\]
while gauge invariance under \(A\mapsto A+d\alpha\) requires the discrete continuity identity \(\delta J=0\) (with compatible boundary conditions). In a static product geometry with positive electric Hodge block, the temporal component reduces to a weighted graph Poisson equation. The temporal complex, its Hodge star, source coupling, and refinement maps must be specified before claiming this reduction for the RGS spacetime carrier.

For a three-dimensional Coulomb limit one must additionally prove that a chosen refinement/cut-and-project sequence has:
1. a common three-dimensional geometric realization and measure;
2. uniformly elliptic, consistent discrete Hodge weights;
3. Mosco (or a stronger suitable resolvent) convergence of the scalar Dirichlet forms;
4. convergence of the Green kernels away from the diagonal, including normalization;
5. the continuum fundamental solution \(G(x,y)=(4\pi|x-y|)^{-1}\).

The current flat periodic P1 Mosco theorem in Appendix I is a reference result only. It does not prove these statements for the singular Q6 carrier or the golden cut-and-project geometry.

## 7. Exact finite audit and falsifiable boundaries

The test suite checks: \(D_1D_0=0\); compact curvature and Wilson-action gauge invariance; \(\tau_1U\tau_1=U^{-1}\); Poisson compatibility, zero-mean gauge, residual and nonnegative energy; and \(\operatorname{rank}L_0=63\). Numerical tolerances apply only to floating-point solves and exponentials; the incidence identity is integer exact.

Open items are: spacetime/temporal-link construction; source and Noether continuity derivation; physical charge-unit calibration; RGS-compatible positive Hodge star; Coulomb Green convergence; and the relation, if any, between the Anti-Twin involution and physical charge conjugation. No values \(1/2,1/120,1/240\) are inserted: none is derived as an electromagnetic coupling by the present construction.


## 7. Green–Kubo response on a finite Q6 state space

This section imports and specializes the finite Green–Kubo result already proved as S46 in Appendix I of the parent manuscript. It does not claim a new continuum fluctuation–dissipation theorem. The distinction between the two Green operators is essential:

- the **Poisson Green operator** \(G_0=L_0^\dagger\) maps a static charge source to a static potential;
- the **Green–Kubo time integral** maps a declared equilibrium current-correlation function to a linear-response coefficient.

They are not interchangeable. The former is a spatial inverse of an elliptic operator; the latter is an integral of a temporal correlation.

Let \(A=A^T\succeq0\) be a finite relaxation operator on a real state space, \(\Sigma=\Sigma^T\succeq0\) a proposed equilibrium covariance, and let \(B=(b_1,\ldots,b_m)\) collect current observables (for example, three components of a total current, once a spatial embedding and physical current map have been fixed). Define
\[
C(t)=B^T e^{-At}\Sigma B,\qquad t\ge0.
\]
If \(P_\lambda\) denotes the orthogonal spectral projector of \(A\), then
\[
C(t)=\sum_{\lambda\in\sigma(A)}
e^{-\lambda t}B^TP_\lambda\Sigma B.
\]
The ordinary improper integral converges exactly when the full zero-mode coefficient vanishes:
\[
B^TP_0\Sigma B=0.
\]
Under this condition,
\[
\boxed{\int_0^\infty C(t)\,dt
=B^TA^+\Sigma B.}
\]
Otherwise a non-decaying current component remains and the ordinary integral diverges. The code reports this obstruction rather than silently deleting it.

For a classical equilibrium current \(J\), the conventional conductivity tensor is
\[
\sigma_{ij}=\frac{1}{k_BT\,\mathcal V}
\int_0^\infty
\langle J_i(t)J_j(0)\rangle_{\rm eq}\,dt,
\]
subject to the usual equilibrium, stationarity, thermodynamic-limit and convergence hypotheses. The finite code's normalized matrix
\[
R_{\rm GK}=\frac{1}{k_BT\,\mathcal V}B^TA^+\Sigma B
\]
has this physical interpretation only after \(B,A,\Sigma\), time units, temperature and volume have been calibrated to the actual current process. Until then it is a finite response functional, not a predicted conductivity or a derived value of \(\varepsilon_0\).

### Stationary OU consistency

If the declared relaxation model is the Ornstein–Uhlenbeck process
\[
dX_t=-AX_t\,dt+Q^{1/2}dW_t,
\]
a stationary covariance \(\Sigma\) must satisfy the Lyapunov equation
\[
A\Sigma+\Sigma A=Q,\qquad Q\succeq0.
\]
The implementation computes this implied noise covariance and reports whether it is positive semidefinite. This is a consistency check, not an independent derivation of the equilibrium measure. In particular, symmetry and positivity of \(A,\Sigma\) alone do not guarantee that the proposed pair is a stationary OU covariance.

### How this couples to Q6 electromagnetism

The intended chain is now explicit:
1. the cochain incidence matrices \(D_0,D_1\) define the finite gauge geometry;
2. \(L_0=D_0^TW_1D_0\) and \(G_0=L_0^\dagger\) define the static charge-to-potential map;
3. a separately specified gauge-compatible dynamics and current observable \(B\) define \(A,\Sigma\);
4. the Green–Kubo integral gives the finite current-response matrix, provided its zero-mode test passes;
5. only a proved refinement/continuum limit and physical calibration can identify this response with conductivity, mobility or another measured transport coefficient.

The finite graph Poisson solve does not determine the current autocorrelation, and Green–Kubo does not by itself determine the Coulomb Green kernel. A complete electromagnetic derivation must couple both sectors through one action/dynamics, derive the continuity equation and Ward identity, and prove that the current observable is gauge invariant (or appropriately covariant) and conserved.

### Quantitative unit test

For \(A=\operatorname{diag}(1,2)\), \(\Sigma=\operatorname{diag}(2,3)\), and \(B=I\),
\[
C(t)=\operatorname{diag}(2e^{-t},3e^{-2t}),\qquad
\int_0^\infty C(t)dt=\operatorname{diag}(2,3/2).
\]
For \(A=\operatorname{diag}(0,2)\), \(\Sigma=I\), an observable overlapping the first coordinate has a nonzero zero-mode coefficient and its integral diverges; an observable supported only on the second coordinate has integral \(1/2\). These cases are covered by the tests.

## 8. Updated open obligations

The exact finite additions now include compact \(U(1)\), the Anti-Twin opposite-weight doublet, the graph Poisson solve, and the spectral Green–Kubo response functional with a zero-mode convergence test and OU Lyapunov consistency check. The following remain open:

- derive the spacetime/temporal-link action and source coupling on the RGS carrier;
- derive the discrete continuity equation and gauge Ward identity from that action;
- construct the physical current observable from matter/gauge degrees of freedom rather than supplying \(B\);
- derive or calibrate the equilibrium covariance and relaxation generator;
- prove the Coulomb Green-kernel limit and the Green–Kubo/linear-response limit under a common refinement scheme;
- calibrate SI charge, time, temperature and volume scales;
- establish any physical interpretation of the Anti-Twin sheet exchange.

The finite Green–Kubo integral S46 in Appendix I is reused as a proved algebraic result under its stated hypotheses. This implementation adds a reproducible numerical interface and explicit OU consistency diagnostics; it does not upgrade S46 into a physical transport theorem.
