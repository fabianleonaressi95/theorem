# First-order discrete Cartan/Palatini action and independent variations

**Status:** finite, constant-field Palatini truncation on the 4-dimensional subcubes of Q6; numerical directional-variation audit.
**Not claimed:** a full lattice gauge-gravity discretization, solved Einstein–Cartan equations, a continuum limit, or a physical PSU–Anti-Twin wormhole.

## 1. Why use the 4-cells of Q6?

The six-cube has 64 vertices, 192 edges and 240 square faces. Its 4-dimensional subcubes are obtained by choosing four free coordinates and fixing the remaining two:
\[
N_{4\text{-cells}}=\binom64\,2^2=60.
\]
The implementation sums a four-dimensional first-order action over these 60 cells. This is a combinatorial choice of 4-cells inside Q6, not yet the physical Lorentzian cut-and-project map from six dimensions to spacetime.

## 2. Independent coframe and Lorentz connection

The truncated variables are
\[
e_i{}^a,\qquad A_i{}^a{}_b,\qquad i=0,\ldots,5,\quad a,b=0,\ldots,3.
\]
The coframe is a \(4\times6\) array. Each \(A_i\) is an element of \(\mathfrak{so}(1,3)\), satisfying
\[
A_i^T\eta+\eta A_i=0,\qquad
\eta=\operatorname{diag}(-1,1,1,1).
\]
The six independent connection directions are expanded in the six Lorentz generators. No Levi-Civita relation is imposed between \(e\) and \(A\).

For this first constant-field truncation the curvature is
\[
F_{ij}=[A_i,A_j].
\]
This is the commutator part of the curvature. The finite-difference derivative term \(D_iA_j-D_jA_i\) is deliberately absent and is a required next extension.

## 3. Discrete Palatini term

For an oriented 4-cell with free directions \(I=(i,j,k,l)\), the code evaluates
\[
S_I[e,A]=\frac14\,
\varepsilon^{ijkl}\varepsilon_{abcd}\,
e_i{}^a e_j{}^b F_{kl}{}^{cd}.
\]
The total action is
\[
S_{\mathrm P}[e,A]=\sum_{C\in Q_6^{(4)}}S_C[e,A],
\qquad |Q_6^{(4)}|=60.
\]
This is the component form of the first-order \(e\wedge e\wedge F\) Palatini structure, restricted to the specified constant-field 4-cell model. Overall physical normalization, cell volumes, orientation conventions and units have not yet been calibrated.

## 4. Independent variations

The two variable families are perturbed separately while the other is held fixed:
\[
\delta_e S_{\mathrm P}
=S_{\mathrm P}[e+\delta e,A]-S_{\mathrm P}[e,A],
\qquad
\delta_A S_{\mathrm P}
=S_{\mathrm P}[e,A+\delta A]-S_{\mathrm P}[e,A].
\]
The audit estimates central directional derivatives with two step sizes and checks that:
- a coframe variation changes the action with the connection fixed;
- a Lorentz-connection variation changes the action with the coframe fixed;
- the directional derivative is stable under step-size refinement;
- all connection generators and commutator curvatures lie in \(\mathfrak{so}(1,3)\).

These are finite numerical variation checks at a deterministic test configuration. They do **not** solve the Euler–Lagrange equations or establish convergence of a lattice variational principle.

In the continuum first-order theory, independent variation gives schematically
\[
\delta_e S=0\quad\Rightarrow\quad
\varepsilon_{abcd}\,e^b\wedge F^{cd}=0,
\]
\[
\delta_\omega S=0\quad\Rightarrow\quad
\varepsilon_{abcd}\,e^c\wedge T^d=0
\]
in vacuum, for an invertible tetrad and with conventional normalization. The second equation is modified by matter spin current; it is not legitimate to assert torsion vanishes in a spin-coupled model. The present code has not yet implemented these continuum equations as lattice field equations.

## 5. Two-sheet PSU–Anti-Twin action ansatz

For two copies of the Cartan variables the implementation defines
\[
S_{2s}=S_{\mathrm P}[e_+,A_+]+S_{\mathrm P}[e_-,A_-]
+\frac{\mu}{2}\sum_{i,a}\eta_{aa}
(e_{+,i}{}^a-e_{-,i}{}^a)^2.
\]
The last term is a simple exchange-even tetrad-locking potential. It is invariant under exchanging \(+\leftrightarrow-\), and it is invariant under a common (diagonal) Lorentz transformation of both coframes. It does not have independent local Lorentz invariance on the two sheets. That restriction is explicit, not hidden.

The audit checks exchange symmetry, decoupling at \(\mu=0\), and a nonzero relative-sheet variation for \(\mu\ne0\). The coefficient \(\mu\) is a phenomenological parameter of this toy ansatz; it is not identified with a measured coupling or with a derived PSU microphysical constant.

## 6. Reproduction and epistemic register

Run:
\`\`\`bash
python audits/rgs_discrete_cartan_action.py
\`\`\`

| Claim | Status |
|---|---|
| Q6 contains 60 combinatorial 4-subcubes | EXACT counting identity |
| Lorentz generators satisfy the \(\mathfrak{so}(1,3)\) metric condition | EXACT algebraic construction; finite tests |
| \(F_{ij}=[A_i,A_j]\) is Lorentz-algebra valued | EXACT for the constant-field ansatz |
| The \(e\wedge e\wedge F\) cell functional is evaluated | IMPLEMENTED |
| Independent \(e\) and \(A\) directional variations are nonzero and step-stable at the test point | NUMERICALLY VERIFIED |
| Two-sheet locking term is exchange symmetric | EXACT algebraic identity; finite test |
| The toy action reproduces continuum Einstein–Cartan dynamics | OPEN |
| Discrete derivative curvature, gauge-covariant transport and boundary terms | OPEN |
| Lattice Euler–Lagrange equations and their solutions | OPEN |
| Matter spin current and torsion sourcing | OPEN |
| Physical Q6-to-4D projection, refinement and continuum convergence | OPEN |
| PSU–Anti-Twin interpretation of \(\mu\) | HYPOTHESIS |

The next mathematical milestone is to replace the constant-connection curvature by a link-based covariant plaquette curvature with a controlled logarithm/branch prescription, add cell-volume and orientation data, derive the exact discrete gradients with respect to each independent edge variable, and test local Lorentz covariance before attempting continuum comparisons.

## 7. Automated result

The GitHub Actions run [47103394168](https://github.com/fabianleonaressi95/theorem/actions/runs/47103394168) completed successfully. Its `exact-finite-checks` job passed the Q6 double-cover, Bagua/Clifford, SU(3)×SU(2)×U(1)/quaternionic-tetrad, Lorentzian Cartan/two-sheet, and discrete Palatini independent-variation scripts.
