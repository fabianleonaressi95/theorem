# Rotational Geometry, Quantum Measurement and the EPR–Bell Problem

**Document type:** foundational research note  
**Repository programme:** RGS–PRISM–Q6 / quaternionic and relativistic geometry  
**Status:** formal framework and research specification; not a new experimentally validated quantum theory  
**Epistemic labels:** **STANDARD** = established mathematical/physical formalism; **DERIVED** = elementary consequence proved here; **PROPOSED** = construction to investigate; **OPEN** = not yet derived or tested.

## Abstract

This note places the Einstein–Podolsky–Rosen (EPR) problem, Bohr's 1935 reply, the family of Copenhagen interpretations and Bell's theorem at the centre of a geometric research programme involving unit quaternions, spin representations, four-vectors, tetrads/vierbeins, spin connections, cyclic three-phase operators and the Q6 cell complex.

The objective is not to claim that quaternionic or Q6 geometry already solves quantum measurement. It is to state precisely what a candidate geometric dynamics must reproduce: the Born probabilities, the singlet correlations, the experimentally relevant violations of Bell inequalities, relativistic covariance where applicable, and no-signalling. Any proposed collapse dynamics must additionally define a trace-preserving, positive (preferably completely positive for ensemble dynamics) evolution and yield a falsifiable prediction beyond standard quantum theory.

The central discipline is to distinguish the geometry of a representation, the physical state, its time evolution, the measurement context and the observed outcome.

## 1. Epistemic and conceptual map

The following objects are related but not interchangeable:

1. **Four-vector:** an element of spacetime representation space, transforming under a Lorentz representation.
2. **Tetrad/coframe:** a local basis relating coordinate components to orthonormal Lorentz-frame components.
3. **Vierbein:** the component field implementing that change of basis; terminology varies, and “tetrad” often denotes the four frame fields.
4. **Quaternion:** an element of the real algebra H; unit quaternions represent spatial rotations through the double cover of SO(3).
5. **Spinor:** an element of a representation space of a spin group; a two-component spinor is not itself a spatial vector.
6. **Connection:** a rule for comparing fields at neighbouring points; it is not, by itself, a time-evolution law or a collapse mechanism.
7. **Holonomy:** the group element obtained by parallel transport around a closed path.
8. **Quantum state:** a ray or density operator in Hilbert space, not an ordinary probability density in physical space.
9. **Measurement outcome:** a recorded event associated with an operationally specified measurement procedure.

A mathematical map between two objects does not establish that they describe the same physical degree of freedom. A physical identification requires a model, units, dynamics and an observable correspondence.

## 2. EPR, Bohr and the measurement problem

### 2.1 EPR's original argument (1935)

**STANDARD.** Einstein, Podolsky and Rosen asked whether the quantum-mechanical description of physical reality is complete. Their original example uses two continuous-variable systems with correlations in relative position and total momentum. Under the assumptions that (i) predictions with certainty indicate an element of reality and (ii) an operation at one location does not disturb the distant system, they argued that incompatible observables could each be predicted for the distant subsystem depending on the measurement chosen locally. They concluded that the wavefunction does not provide a complete description under their criterion.

The original paper is not the spin-singlet derivation. The spin-1/2 version is a later and especially transparent reformulation associated with Bohm's treatment and Bell's analysis.

### 2.2 Bohr's reply and complementarity

**STANDARD.** Bohr disputed the way EPR applied its criterion of physical reality. His reply emphasised that the experimental arrangement defines the conditions under which a quantity can be meaningfully and unambiguously specified. Complementary experimental arrangements cannot be combined into a single classical description as if they were simultaneously available measurements on an undisturbed object.

“Copenhagen interpretation” is a family label, not a single uniquely specified dynamical theory. Historical and contemporary versions differ over the status of the wavefunction, the role of the apparatus, and whether collapse is a physical process, an update of description, or an effective rule.

The formal Born rule does not by itself settle these interpretive questions. For a projective measurement with spectral decomposition
\[
A=\sum_a aP_a,
\]
a density operator \(\rho\) assigns
\[
p(a)=\operatorname{Tr}(\rho P_a).
\]
For a pure state \(\rho=|\psi\rangle\langle\psi|\), this becomes \(p(a)=\langle\psi|P_a|\psi\rangle\).

### 2.3 What is and is not explained

The Born rule specifies probabilities conditional on a state and a measurement. Unitary Schrödinger evolution specifies the evolution of an isolated state. Neither statement alone gives a universally accepted physical account of why one individual outcome is recorded.

Environmental decoherence explains suppression of interference between selected alternatives in reduced states under specified system–environment couplings. It does not, without further interpretive or dynamical assumptions, select a unique outcome in an individual run.

Objective-collapse models add modified dynamics. Hidden-variable theories add ontic variables and dynamics. Everett-type approaches retain unitary evolution and interpret the resulting branches differently. These approaches must be compared by their mathematical assumptions and empirical predictions, not by terminology alone.

## 3. Rotations, quaternions and spin

### 3.1 Unit quaternions and SO(3)

**STANDARD.** A unit quaternion representing a rotation by angle \(\theta\) about unit axis \(\mathbf n\) is
\[
q=\cos\frac{\theta}{2}+\mathbf n\sin\frac{\theta}{2},
\qquad |q|=1.
\]
Identifying a vector \(\mathbf v\in\mathbb R^3\) with a pure imaginary quaternion, the rotated vector is
\[
\mathbf v'=q\mathbf vq^{-1}.
\]
The map from unit quaternions to rotations is a two-to-one homomorphism
\[
\mathrm{Sp}(1)\simeq SU(2)\longrightarrow SO(3),
\]
with kernel \(\{+1,-1\}\). Thus \(q\) and \(-q\) represent the same spatial rotation.

For a 120-degree spatial rotation, \(q_{120}^3=-1\) and \(q_{120}^6=1\). This is a statement about the lift to the spin group, not evidence that every physical system executes such a rotation.

### 3.2 Spin-1/2 representation

Let \(\boldsymbol\sigma=(\sigma_x,\sigma_y,\sigma_z)\) be the Pauli matrices. A spin-1/2 rotation is
\[
U(\mathbf n,\theta)=
\exp\!\left(-\frac{i\theta}{2}\mathbf n\cdot\boldsymbol\sigma\right)
=
\cos\frac{\theta}{2}I
-i\sin\frac{\theta}{2}\,\mathbf n\cdot\boldsymbol\sigma.
\]
This is the complex two-dimensional representation of the same rotation group. The sign change under a \(2\pi\) rotation and return under \(4\pi\) are properties of spinorial representation.

**Qualification.** A quaternionic rotation of a classical three-vector, a spinor transformation, a rotation of a tetrad and a time-dependent unitary transformation are related through representation theory, but are not automatically the same physical motion.

### 3.3 Rotation generators

For a differentiable one-parameter unitary group,
\[
U(\theta)=\exp(-i\theta J/\hbar),
\]
the self-adjoint generator \(J\) determines the transformation. Spatial rotations use angular-momentum generators \(J_i\), with
\[
[J_i,J_j]=i\hbar\epsilon_{ijk}J_k.
\]
The Hamiltonian generates time translations:
\[
U(t)=\exp(-iHt/\hbar)
\]
for time-independent \(H\). A Hamiltonian may contain angular momentum, but time evolution is not generally a spatial rotation.

This distinction is essential for any claim that “everything rotates”: the relevant group action and its generator must be identified for each degree of freedom.

## 4. EPR spin singlet: exact quantum predictions

### 4.1 State and rotational invariance

For two spin-1/2 systems, define the singlet
\[
|\Psi^-\rangle=
\frac{1}{\sqrt2}(|0\rangle|1\rangle-|1\rangle|0\rangle).
\]
It satisfies
\[
(U\otimes U)|\Psi^-\rangle=|\Psi^-\rangle
\]
for every \(U\in SU(2)\). The invariance is under a common rotation of both spins.

### 4.2 Measurement and joint probabilities

For unit measurement directions \(\mathbf a,\mathbf b\), the dichotomic observables are
\[
A_{\mathbf a}=\mathbf a\cdot\boldsymbol\sigma,\qquad
B_{\mathbf b}=\mathbf b\cdot\boldsymbol\sigma.
\]
The outcomes \(s,t\) are in \(\{-1,+1\}\). The singlet joint distribution is
\[
P(s,t\mid\mathbf a,\mathbf b)
=\frac14\left(1-st\,\mathbf a\cdot\mathbf b\right).
\]
Consequently,
\[
E(\mathbf a,\mathbf b)
=\sum_{s,t}st\,P(s,t\mid\mathbf a,\mathbf b)
=-\mathbf a\cdot\mathbf b.
\]
The local marginals are uniform:
\[
P(s\mid\mathbf a,\mathbf b)=\frac12,\qquad
P(t\mid\mathbf a,\mathbf b)=\frac12.
\]
They do not depend on the distant setting. This is the no-signalling property of these quantum predictions.

**DERIVED.** The angular dependence of the singlet correlations follows from the inner product of the measurement directions. It is a precise geometric dependence, not a classical communication mechanism between the measurement events.

## 5. Bell's theorem and CHSH

### 5.1 Local causality assumption

A standard Bell-local hidden-variable model introduces a variable \(\lambda\), distributed according to \(\rho(\lambda)\), and local response probabilities such that
\[
P(s,t\mid\mathbf a,\mathbf b,\lambda)
=P(s\mid\mathbf a,\lambda)P(t\mid\mathbf b,\lambda),
\]
together with measurement-setting independence
\[
\rho(\lambda\mid\mathbf a,\mathbf b)=\rho(\lambda).
\]
The factorisation condition is the relevant locality assumption in this formulation. Bell inequalities follow from it and the stated probabilistic assumptions.

### 5.2 CHSH inequality

For settings \(\mathbf a,\mathbf a'\) on one side and \(\mathbf b,\mathbf b'\) on the other, define
\[
S=E(\mathbf a,\mathbf b)+E(\mathbf a,\mathbf b')
+E(\mathbf a',\mathbf b)-E(\mathbf a',\mathbf b').
\]
A Bell-local model obeys
\[
|S|\le 2.
\]
Quantum theory obeys the Tsirelson bound
\[
|S|\le 2\sqrt2.
\]
For the singlet, appropriate coplanar directions attain \(2\sqrt2\). For example, take \(\mathbf a\) and \(\mathbf a'\) orthogonal, and \(\mathbf b,\mathbf b'\) along the two bisectors with the conventional relative signs; direct substitution of \(E=-\mathbf a\cdot\mathbf b\) gives the maximum magnitude.

The inequality does not say that all conceivable nonlocal models are impossible. It excludes models satisfying the Bell-local factorisation and auxiliary assumptions. Nor does a Bell violation enable controllable faster-than-light signalling.

### 5.3 Empirical constraint

Bell tests, including experiments closing major detection and locality loopholes, have observed violations consistent with quantum predictions. A new model of EPR correlations must therefore state exactly which Bell assumptions it rejects or modifies and reproduce the measured conditional probabilities, not merely a qualitative correlation.

A classical local model of pre-existing spin vectors with local response functions cannot reproduce all singlet correlations while satisfying Bell's assumptions.

## 6. Four-vectors, tetrads, vierbeins and spin connections

### 6.1 Spacetime geometry

A four-vector \(V^\mu\) transforms under a Lorentz transformation. With signature convention \(\eta_{ab}=\mathrm{diag}(-,+,+,+)\) (or another explicitly stated convention), a tetrad field \(e^a{}_\mu\) relates coordinate and local Lorentz components:
\[
V^a=e^a{}_\mu V^\mu,\qquad
V^\mu=e_a{}^\mu V^a.
\]
The metric is
\[
g_{\mu\nu}=\eta_{ab}e^a{}_\mu e^b{}_\nu.
\]
The coframe one-forms are \(e^a=e^a{}_\mu dx^\mu\). “Vierbein” often denotes the component field; “tetrad” may denote the four frame vectors or coframe one-forms. Usage varies across literature.

### 6.2 Local Lorentz gauge freedom

A local Lorentz transformation \(\Lambda^a{}_b(x)\) changes the tetrad by
\[
e^a{}_\mu\mapsto \Lambda^a{}_b e^b{}_\mu
\]
without changing \(g_{\mu\nu}\). Spinors transform under the corresponding spin representation. The relevant relativistic spin group is \(\mathrm{Spin}(1,3)\), locally isomorphic to \(SL(2,\mathbb C)\), not merely the compact spatial-rotation group \(SU(2)\).

### 6.3 Spin connection and curvature

A Lorentz-algebra-valued spin connection \(\omega_\mu{}^{ab}\) defines parallel transport in the local frame. With
\[
\Sigma_{ab}=\frac14[\gamma_a,\gamma_b],
\]
one consistent convention for the spinor derivative is
\[
D_\mu\psi=\left(\partial_\mu+\frac12\omega_\mu{}^{ab}\Sigma_{ab}\right)\psi
=\left(\partial_\mu+\frac18\omega_\mu{}^{ab}[\gamma_a,\gamma_b]\right)\psi.
\]
Signs and factors depend on the definitions of \(\omega\), \(\gamma_{ab}\) and the covariant derivative; a manuscript must state one convention and use it consistently.

The curvature two-form is
\[
R^{ab}=d\omega^{ab}+\omega^a{}_c\wedge\omega^{cb}.
\]
In components,
\[
R_{\mu\nu}{}^{ab}
=\partial_\mu\omega_\nu{}^{ab}-\partial_\nu\omega_\mu{}^{ab}
+\omega_\mu{}^a{}_c\omega_\nu{}^{cb}
-\omega_\nu{}^a{}_c\omega_\mu{}^{cb}.
\]

A tetrad and a connection are distinct fields in first-order formulations. In torsion-free metric-compatible general relativity, the spin connection is fixed by the tetrad through the Levi-Civita condition. In Einstein–Cartan or more general gauge formulations, the connection may be treated independently and torsion may be nonzero. An independent Q6 connection is therefore a legitimate proposed degree of freedom, but its action, constraints and continuum interpretation must be specified.

### 6.4 EPR in relativistic settings

For spatially separated measurement events, the model must specify the spacetime arrangement and local measurement frames. Spin observables for relativistic particles require care: momentum, choice of spin observable, detector frame and Wigner rotations can affect the operational description. A tetrad formalism can express local frames covariantly; it does not, by itself, explain entanglement or create a causal channel between spacelike-separated events.

## 7. Three-phase cyclic structure

Consider the incidence-like matrix
\[
B=\begin{pmatrix}
1&-1&0\\
0&1&-1\\
-1&0&1
\end{pmatrix}.
\]
Then
\[
B^TB=3I-J,\qquad \operatorname{Spec}(B^TB)=\{0,3,3\},
\]
where \(J\) is the all-ones matrix. On the balanced subspace
\[
V_0=\{x\in\mathbb R^3:x_1+x_2+x_3=0\},
\]
the restriction is \(3I\), so the singular-value scale on this subspace is \(\sqrt3\).

The cyclic permutation representation of \(C_3\) has eigenvalues
\[
1,\quad e^{2\pi i/3},\quad e^{-2\pi i/3}.
\]
These are exact algebraic facts about the three-component cyclic structure.

**Important distinction.** The matrix \(B\) is an incidence/difference operator; it is not itself the cyclic permutation matrix or a physical rotation generator. Its singular-value scale \(\sqrt3\) does not by itself imply a spin representation, a three-phase quantum state or an EPR mechanism. A coupling to \(SU(2)\), a Hilbert space and measurement operators must be explicitly constructed.

### 7.1 Candidate coupling to spinorial geometry

**PROPOSED.** Investigate representations on a product space
\[
\mathcal H_{\mathrm{candidate}}=\mathbb C^3\otimes\mathbb C^2
\]
or on a real form with a specified complex structure. The \(C_3\) action would act on the three-phase factor and \(SU(2)\) on the spin factor. One must define whether these actions commute, how observables are represented, and whether the construction is merely a tensor-product bookkeeping device or a physical internal degree of freedom.

No identification of the three phases with the two spin outcomes is assumed.

## 8. Q6 as a discrete connection and holonomy framework

The Q6 programme uses a finite cell structure with
\[
|V|=64,\qquad |E|=192,\qquad |F|=240.
\]
These counts are the combinatorial starting point. The exact cell complex, orientation conventions, boundary maps and any quotient or embedding must be recorded with the relevant construction; the counts alone do not fix a physical gauge theory.

For a chosen group \(G\), assign oriented edge variables
\[
U_e\in G,\qquad U_{\bar e}=U_e^{-1}.
\]
For a path \(\gamma=e_n\cdots e_1\), define ordered parallel transport
\[
U_\gamma=U_{e_n}\cdots U_{e_1}.
\]
For an oriented face \(f\), the boundary holonomy is
\[
U_f=\overrightarrow{\prod_{e\in\partial f}}U_e.
\]
Nontrivial \(U_f\) measures discrete curvature relative to the chosen connection and conventions.

Possible groups correspond to different sectors:
- \(SU(2)\): spatial spin rotations;
- \(SO(3)\): vector rotations;
- \(\mathrm{Spin}(1,3)\): relativistic spin transformations;
- another group only with an explicit physical motivation.

A discrete gauge action could, for example, use a class function of face holonomies,
\[
S_{\mathrm{gauge}}[U]=\sum_{f} w_f\,\Phi(U_f),
\]
where the weights \(w_f\), function \(\Phi\), representation and continuum limit must be specified. This is a template, not an already derived Q6 action.

For an EPR model, two subsystems, their state space, local setting-dependent measurement operators and joint probability rule must be defined. A Q6 spectrum or face count cannot substitute for these ingredients.

## 9. Spectral probabilities and dynamical measurement

### 9.1 Spectral measure

For a self-adjoint observable \(A\), the spectral theorem gives projection-valued measure \(P_A(\Delta)\). The probability of a result in a measurable set \(\Delta\) is
\[
p(\Delta)=\operatorname{Tr}(\rho P_A(\Delta)).
\]
This is the spectral form of the Born rule. The spectrum specifies possible values; the state and spectral projectors determine their probabilities. The spectrum alone does not determine the probability distribution.

### 9.2 Unitary and open-system evolution

For an isolated system,
\[
\dot\rho=-\frac{i}{\hbar}[H,\rho].
\]
For a Markovian completely positive trace-preserving semigroup, a Lindblad generator has the form
\[
\dot\rho=-\frac{i}{\hbar}[H,\rho]
+\sum_k\left(L_k\rho L_k^\dagger-\frac12\{L_k^\dagger L_k,\rho\}\right).
\]
This describes general Markovian open-system dynamics under the assumptions of the Lindblad framework. It can model decoherence and dissipation; it is not automatically an objective-collapse theory.

### 9.3 Requirements for a collapse model

**OPEN.** A proposed geometric collapse mechanism must specify:
1. the state space and stochastic or deterministic evolution law;
2. the noise statistics or collapse operators and their physical units;
3. preservation of normalization, positivity and ensemble consistency;
4. the Born-rule outcome statistics;
5. the treatment of entangled systems and no-signalling;
6. relativistic covariance or a clearly stated preferred-frame structure;
7. energy-increase/heating and other conservation constraints;
8. at least one quantitative prediction differing from standard quantum theory;
9. an experimental parameter range already excluded or still viable.

A random distribution of rotations can produce averaging and decoherence. That fact alone does not establish single-outcome collapse.

### 9.4 Rotation-driven random-unitary channel

A well-defined intermediate model is a random-unitary channel
\[
\mathcal E(\rho)=\int_G U(g)\rho U(g)^\dagger\,d\mu(g),
\]
where \(\mu\) is a normalized probability measure on a specified group. This map is completely positive and trace preserving. It describes an ensemble average over unitary transformations. It may suppress coherences, depending on \(\mu\) and the representation, but it does not by itself select a unique outcome in an individual run.

For a projective measurement \(\{P_a\}\), the output probabilities are
\[
p(a)=\operatorname{Tr}\!\left(P_a\,\mathcal E(\rho)\right).
\]
This gives a concrete testbed for comparing rotation-induced mixing with a genuine collapse proposal.

## 10. Unified research question and work packages

The central question is:

> Can a geometrically specified dynamics of spinorial rotations, tetrad transport and discrete Q6 holonomies reproduce the Born rule and the full EPR–Bell correlations, remain consistent with no-signalling and relativistic operational constraints, and yield a new falsifiable prediction for measurement dynamics?

This question is deliberately stronger than asking whether several mathematical structures look similar.

### WP1 — Representation audit

Specify the groups, representations and maps:
\[
\mathrm{Sp}(1)\simeq SU(2)\to SO(3),\qquad
\mathrm{Spin}(1,3)\to SO^+(1,3),
\]
and the precise relationship, if any, between the three-phase \(C_3\) action and the spinorial factors. Check dimensions, kernels, composition laws and generator conventions.

### WP2 — EPR benchmark

Implement the singlet state and Pauli measurement operators. Verify exactly:
\[
P(s,t|\mathbf a,\mathbf b)=\tfrac14(1-st\,\mathbf a\cdot\mathbf b),
\quad E=-\mathbf a\cdot\mathbf b,
\]
the uniform marginals, no-signalling and the CHSH quantum maximum \(2\sqrt2\). Separately implement a Bell-local baseline and verify \(|S|\le2\).

### WP3 — Tetrad and spin-connection conventions

Write the metric signature, tetrad/coframe conventions, local Lorentz transformation law, spin representation, covariant derivative and curvature. If the connection is independent, state the action and field equations or mark them OPEN. Do not silently impose Levi-Civita compatibility.

### WP4 — Discrete Q6 gauge model

Record the actual oriented cell complex and boundary operators. Define group variables on edges, gauge transformations at vertices, face holonomies, action and observables. Verify gauge covariance/invariance and orientation reversal. Establish whether a continuum limit exists before interpreting the model as spacetime geometry.

### WP5 — Measurement dynamics

Compare (i) unitary dynamics, (ii) environment-induced decoherence, (iii) random-unitary rotational channels and (iv) explicit objective-collapse models. Check complete positivity, trace preservation, Born statistics, entangled-state behaviour and no-signalling.

### WP6 — Empirical discrimination

Derive at least one quantitative deviation from standard quantum theory, or explicitly conclude that the model is empirically equivalent in the tested regime. Identify the experiment, measured observable, parameter range, statistical power and falsification threshold.

## 11. Verification checklist

A candidate model is not accepted as an EPR solution unless it passes all applicable checks:

| Check | Required result |
|---|---|
| Spin representation | Correct \(SU(2)\) composition and double-cover behaviour |
| Singlet invariance | \((U\otimes U)|\Psi^-\rangle=|\Psi^-\rangle\) |
| Joint probabilities | Exact Born probabilities for all tested directions |
| Marginals | No dependence on the remote setting |
| Bell benchmark | Quantum singlet violates CHSH up to \(2\sqrt2\) |
| Local baseline | Bell-local factorising model obeys CHSH \(\le2\) |
| Relativistic conventions | Consistent tetrad, spin connection and frame transformations |
| Q6 gauge structure | Well-defined orientation, gauge covariance and face holonomy |
| Dynamics | Trace/positivity and stated conservation properties |
| New physics | Quantitative, falsifiable deviation if a new collapse mechanism is claimed |

## 12. Status of claims

### Established / standard formalism
- Unit quaternions double-cover \(SO(3)\), and \(SU(2)\) represents spin-1/2 rotations.
- The EPR paper, Bohr's reply and Bell's theorem are foundational results with distinct arguments.
- The spin-singlet correlation is \(E(\mathbf a,\mathbf b)=-\mathbf a\cdot\mathbf b\).
- Bell-local models under the stated assumptions obey CHSH \(\le2\); quantum theory reaches \(2\sqrt2\).
- Tetrads, local Lorentz transformations and spin connections provide a covariant framework for spinors in curved spacetime.
- The three-phase matrix identity \(B^TB=3I-J\) and its spectrum \(\{0,3,3\}\) are exact algebraic results.
- Random-unitary averaging is a completely positive trace-preserving channel.

### Proposed
- A joint representation coupling the cyclic three-phase sector to spinorial rotations.
- A Q6 lattice-gauge construction with \(SU(2)\) or \(\mathrm{Spin}(1,3)\) edge variables.
- A geometric stochastic dynamics whose generator is built from explicitly defined connection/holonomy data.

### Open
- A derivation of the Born rule from the proposed geometric dynamics.
- A single-outcome collapse mechanism.
- A derivation of EPR correlations from a Q6 model.
- A relativistically consistent collapse dynamics, if that is the intended target.
- Any experimentally new prediction attributable to the proposed geometry.

No result in this note establishes that Q6, the three-phase operator or quaternionic geometry resolves the measurement problem or evades Bell's theorem.

## 13. Primary references

1. A. Einstein, B. Podolsky and N. Rosen, “Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?”, *Physical Review* **47**, 777–780 (1935). DOI: [10.1103/PhysRev.47.777](https://doi.org/10.1103/PhysRev.47.777).
2. N. Bohr, “Can Quantum-Mechanical Description of Physical Reality be Considered Complete?”, *Physical Review* **48**, 696–702 (1935). DOI: [10.1103/PhysRev.48.696](https://doi.org/10.1103/PhysRev.48.696).
3. D. Bohm, “A Suggested Interpretation of the Quantum Theory in Terms of ‘Hidden’ Variables”, *Physical Review* **85**, 166–193 (1952). DOI: [10.1103/PhysRev.85.166](https://doi.org/10.1103/PhysRev.85.166).
4. J. S. Bell, “On the Einstein Podolsky Rosen Paradox”, *Physics Physique Fizika* **1**, 195–200 (1964). DOI: [10.1103/PhysicsPhysiqueFizika.1.195](https://doi.org/10.1103/PhysicsPhysiqueFizika.1.195).
5. J. F. Clauser, M. A. Horne, A. Shimony and R. A. Holt, “Proposed Experiment to Test Local Hidden-Variable Theories”, *Physical Review Letters* **23**, 880–884 (1969). DOI: [10.1103/PhysRevLett.23.880](https://doi.org/10.1103/PhysRevLett.23.880).
6. J. S. Bell, *Speakable and Unspeakable in Quantum Mechanics*, Cambridge University Press (1987; 2nd ed. 2004).
7. J. Preskill, *Lecture Notes for Physics 229: Quantum Information and Computation*, California Institute of Technology (1998), for density operators, channels and quantum information formalism.
8. M. Nakahara, *Geometry, Topology and Physics*, 2nd ed., Taylor & Francis (2003), for bundles, connections and holonomy.
9. T. W. B. Kibble, “Lorentz invariance and the gravitational field”, *Journal of Mathematical Physics* **2**, 212–221 (1961). DOI: [10.1063/1.1703702](https://doi.org/10.1063/1.1703702).
10. F. W. Hehl et al., “General relativity with spin and torsion: Foundations and prospects”, *Reviews of Modern Physics* **48**, 393–416 (1976). DOI: [10.1103/RevModPhys.48.393](https://doi.org/10.1103/RevModPhys.48.393).
11. G. Lindblad, “On the generators of quantum dynamical semigroups”, *Communications in Mathematical Physics* **48**, 119–130 (1976). DOI: [10.1007/BF01608499](https://doi.org/10.1007/BF01608499).

## 14. Conclusion

The geometric programme becomes scientifically meaningful when each transition is explicit:
\[
\text{quaternions and spin groups}
\to \text{spinors}
\to \text{tetrads and connections}
\to \text{transport and holonomy}
\to \text{quantum states and operators}
\to \text{probabilities and recorded outcomes}.
\]
The EPR–Bell benchmark prevents the chain from becoming a purely formal analogy. Any proposed dynamics must reproduce known quantum correlations, preserve no-signalling and confront Bell's theorem under its explicit assumptions. Only a derived dynamical law and a new falsifiable prediction can turn the programme into a candidate physical theory.
