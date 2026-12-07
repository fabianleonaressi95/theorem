# PSU–Anti-Twin and two-sector relativistic gravity
## Technical discussion note for external review

**Prepared:** 7 December 2026  
**Purpose:** request a narrowly scoped mathematical assessment; not to claim validation of a new cosmological model.  
**Working project:** Planck Spherical Unit (PSU) / Anti-Twin, with a finite Q6 discrete sector and a proposed two-sector Lorentzian completion.

---

## Abstract

We are developing a two-sector geometric programme, provisionally called PSU–Anti-Twin. Its working picture assigns the radial domains \(\ell<0\) and \(\ell>0\) to two complementary sectors and treats \(\ell=0\) as a candidate matching surface. The two sector geometries are organized by common/relative variables, while coframes and Lorentz connections are retained as independent first-order fields. A finite six-cube complex (Q6) supplies an exactly defined combinatorial and Hodge-theoretic laboratory, including an oriented antipodal involution and parity sectors.

The mathematical status is deliberately limited. Q6 incidence, cell counts and several finite spectral statements are exact or audited under specified conventions. A two-sheet Einstein–Cartan action and its formal first variations have been written down. On a restricted vacuum, invertible-coframe, torsionless and symmetric-vierbein branch, the action reduces conditionally to the standard Hassan–Rosen bimetric theory. The general torsionful theory, its complete Dirac constraint algebra, a Lorentzian continuum limit, a regular throat solution, and any physical identification of the Anti-Twin sector remain open.

We seek expert criticism of the action, constraint reduction, torsion sector and cosmological interpretation. The immediate objective is to identify a mathematically consistent baseline and explicit failure criteria—not to ask for endorsement of PSU.

## 1. Definition of the working two-sector model

Let \(M\) be an oriented four-dimensional manifold. The two sectors are labelled \(s=+,-\), with independent coframes and Lorentz connections
\[
(e_+^a,\omega_+^{ab}),\qquad(e_-^a,\omega_-^{ab}).
\]
For an invertible coframe define
\[
g^{(s)}_{\mu\nu}=\eta_{ab}e^{(s)a}_{\mu}e^{(s)b}_{\nu},
\quad \eta=\mathrm{diag}(-,+,+,+),
\]
\[
R_s^{ab}=d\omega_s^{ab}+\omega_s^a{}_c\wedge\omega_s^{cb},
\qquad
T_s^a=de_s^a+\omega_s^a{}_b\wedge e_s^b.
\]
No equality of the two connections is assumed.

The working geometric interpretation uses a signed radial label:
- \(\ell<0\): PSU sector;
- \(\ell>0\): Anti-Twin sector;
- \(\ell=0\): candidate matching/throat hypersurface.

The common/relative decomposition is
\[
g^\pm=g^c\pm g^r,
\]
and, at coframe and connection level,
\[
e=\tfrac12(e_++e_-),\quad f=\tfrac12(e_+-e_-),
\]
\[
\omega=\tfrac12(\omega_++\omega_-),\quad
\chi=\tfrac12(\omega_+-\omega_-).
\]
These are definitions of variables, not field equations. The exchange map sends \((e,f,\omega,\chi)\mapsto(e,-f,\omega,-\chi)\). A sheet exchange, spatial antipodal map, spatial rotation, time reversal and charge conjugation are distinct operations; no CPT identification is assumed.

The candidate throat is not yet a spacetime solution. In particular, we have not established a metric with regular minimal-area surface, flare-out condition, causal traversability, stability or a matter coupling that operationally connects the sectors. We do not assume a toroidal metric, lapse or throat profile without deriving it.

## 2. Candidate first-order action and its controlled limit

The current two-sheet Einstein–Cartan candidate is
\[
S=S_{\mathrm{EC},+}+S_{\mathrm{EC},-}+S_{\mathrm{pot}}+S_{\mathrm m},
\]
\[
S_{\mathrm{EC},s}=\frac{M_s^2}{4}\int
\epsilon_{abcd}e_s^a\wedge e_s^b\wedge R_s^{cd}
-\frac{M_s^2\Lambda_s}{24}\int
\epsilon_{abcd}e_s^a\wedge e_s^b\wedge e_s^c\wedge e_s^d,
\]
and a vierbein wedge interaction
\[
S_{\mathrm{pot}}=-m^4\int_M\sum_{n=0}^{4}\beta_n\,\mathcal V_n(e_+,e_-),
\]
where \(\mathcal V_n\) contains \(4-n\) plus-coframes and \(n\) minus-coframes contracted with \(\epsilon_{abcd}\). The normalization and ordering convention are specified in the repository's P3 action note. Matter coupling must be declared; the conservative baseline couples matter to one sector only.

The independent-connection equations are
\[
D_s(e_s^a\wedge e_s^b)=0
\]
in vacuum when the potential has no connection dependence. For invertible coframes on the ordinary four-dimensional Einstein–Cartan vacuum branch, this gives \(T_s^a=0\) separately. With minimally coupled spinorial matter, torsion is algebraically sourced and its induced contact terms must be retained.

**Conditional benchmark.** If (i) both coframes are invertible, (ii) the vacuum torsionless branch is selected, (iii) no additional connection/torsion kinetic or nonminimal operators are added, and (iv) the regular symmetric-vierbein branch is established, eliminating the auxiliary connections reduces the action to the standard metric/vierbein Hassan–Rosen bimetric theory. On that restricted branch the established metric theory has one massless and one massive spin-2 field, with 2+5 local configuration-space degrees of freedom around a healthy proportional background.

This conditional result does not establish ghost freedom for the general torsionful PSU extension. Any propagating torsion term, curvature-squared term, cross-connection interaction, nonminimal matter coupling or degenerate-vierbein branch requires a fresh Dirac–Bergmann analysis.

The existing canonical notes P3, P3.1 and P3.2 derive the first-order momentum/primary-constraint skeleton and distinguish three separate steps:
1. the relative-Lorentz equation and the symmetric-vierbein condition;
2. the ADM relative-shift redefinition and lapse linearity;
3. the primary/secondary scalar constraint pair and its Poisson-bracket closure.

The first step does not prove the second or third. The full scalar constraint algebra and the torsionful constraint matrix remain open.

## 3. Finite Q6 structure: what is established and what is not

Q6 denotes the six-dimensional cubical complex. Its exact cell counts are
\[
(C_0,C_1,C_2,C_3,C_4,C_5,C_6)
=(64,192,240,160,60,12,1).
\]
For the standard cubical incidence complex, the coboundary ranks are
\[
(\mathrm{rank}\,d_0,\ldots,\mathrm{rank}\,d_6)
=(63,129,111,49,11,1),
\]
with Betti numbers \((1,0,0,0,0,0,0)\). These are finite combinatorial/topological statements. They do not make Q6 a four-dimensional Lorentzian spacetime or prove a continuum gravitational limit.

The graph has 64 vertices, 192 edges and degree 6. Care is required when adding a second label:
- two disjoint copies \(Q_6\sqcup Q_6\): 128 vertices, 384 edges and two components;
- the Cartesian product \(Q_6\square K_2\): 128 vertices, 448 edges, one component and 64 inter-sheet edges.

Neither construction is automatically a wormhole. The product graph is not a geometric throat without an independently specified metric, embedding/refinement and causal structure.

A finite oriented antipodal operator has been recorded as
\[
A_1=-P,\quad A_1^2=I,\quad
A_1^T M_1A_1=M_1,\quad
[A_1,L_1]\simeq3.9\times10^{-16},
\]
for the particular audited operators and inner product. Two parity triplets were reported at
\[
\lambda=12/7\quad(\text{odd}),\qquad
\lambda=24/13\quad(\text{even}),
\]
with PSU/Hodge–Weitzenböck cross-talk of order \(10^{-14}\) in the stated numerical test. These are finite-dimensional algebraic/numerical results under repository conventions, not yet continuum particle states or physical gravitational modes. A common/relative mapping tested in one construction was falsified and is retained as a negative result.

The six-cube Hodge audit and its spectra are independent finite mathematics. Their extension to a physical two-sheet spacetime, or to an Einstein–Cartan field equation, has not been proved.

## 4. Relation to Janus, Hassan–Rosen and CPT cosmology

These are related comparison programmes, not interchangeable models.

**Hassan–Rosen bimetric gravity.** This is the mathematical benchmark for a two-metric interaction with a controlled constraint structure. The PSU action is deliberately written in a vierbein wedge form so that its torsionless symmetric-vierbein branch can be compared with the standard theory. The key question is whether any PSU-specific torsion/connection extension preserves the scalar constraint that removes the Boulware–Deser mode.

**Janus / Jean-Pierre Petit.** Janus combines two metric sectors and a positive/negative-mass cosmological interpretation. The 2024 paper by Petit, Margnat and Zejli is a peer-reviewed formulation of a bimetric cosmological model inspired by Sakharov's twin-universe ideas. The PSU project does not assume Janus's mass assignments or interaction laws. A fair comparison must reproduce the Janus action and field equations, then check both divergence identities, exchange currents, Newtonian limit, pressure terms, perturbative stability and observational likelihoods. Published criticisms and the authors' later rebuttal should be compared equation by equation; neither side's summary is a substitute for that calculation.

**Sakharov.** Sakharov's 1967 paper on CP violation and baryon asymmetry is not, by itself, the source for the full twin-universe construction. His later cosmological work on reversal of the time arrow and many-sheeted universes must be cited for those claims.

**Boyle–Finn–Turok CPT-symmetric cosmology.** This is a CPT construction across a cosmological matching surface, with a specified action of CPT on fields and a proposed state/prediction set. It does not by itself imply negative gravitational mass, a pair of interacting Hassan–Rosen metrics, or a traversable throat. PSU's sheet exchange is not identified with CPT unless an explicit representation on spacetime and all fields is constructed.

## 5. Outstanding calculations and falsification programme

We propose the following sequence.

**A. Establish the baseline.**
1. Fix the exact \(\beta_n\) convention and derive both coframe equations from the action.
2. Derive the relative-Lorentz equation and test the symmetric-vierbein condition on a non-degenerate branch.
3. Perform the torsionless reduction and match the resulting potential term-by-term to the Hassan–Rosen square-root potential.
4. Reproduce the proportional-background equations and quadratic mass matrix.

**B. Introduce torsion only as an explicit deformation.**
1. Specify the torsion invariant(s), coefficients, dimensions and boundary terms; do not use “torsion” as a qualitative label.
2. Vary with respect to both connections and derive the modified connection equations.
3. Determine whether torsion is auxiliary or propagating and compute the kinetic signs.
4. Recompute all primary/secondary constraints and their Poisson brackets. The standard seven-mode count is a benchmark only for the reduced metric branch.

**C. Complete the canonical and physical checks.**
1. Derive a convention-fixed relative-shift redefinition and verify lapse linearity.
2. Display the primary and secondary scalar constraints and the rank of the full constraint matrix.
3. Establish a common spacelike foliation, hyperbolicity and a controlled GR/Newtonian limit.
4. Solve for a candidate two-sector background and test regularity, perturbative stability and energy conditions.
5. Only then investigate whether a throat is traversable for the matter coupling actually specified.

**Separate discrete-to-continuum programme.** Construct a refinement family and interpolation maps; prove convergence of discrete cochain/connection operators and quadratic forms; establish Lorentzian signature and identify which continuum fields are reconstructed. Q6 alone is not a four-dimensional mesh. Existing scalar Mosco-convergence work does not yet establish gauge-covariant link-form or curvature-kernel convergence.

**Rotation/flattening and H3/Q6 leads.** Rotational deformation/oblateness, frame-dragging, the reported H3/Q6 fifth-harmonic observation, and the \(\sqrt5\), factor-7 and 49 mixed-sector observations are retained as research leads. Before they enter the field equations, the original operator, normalization, basis, energy/angular-momentum functional and reproducible script must be attached. No physical law or universal constant is inferred from these observations at present.

## 6. Questions for the requested expert review

We would be grateful for a response to one or more of the following narrowly defined questions:

1. **Bimetric constraints:** Under precisely which assumptions does the proposed first-order action reduce to the standard ghost-free metric bimetric theory? Is the stated torsionless/symmetric-vierbein reduction sufficient, or is an additional condition missing?
2. **Relative Lorentz and ADM:** What is the cleanest derivation of the relative-Lorentz equation and the lapse/shift redefinition for the chosen \(\beta_n\) normalization? Which Poisson brackets must be displayed to establish the secondary scalar constraint?
3. **Torsionful extension:** Which parity-even torsion invariants can be added without activating an unwanted scalar/vector mode? Is there a tractable Hamiltonian classification for the minimal candidate?
4. **Janus comparison:** Which exact field-equation or conservation identity is the decisive point in the published Janus/Damour disagreement, and what is the most economical independent test?
5. **CPT comparison:** What mathematical data would be required to define a genuine CPT action on the PSU/Anti-Twin sheets, rather than merely a sheet-exchange involution?

We are not asking the reviewer to endorse the physical interpretation. A negative result on any step would be useful and will be recorded.

## 7. Epistemic status summary

| Item | Status |
|---|---|
| Q6 cell counts, incidence ranks and Betti numbers | Exact finite combinatorics/topology |
| Antipodal involution and reported parity-sector spectral tests | Finite algebraic/numerical audit under stated conventions |
| Two-sheet Einstein–Cartan action and formal first variations | Candidate action / formal derivation |
| Torsionless reduction to Hassan–Rosen | Conditional on vacuum, invertible coframes and regular symmetric-vierbein branch |
| General torsionful ghost freedom and full Dirac closure | Open |
| Continuum Lorentzian PSU geometry | Open |
| Regular or traversable \(\ell=0\) throat | Open |
| Physical identity of Anti-Twin with Janus negative-mass matter or CPT conjugate universe | Not established |
| Rotation/flattening, fifth harmonic and \(\sqrt5/7/49\) physical interpretation | Research leads requiring source recovery and independent derivation |

## Selected references

1. S. F. Hassan and R. A. Rosen, “Bimetric Gravity from Ghost-free Massive Gravity,” *JHEP* 02 (2012) 126, arXiv:1109.3515.
2. S. F. Hassan and R. A. Rosen, “Confirmation of the Secondary Constraint and Absence of Ghost in Massive Gravity and Bimetric Gravity,” *JHEP* 04 (2012) 123, arXiv:1111.2070.
3. M. Kocic, “Causal propagation of constraints in bimetric relativity in standard 3+1 form,” *JHEP* 10 (2019) 219.
4. J.-P. Petit, F. Margnat and H. Zejli, “A bimetric cosmological model based on Andreï Sakharov’s twin universe approach,” *Eur. Phys. J. C* 84, 1226 (2024), DOI: 10.1140/epjc/s10052-024-13569-w; arXiv:2412.04644.
5. L. Boyle, K. Finn and N. Turok, “CPT-Symmetric Universe,” *Phys. Rev. Lett.* 121, 251301 (2018), arXiv:1803.08928.
6. A. D. Sakharov, “Violation of CP invariance, C asymmetry, and baryon asymmetry of the Universe” (1967); and his later works on cosmological time-arrow reversal and many-sheeted cosmologies.
7. PSU repository technical notes: P3 (two-sheet Einstein–Cartan action), P3.1 (canonical 3+1 torsionless branch), P3.2 (relative-Lorentz and ADM constraint audit), and the PSU master scientific register.

**Correspondence:** The accompanying repository file `PSU_BIVERSE_SPECIALIST_CONTACTS_2026-12-07.md` lists potential interlocutors and a prioritized contact plan. Institutional details should be checked immediately before sending.
