# PSU–ER=EPR–Q6: finite-dimensional entanglement framework
**Date:** 2026-12-08  
**Status:** mathematical diagnostic implemented; physical correspondence conjectural.

## 1. Scope and epistemic status

This note defines a finite-dimensional bipartite state space for the two oriented
faces of one PSU surface. It computes entanglement measures for a supplied state.
It does **not** establish ER=EPR for the PSU, construct an Einstein–Rosen bridge,
derive an AdS/CFT duality, or show that entanglement generates curvature.

Keep three structures distinct:

1. the two oriented faces of one surface, with opposite normals;
2. the two spacetime sectors and any throat/gluing map;
3. the two tensor factors of a quantum state.

An identification between these structures is additional physical data, not a
consequence of the notation (+) and (-).

## 2. Q6 basis and bipartite Hilbert space

Let each face carry a 64-dimensional Q6 configuration space
\[
\mathcal H_\pm=\mathbb C^{64},\qquad
\mathcal H=\mathcal H_+\otimes\mathcal H_-.
\]
Use the trigram-pair labels \((a,b)\), with \(a,b\in\{0,1,\ldots,7\}\)
and \((0,0)\) the chosen K'un reference. The canonical sector ordering is
\[
64=1+7+7+49:
\quad (0,0),\ (a,0),\ (0,b),\ (a,b),\quad a,b=1,\ldots,7.
\]
The 49-dimensional sector is the Cartesian product of the seven non-reference
states in each trigram. It is not, by definition, an entanglement sector between
the two PSU faces.

A pure two-face state is
\[
|\Psi\rangle=\sum_{i,j=0}^{63}C_{ij}|i\rangle_+|j\rangle_-,
\qquad \operatorname{Tr}(CC^\dagger)=1.
\]
The code accepts any nonzero coefficient matrix and normalizes it.

## 3. Exact finite-dimensional diagnostics

The reduced density matrices are
\[
\rho_+=CC^\dagger,\qquad \rho_-=C^\dagger C.
\]
The nonzero eigenvalues of either reduced matrix are the squared Schmidt
coefficients \(p_k\). Thus
\[
S_+=S_-=-\sum_k p_k\log p_k,\qquad
0\leq S_+\leq\log64.
\]
The implementation computes the Schmidt probabilities by SVD, the von Neumann
entropy, the reduced density matrix, and a 4-by-4 table of normalized block
weights corresponding to the \(1,7,7,49\) sectors on each face.

The block-weight table is a coarse-grained probability diagnostic, **not** an
additive decomposition of the von Neumann entropy. Off-diagonal coherence
between sectors remains relevant and must not be discarded. In particular,
the (49,49) block measures coefficient weight linking mixed-sector basis
states on the two faces; it does not by itself prove a geometric bridge.

Two exact benchmarks:
- product state \(|i\rangle_+|j\rangle_-\): \(S=0\);
- maximally entangled state \(64^{-1/2}\sum_i|i\rangle_+|i\rangle_-\):
  \(S=\log64\).

## 4. Geometry and spinorial data still required

For each face define a coframe and independent Lorentz connection:
\[
g_\pm=\eta_{ab}e_\pm^a\otimes e_\pm^b,\quad
T_\pm^a=de_\pm^a+\omega_\pm{}^a{}_b\wedge e_\pm^b,\quad
R_\pm{}^a{}_b=d\omega_\pm{}^a{}_b+
\omega_\pm{}^a{}_c\wedge\omega_\pm{}^c{}_b.
\]
A comparison requires a declared face identification and relative frame map
\(\Lambda_{+-}\). Raw differences of coframes or connections are not
gauge-invariant without this identification. The induced metric on the two
oriented sides of the same zero-thickness surface is equal, while the chosen
unit normals are opposite.

A spinorial lift of \(\Lambda_{+-}\) must be constructed separately. A normal
reversal is not automatically the central SU(2) element \(-I\), and the
geometric face exchange is not the spinor's 2\pi sign. If the frame map reverses
orientation, determine whether an O(3)/Pin construction is needed under the
chosen convention; do not assume an ordinary SU(2) lift exists.

A discrete relative holonomy can be tested only after link variables and their
gauge transformation law are specified. The connection-derived Q6 spin links
and the two-sheet Dirac operator are useful components, but supplied link
samples do not yet define a dynamical ER bridge.

## 5. ER=EPR conjecture as a falsifiable PSU statement

**Conjecture (PSU–ER=EPR, proposed):** after specifying a physical map between
the two oriented-face Hilbert factors and a gauge-covariant relative geometric
connection, the entanglement data of \(|\Psi\rangle\) are related to a
well-defined geometric connection/holonomy or throat observable.

A meaningful test needs more than a correlation:
1. specify the physical subsystem split and state-preparation rule;
2. specify the relative frame map and Spin/Pin lift;
3. define a gauge-invariant geometric observable (for example a suitably
   normalized holonomy invariant or throat area);
4. vary the state while holding the geometric boundary data fixed, and vice
   versa, to distinguish correlation from a derived relation;
5. show a quantitative relation with controlled continuum/large-system limit.

A possible first diagnostic is to compare \(S_+\) with a geometric invariant
\(\mathcal G[ e_+,e_-,\omega_+,\omega_-,\Lambda_{+-}]\). No functional form
\(S=f(\mathcal G)\) is assumed here. A nontrivial relation must be derived
from an action, constraints, or a controlled duality, not fitted post hoc.

## 6. AdS/CFT is a separate, conditional extension

The Ryu–Takayanagi relation applies in an asymptotically AdS holographic setup
with a boundary region \(A\) and an appropriate bulk extremal surface
\(\gamma_A\):
\[
S(A)=\frac{\operatorname{Area}(\gamma_A)}{4G_N\hbar}
\]
in units \(c=k_B=1\) with explicit \(\hbar\). Quantum corrections add bulk
entropy. The PSU surface is not automatically \(\gamma_A\), and no asymptotic
AdS boundary or boundary CFT has been derived for the present model.

A future finite-cutoff dictionary may pair induced boundary metric with the
boundary stress response, and bulk Dirac data with boundary fermionic
correlators. This requires a specified bulk action, boundary terms, boundary
conditions, and canonical momenta. It is not yet AdS/CFT.

## 7. Validation and next gates

The tests verify finite-dimensional linear algebra:
- basis count and exact sector ordering;
- zero entropy for a product state;
- \(\log64\) entropy for a maximally entangled state;
- positivity/Hermiticity/unit trace of the reduced density matrix;
- normalized 4-by-4 sector block weights, including the 49-by-49 block;
- rejection of malformed and zero states.

They do not test a gravitational field equation or an ER=EPR correspondence.
Next gates are (i) define a physical PSU face state-preparation mechanism,
(ii) derive the relative frame/connection map and its spinorial lift,
(iii) couple geometric observables to the Q6 state through a declared action or
constraint, and (iv) test whether a nontrivial entanglement–geometry relation
survives gauge changes and refinement.
