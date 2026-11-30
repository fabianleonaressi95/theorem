# PEL-05 — Independent spectral-state selection: criteria and no-go boundary

**Date:** 30 November 2026  
**Classification:** operator-theoretic framework; conditional criteria proved; physical selection principle **OPEN**.  
**Parent register:** [PELLIS_GSR_OPEN_PROBLEMS.md](../open-problems/PELLIS_GSR_OPEN_PROBLEMS.md)  
**Related result:** [T151 — Spectral expectation values do not determine modal weights without state selection](../theorems/T151-spectral-expectation-weights-state-selection.md)

## 1. Question and exclusion principle

Let \(\mathcal R\) be the proposed self-adjoint resonance operator and let \(E_{\mathcal R}\) be its projection-valued spectral measure. A normalized state \(\Psi\) determines the scalar spectral measure
\[
\mu_\Psi(B)=\langle\Psi,E_{\mathcal R}(B)\Psi\rangle.
\]
The operator alone does not determine \(\mu_\Psi\). In particular, selecting \(\Psi\) by requiring its expectation to reproduce the target fine-structure expression is excluded: that is an inverse fit, not an independent prediction (T151).

This note records what a legitimate state-selection theorem would have to prove. It does **not** introduce a fitted operator or claim that Pellis's physical state has been identified.

## 2. Conditional ground-state selection theorem

**Proposition (simple isolated ground state gives a unique ray).**  
Let \(H_{\rm sel}\) be a self-adjoint, lower-bounded operator on a Hilbert space \(\mathcal H\). Suppose its spectral bottom
\[
E_0=\inf\sigma(H_{\rm sel})
\]
is an isolated eigenvalue of multiplicity one. Then the normalized ground states are exactly \(e^{i\theta}\Psi_0\), where \(\Psi_0\) is one fixed unit vector. Consequently, every spectral weight
\[
w_j=\langle\Psi_0,P_j\Psi_0\rangle
\]
for any fixed family of orthogonal projections \(P_j\) is uniquely determined.

**Proof.** The eigenspace \(\ker(H_{\rm sel}-E_0I)\) is one-dimensional by the multiplicity-one assumption. Its unit vectors differ only by a phase. The expectation of each projection is phase invariant, hence independent of the chosen normalized representative. \(\square\)

The hypotheses are substantive. Lower boundedness alone does not guarantee an attained ground state; an isolated simple eigenvalue is a sufficient condition, not an automatic consequence of symmetry or geometry.

## 3. Degeneracy obstruction

If the ground eigenspace \(G_0=\ker(H_{\rm sel}-E_0I)\) has dimension \(d>1\), then ground-state selection by energy alone determines only the unit sphere in \(G_0\), modulo phase. In general, the weights \(\langle\Psi,P_j\Psi\rangle\) vary with \(\Psi\in G_0\). A symmetry-invariant operator can therefore leave a nontrivial family of admissible states.

A further selector is then required (for example, a specified commuting observable with a simple eigenvalue inside \(G_0\), or a physically justified symmetry-breaking condition). Such a selector must itself be fixed independently of the target constant. Choosing a preferred vector by matching the desired Pellis coefficients merely moves the inverse fit to a second stage.

## 4. Minimal data required for a non-circular construction

A candidate PEL-05 solution must supply, in this order:

1. **Configuration space:** the geometric space or graph, its measure, and the Hilbert space \(\mathcal H\).
2. **Selection dynamics:** an explicit quadratic form or operator \(H_{\rm sel}\), including all couplings and coefficients. Every coefficient must be derived from geometry, symmetry, or an independently stated physical law; none may be chosen from the target constant or target modal weights.
3. **Operator realization:** a dense domain and a proof of self-adjointness (or a specified closed semibounded form and its associated self-adjoint operator).
4. **Existence:** proof that the spectral bottom is attained by an eigenvector, not merely approached by continuous spectrum.
5. **Uniqueness:** proof of a simple ground eigenvalue, or an independently justified secondary selector resolving the degeneracy.
6. **Observable map:** explicit resonance projections \(P_j\) and the derived weights \(w_j=\langle\Psi_0,P_j\Psi_0\rangle\).
7. **Stability:** estimates showing that the state and weights are stable under mode truncation, geometric refinement, and admissible perturbations.
8. **Blind validation:** compute the target expression only after the preceding data and weights have been fixed.

## 5. Symmetry does not by itself select a state

Let a group \(G\) act unitarily on \(\mathcal H\), and suppose \(H_{\rm sel}\) commutes with that action. Then each eigenspace is a representation of \(G\), but symmetry alone does not select a vector within a nontrivial irreducible or multiplicity space. In particular:

- an invariant ground-state subspace need not be one-dimensional;
- Schur's lemma constrains operators on irreducible representation factors, but does not choose a vector in a degenerate eigenspace;
- averaging a state over the group produces an invariant density operator in general, not necessarily a unique pure state.

Thus a proposed \(2I\), \(D_6\), or \(SO(3)\) symmetry can constrain admissible states and degeneracies, but cannot be cited as a unique state-selection principle without an additional argument.

## 6. Candidate routes to investigate (not established)

These are research routes, not asserted solutions:

- **Geometric Laplacian / Dirichlet form:** derive a positive form from a specified metric or graph conductance and test whether its lowest eigenspace is simple. If the constant mode is the unique ground state, determine whether it has any nontrivial resonance content; do not assume that it yields the desired hierarchy.
- **Coupled-shell operator:** derive inter-shell couplings from a fixed geometric matching law, then prove semiboundedness and simplicity. The couplings must not be tuned to the Pellis coefficients.
- **Symmetry-sector selection:** use exact projectors to identify invariant sectors, then test whether the lowest eigenvalue in a physically justified sector is simple. The choice of sector must be independently motivated.
- **Variational entropy or free-energy principle:** admissible only if the functional, constraints, temperature/scale, and measure are independently fixed. Maximizing an entropy with constraints built from the target weights is circular.

No route can be promoted until its operator and hypotheses are explicit.

## 7. Immediate audit checklist

| Test | Required evidence | Present status |
|---|---|---|
| Is \(H_{\rm sel}\) explicitly defined by Pellis's physical geometry? | Formula, Hilbert space, domain/form | **Missing** |
| Is it self-adjoint and lower bounded? | Proof or cited theorem with verified hypotheses | **Missing** |
| Is the ground energy attained and isolated? | Spectral argument | **Missing** |
| Is the ground eigenspace one-dimensional? | Simplicity proof | **Missing** |
| Are modal projections fixed independently? | Explicit \(P_j\) and mode identification | **Partial / model-dependent** |
| Are weights obtained without target fitting? | Blind derivation and independent reproduction | **Missing** |
| Are weights stable under refinement? | Uniform estimates/convergence | **Missing** |


## 7. Explicit blind benchmark: radial Laplacian on a ball with golden shell readout

This is a fully specified **mathematical benchmark**, not a claim that the ball or its boundary condition is Pellis's physical geometry. It tests target-blind variational selection and exposes the remaining non-uniqueness.

### 7.1 Configuration space and variational principle

Fix \(R>0\) and use the radial Hilbert space
\[
\mathcal H_{\rm rad}=L^2_{\rm rad}(B_R,d^3x)
\simeq L^2((0,R),4\pi r^2\,dr).
\]
Take the Dirichlet energy
\[
q[u]=4\pi\int_0^R |u'(r)|^2r^2\,dr.
\]
For the Dirichlet model, the form domain is the radial subspace of \(H_0^1(B_R)\). This is a densely defined, closed, nonnegative form. The representation theorem for closed semibounded forms gives the nonnegative self-adjoint radial Dirichlet Laplacian
\[
H_Du=-\frac1{r^2}\frac{d}{dr}\left(r^2u'(r)\right).
\]
The embedding \(H_0^1(B_R)\hookrightarrow L^2(B_R)\) is compact, so the resolvent is compact. The radial ground state is explicitly
\[
E_0=\frac{\pi^2}{R^2},\qquad
u_D(r)=\frac{1}{\sqrt{2\pi R}}\frac{\sin(\pi r/R)}{r},
\]
with the value at \(r=0\) defined by continuity. Regularity at the origin and \(u(R)=0\) give \(kR=\pi\) for the lowest mode. This eigenvalue is simple in the radial sector, and \(u_D\) is strictly positive on \(0\le r<R\). The normalized ground-state ray is therefore unique.

No Pellis coefficient, target expectation, fitted shell weight, or adjustable inter-shell coupling enters this construction.

### 7.2 Golden shell projections and exact weights

The golden ratio enters only through the *readout partition*, not through the selection operator. Define
\[
x_n=\varphi^{-n},\qquad
I_n=(Rx_{n+1},Rx_n],\qquad n=0,1,\ldots.
\]
Let \(P_n\) be multiplication by the indicator of \(I_n\). These mutually orthogonal projections satisfy
\[
\sum_{n=0}^{\infty}P_n=I
\]
in the strong operator topology; the omitted point \(r=0\) has zero measure. The shell-occupancy weights of the selected Dirichlet ground state are
\[
w_n^{D}=\langle u_D,P_nu_D\rangle
=4\pi\int_{Rx_{n+1}}^{Rx_n}|u_D(r)|^2r^2\,dr.
\]
Direct integration yields
\[
\boxed{
w_n^{D}=x_n-x_{n+1}
-\frac{\sin(2\pi x_n)-\sin(2\pi x_{n+1})}{2\pi}.
}
\]
Every weight is strictly positive, and telescoping gives
\[
\sum_{n=0}^{\infty}w_n^D=1.
\]
The radius \(R\) cancels. The first values are
\[
(0.2744583919,\ 0.4510832162,\ 0.1969359597,\
0.0579298808,\ 0.0148455303,\ 0.0036152249).
\]
These are derived shell probabilities of this benchmark state; they are **not** Pellis resonance coefficients and are not asserted to be eigenmode probabilities of a Golden Resonance Operator.

### 7.3 Boundary-condition countercheck: Neumann model

Keep the same ball, radial Hilbert space, and bulk energy, but take the full radial \(H^1(B_R)\) form domain. The associated operator is the radial Neumann Laplacian. Its ground energy is zero and its unique normalized ground-state ray is the constant function
\[
u_N(r)=\left(\frac{4\pi R^3}{3}\right)^{-1/2}.
\]
The same golden shell projections give
\[
\boxed{
w_n^N=x_n^3-x_{n+1}^3
=(1-\varphi^{-3})\varphi^{-3n}.
}
\]
Thus the same radial geometry and golden partition produce a different hierarchy under a different admissible boundary condition:
\[
w_0^D\approx0.27446,\qquad
w_0^N=1-\varphi^{-3}\approx0.76393.
\]
Both models have a unique ground-state ray. Uniqueness conditional on a specified operator and boundary condition does not imply that geometry alone selects which operator is physical.

### 7.4 What is established — and what is not

**Established conditionally and exactly:**
1. the Dirichlet and Neumann forms define self-adjoint nonnegative radial Laplacians;
2. each specified model has a unique ground-state ray;
3. the golden shell projections are fixed independently of any target constant;
4. the shell-occupancy weights are derived analytically and sum to one;
5. the weights depend on the boundary condition, even though the bulk energy form and shell partition are the same.

**Not established:**
- that the physical GSR configuration is a Euclidean ball;
- that its outer boundary is Dirichlet, Neumann, or any particular Robin/matching condition;
- that the shell projections \(P_n\) are the physical resonance-mode projections required by Pellis's operator;
- that either weight sequence produces the Pellis three-term expression, factor 360, or the fine-structure constant;
- that the golden partition itself is dynamically selected rather than supplied as a geometric input.

The benchmark provides a **blind, reproducible example of state selection**, together with a boundary-condition non-uniqueness obstruction. It does not close PEL-05. To close PEL-05, the physical geometry must independently determine the boundary/matching condition and observable projections, after which the resulting state and weights must be computed without reference to the target.

### 7.5 Reproducibility

Run:
\`\`\`bash
python scripts/audit_pel05_radial_shell_weights.py
\`\`\`
The script checks positivity, the closed-form shell weights, normalization including the analytic unresolved inner-ball tail, and the distinct Dirichlet/Neumann predictions. The analytic derivations above, not floating-point output, are the proof.

## 8. Conclusion and status

**PEL-05 remains OPEN.** The radial Dirichlet/Neumann benchmark demonstrates target-blind variational selection and exact golden-shell readout under two fully specified boundary models. It also proves that the shell weights depend on the boundary condition. This is a conditional mathematical example, not the physical GSR operator and not a derivation of the Pellis coefficients.

What remains missing is a physical principle that fixes the configuration space, boundary/matching condition, and resonance projections independently of the target. Only then can the resulting ground state be claimed as the physical selected state.

T151 remains the exact obstruction to extracting weights from a target expectation alone.
