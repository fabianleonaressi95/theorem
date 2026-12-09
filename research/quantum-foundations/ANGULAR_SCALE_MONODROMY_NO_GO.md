# Angular scale law: global obstruction, local defect, and admissible reformulations

**Repository:** RGS–PRISM–Q6 / Einstein–Maxwell–axion–dilaton EFT  
**Status:** DERIVED NO-GO for a single-valued real dilaton on a periodic angular coordinate; LOCAL ANSATZ only away from a defect; physical defect completion OPEN.

## 1. Target law

The source-reported Krystal/Kathara step is

\[
r(\theta+\pi/4)=\sqrt2\,r(\theta).
\]

If extended continuously and uniformly, it gives

\[
\sigma(\theta)=\ln(r/r_0)=b\theta+\sigma_0,
\qquad b=\frac{\ln\sqrt2}{\pi/4}=\frac{2\ln2}{\pi}.
\]

The question is whether this can be a globally regular solution of the four-dimensional Einstein–Maxwell–axion–dilaton action already recorded in §13, with \(\sigma\) the real noncompact dilaton.

## 2. Global no-go theorem for an ordinary azimuthal angle

**Theorem.** Let \(\theta\) be a periodic angular coordinate with period \(2\pi\), and let \(\sigma\) be a globally defined, single-valued real scalar. Then no field configuration can satisfy

\[
\partial_\theta\sigma=b
\]

everywhere on the angular circle for any nonzero constant \(b\).

**Proof.** Integrating around the circle,

\[
0=\sigma(2\pi)-\sigma(0)
=\int_0^{2\pi}\partial_\theta\sigma\,d\theta
=2\pi b.
\]

Thus \(b=0\), contradiction. For the proposed value,

\[
\Delta_{2\pi}\sigma=2\pi b=4\ln2=\ln16\ne0.
\]

Equivalently, eight 45-degree stages produce a scale factor

\[
(\sqrt2)^8=16,
\]

not a closed orbit. This is precisely the scale monodromy of the logarithmic spiral. It is not compatible with an ordinary single-valued real dilaton on a periodic azimuth.

This is a topological obstruction; changing the local metric or solving more Einstein equations cannot remove it while retaining all the stated global assumptions.

## 3. Local cylindrical ansatz and its defect

On a punctured cylindrical chart, with \(\rho>0\), one may formally set

\[
\sigma(\rho,\theta)=\sigma_0+b\theta.
\]

In flat cylindrical coordinates,

\[
\Box\sigma=\nabla^2\sigma
=\frac{1}{\rho}\partial_\rho(\rho\partial_\rho\sigma)
+\frac{1}{\rho^2}\partial_\theta^2\sigma
+\partial_z^2\sigma=0
\]

away from the axis. Thus it solves the *vacuum scalar equation locally* when the Maxwell source and potential are absent.

But it is not a globally defined scalar: after one circuit it shifts by \(4\ln2\). Moreover,

\[
(\nabla\sigma)^2=\frac{b^2}{\rho^2},
\qquad
T_{00}^{(\sigma)}=\frac{M_P^2b^2}{2\rho^2}
\]

in the static flat-space chart. The scalar energy per unit length between core radius \(\rho_c\) and outer radius \(R\) is

\[
\frac{E}{L}
=\int_{\rho_c}^{R}2\pi\rho\,d\rho\,
\frac{M_P^2b^2}{2\rho^2}
=\pi M_P^2b^2\ln\frac{R}{\rho_c}.
\]

It diverges logarithmically as \(\rho_c\to0\), and also grows with the infrared cutoff. A core, source, or other completion is required. This is not a regular vacuum solution of the full Einstein–dilaton system.

There is an additional problem specific to our action: the Maxwell kinetic coefficient is \(e^{-\sigma}\). Under one circuit,

\[
e^{-\sigma(\theta+2\pi)}
=e^{-4\ln2}e^{-\sigma(\theta)}
=\frac1{16}e^{-\sigma(\theta)}.
\]

Consequently the gauge coupling coefficient itself is not single-valued. The local ansatz therefore cannot be accepted as a globally defined solution of the original EFT without additional transition data and a consistent monodromy action on all fields and charges.

## 4. What can be made consistent?

There are three logically distinct possibilities.

### A. Keep the dilaton noncompact: use a nonperiodic orbit parameter

Interpret \(\theta\) as a coordinate on the universal cover \(\mathbb R\), or as a parameter along a nonclosed geometric trajectory, not as the azimuth on \(S^1\). Then

\[
\sigma(\theta+\pi/4)-\sigma(\theta)=\ln\sqrt2
\]

is kinematically consistent. A physical spacetime solution still has to specify the geometry, stress tensor, boundary conditions and whether the orbit parameter is a physical coordinate or merely a curve parameter. No global angular solution follows automatically.

### B. Put winding in a compact axion, not in the real dilaton

A compact axion can have a winding configuration

\[
a(\theta+2\pi)=a(\theta)+2\pi n f_a,
\]

while the physical variable \(e^{ia/f_a}\) is single-valued. Its derivative is globally well-defined away from a string core. This is the standard topological logic of axion strings/winding sectors. But it does **not** identify the axion with the Krystal dilaton: the proposed scale law belongs to \(\sigma=\ln(r/r_0)\), while \(a\) is periodic. The two fields must remain distinct unless a further model proves otherwise. The axion coupling to \(F\widetilde F\) also requires the appropriate periodicity/charge-quantization conditions.

### C. Allow a genuine defect with monodromy

One may seek a codimension-two defect around which the fields are patched by a specified duality or other symmetry transformation. This requires:
- a transition function acting on the full field multiplet, not just \(\sigma\);
- invariance of the action and single-valued observables, including the Maxwell constitutive relation;
- a core/source action and finite or renormalized stress-energy;
- coupled Einstein, Maxwell, dilaton and axion equations;
- boundary conditions and a stability analysis.

This is a different theory/solution sector from the original globally single-valued dilaton EFT. It is a legitimate research direction, not yet a solution.

## 5. Relation to known string/defect geometries

The logarithmic energy of angular-gradient configurations and the need for a core are standard features of global-string-type systems. Cosmic-string spacetimes can have conical geometry, but a conical metric alone does not solve the monodromy problem for a noncompact dilaton coupled through \(e^{-\sigma}F^2\). One must solve the coupled matter and Einstein equations with a specified core.

Relevant sources:
1. M. Leineker Costa, M. E. Guimarães and A. L. Naves de Oliveira, “On Current-Carrying Cosmic Strings and the Generalized Rainich Algebra in Scalar-Tensor Gravities,” *Brazilian Journal of Physics* 35 (2005), DOI: https://doi.org/10.1590/S0103-97332005000700010. This is an example of charged string solutions in scalar-tensor gravity; its action and coupling are not identical to ours.
2. *Cosmic strings in axion-dilatonic gravity*, Durham doctoral thesis, chapter 3, available at https://etheses.durham.ac.uk/id/eprint/4577/. This discusses axion/dilaton global-string and dyonic Melvin-type sectors. It is background literature, not a proof that our specific coefficient \(b=2\ln2/\pi\) is realized.
3. The general topology of winding sectors and axion periodicity must be matched to the chosen normalization of the axion and the topological term \(aF\widetilde F\); no normalization is silently assumed here.

## 6. Consequence for the RGS–PRISM–Q6 programme

The exact result at this stage is a **no-go**, not a new angular black-hole solution:

- **DERIVED:** a globally single-valued real dilaton cannot have constant nonzero derivative around a periodic angle.
- **DERIVED:** the proposed 45-degree rule accumulates a factor 16 after 360 degrees.
- **DERIVED LOCALLY:** \(\sigma=b\theta\) is harmonic away from the axis in a flat punctured cylindrical chart, but its gradient has logarithmically divergent energy per unit length and the Maxwell coefficient is multivalued.
- **STANDARD POSSIBILITY:** compact-axion winding or a string/defect sector can support monodromy-type topology, subject to its own field equations and core completion.
- **OPEN:** whether a consistent defect/duality-patched completion can realize the Krystal scale step while keeping all physical observables single-valued.
- **NOT CLAIMED:** a regular global solution of the original Einstein–Maxwell–dilaton action, a derivation of the Kathara rule from gravity, or experimental evidence for such a defect.

The next mathematically well-posed calculation is to choose explicitly between (A) a noncompact orbit parameter, (B) compact-axion winding, or (C) a duality-patched codimension-two defect. These are inequivalent physical models and must not be conflated.
