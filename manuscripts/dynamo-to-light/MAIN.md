# From Dynamo to Light: Electromagnetic Energy Conversion, Photoelectricity, Colour and Thin Films

**Status:** research manuscript draft. Classical identities and established physical laws are distinguished from proposed discrete extensions.  
**Scope:** Faraday induction, electromechanical conversion, Poynting energy balance, Joule heating, thermal radiation, ultraviolet catastrophe, colourimetry, gold-leaf electroscope, photoelectric effect, and soap-bubble thin-film optics.

## Abstract

This manuscript develops a theorem-led account of several experiments that connect electricity, mechanics, light and matter. A dynamo converts mechanical work into electrical energy through electromagnetic induction; a resistive filament converts electrical work into internal energy and thermal radiation; a photoelectric surface converts incident optical energy into emitted electronic energy; and a soap film selects wavelengths through interference between reflected waves. The gold-leaf electroscope provides a macroscopic detector of charge transfer and historically connects electrostatics with ultraviolet photoemission.

The mathematical framework is deliberately layered. Maxwell–Faraday induction, Poynting's theorem, Joule dissipation, Planck's blackbody law, Einstein's photoelectric equation, the CIE tristimulus map, Young–Laplace pressure and thin-film interference are presented as established results with explicit assumptions. A final section identifies a possible DEC/FEEC/Q6 discretization programme, without claiming that the discrete Q6 model has already derived new physical predictions.

## 1. Common notation and physical scope

Let $E$ and $B$ denote electric and magnetic fields, $D$ and $H$ the electric displacement and magnetic field intensity, $J$ the free-current density, and $\rho$ the free-charge density. In vacuum,
\[
D=\varepsilon_0 E,\qquad B=\mu_0 H.
\]
The SI Maxwell equations are
\[
\nabla\cdot B=0,\quad \nabla\cdot D=\rho,\quad
\nabla\times E=-\partial_t B,\quad
\nabla\times H=J+\partial_t D.
\]
The electromagnetic energy density in vacuum is
\[
u_{em}=\tfrac12\left(\varepsilon_0|E|^2+\frac{|B|^2}{\mu_0}\right),
\]
and the Poynting vector is $S=E\times H$.

The text distinguishes:
- **Established theorem/law:** follows from stated equations and assumptions.
- **Model result:** follows only after constitutive or geometric approximations.
- **Research programme:** a proposed extension requiring proof, numerical verification or experiment.

## 2. Dynamo: induction and electromechanical conversion

### Definition 2.1 — Magnetic flux

For an oriented surface $S$ with unit normal $n$,
\[
\Phi_B(S,t)=\int_S B\cdot n\,dA.
\]

### Theorem 2.2 — Maxwell–Faraday induction for a fixed loop

Let $C=\partial S$ be a fixed, piecewise smooth closed curve. If the fields are sufficiently regular, then
\[
\boxed{\oint_C E\cdot dl=-\frac{d}{dt}\int_S B\cdot n\,dA.}
\]

**Proof.** Stokes' theorem gives
\[
\oint_C E\cdot dl=\int_S(\nabla\times E)\cdot n\,dA.
\]
Using $\nabla\times E=-\partial_tB$ and the fact that $S$ is fixed gives the result. $\square$

For a moving circuit $C(t)$, the motional electromotive force is
\[
\boxed{\mathcal E=\oint_{C(t)}(E+u\times B)\cdot dl,}
\]
where $u$ is the local velocity of the conductor. The fixed-loop theorem alone is not the complete formula for a moving dynamo winding.

### Theorem 2.3 — Lenz sign and opposition

The minus sign in Maxwell–Faraday induction fixes the orientation of the induced electromotive force so that the induced current opposes the change in magnetic flux that produces it. This is the energy-consistent orientation of induction; it does not mean that the induced field always opposes the original magnetic field.

### Energy conversion in a generator

A generator transfers mechanical work to an electromagnetic system. In a simple rotational machine, the mechanical input power is $P_{mech}=\tau\omega$ and the electrical output is $P_{el}=VI$. In an ideal lossless steady operating regime these balance; in a real machine,
\[
P_{mech}=P_{el}+P_{Cu}+P_{core}+P_{friction}+P_{other},
\]
with losses depending on the machine and operating point. This balance is an engineering energy accounting identity, not a universal efficiency formula.

## 3. Poynting theorem: the common energy balance

### Theorem 3.1 — Local electromagnetic energy balance

In vacuum, for sufficiently regular fields satisfying Maxwell's equations,
\[
\boxed{\partial_tu_{em}+\nabla\cdot(E\times H)=-J\cdot E.}
\]

**Proof.** Use
\[
\nabla\cdot(E\times H)=H\cdot(\nabla\times E)-E\cdot(\nabla\times H).
\]
Substitute Maxwell–Faraday and Ampère–Maxwell:
\[
\nabla\cdot(E\times H)
=-H\cdot\partial_tB-E\cdot J-E\cdot\partial_tD.
\]
With $B=\mu_0H$ and $D=\varepsilon_0E$, the first and third terms are the negative time derivative of the magnetic and electric energy densities. Rearrangement yields the identity. $\square$

### Corollary 3.2 — Integral balance

For a fixed volume $\Omega$,
\[
\boxed{\frac{d}{dt}\int_\Omega u_{em}\,dV+
\int_{\partial\Omega}S\cdot n\,dA
=-\int_\Omega J\cdot E\,dV.}
\]
Electromagnetic energy in the volume changes through boundary flux and work transferred to matter. The term $J\cdot E$ may be positive or negative locally; its sign is not universally nonnegative without a passive constitutive law.

## 4. Lamp: Joule heating and thermal radiation

### Theorem 4.1 — Joule dissipation in an ohmic conductor

For an isotropic ohmic medium $J=\sigma E$ with $\sigma\geq0$,
\[
\boxed{p_J=J\cdot E=\sigma|E|^2\geq0.}
\]
**Proof.** Substitute the constitutive law into $J\cdot E$. $\square$

For a lumped resistor, $P=VI=I^2R=V^2/R$. This describes conversion into internal energy; it does not by itself determine the emitted spectrum.

An incandescent filament reaches a high temperature and emits thermal radiation. Its spectrum is approximately Planckian only to the extent that the filament behaves like a grey body with an appropriate wavelength-dependent emissivity. A real tungsten filament is not an ideal blackbody.

## 5. Ultraviolet catastrophe and Planck radiation

### 5.1 Classical Rayleigh–Jeans divergence

For electromagnetic radiation in a cavity, the classical Rayleigh–Jeans spectral energy density per unit frequency is
\[
u_\nu^{RJ}(T)=\frac{8\pi\nu^2}{c^3}k_BT.
\]

### Theorem 5.1 — Ultraviolet divergence

The integral of the Rayleigh–Jeans spectrum over all frequencies diverges:
\[
\int_0^\infty u_\nu^{RJ}(T)\,d\nu
=\frac{8\pi k_BT}{c^3}\int_0^\infty\nu^2d\nu=\infty.
\]
This is a failure of the classical equipartition prediction when extended to arbitrarily high-frequency modes, not an infinite energy observed in a physical cavity.

### 5.2 Planck spectrum

Planck's spectral energy density per unit frequency is
\[
u_\nu(T)=\frac{8\pi h\nu^3}{c^3}\frac{1}{e^{h\nu/(k_BT)}-1}.
\]

### Theorem 5.2 — Finite integrated Planck energy

For $T>0$,
\[
\boxed{\int_0^\infty u_\nu(T)\,d\nu
=\frac{8\pi^5k_B^4}{15h^3c^3}T^4.}
\]
**Proof.** Set $x=h\nu/(k_BT)$. Then
\[
\int_0^\infty u_\nu d\nu
=\frac{8\pi k_B^4T^4}{h^3c^3}
\int_0^\infty\frac{x^3}{e^x-1}dx.
\]
The standard Bose integral is $\int_0^\infty x^3/(e^x-1)dx=\pi^4/15$, giving the result. $\square$

The result is the blackbody energy density; the Stefan–Boltzmann radiative exitance is $M=\sigma_{SB}T^4$ for an ideal blackbody. Do not confuse energy density and surface exitance.

### Historical distinction

Planck's 1900 treatment quantized the energy exchange of material oscillators in deriving the blackbody spectrum. Einstein's 1905 light-quantum hypothesis made the additional claim that light itself exchanges energy in localized quanta $h\nu$. These are historically and conceptually connected, but not identical claims.

## 6. Colour: spectrum versus perception

A spectral power distribution $P(\lambda)$ is not the same object as perceived colour. Under the CIE 1931 standard-observer framework, tristimulus values are
\[
X=\int P(\lambda)\bar x(\lambda)d\lambda,\quad
Y=\int P(\lambda)\bar y(\lambda)d\lambda,\quad
Z=\int P(\lambda)\bar z(\lambda)d\lambda.
\]
The chromaticity coordinates are
\[
x=\frac{X}{X+Y+Z},\qquad y=\frac{Y}{X+Y+Z}.
\]
The functions $\bar x,\bar y,\bar z$ depend on the specified standard observer and viewing conditions.

### Theorem 6.1 — Linearity of the tristimulus map

Define $\mathcal C[P]=(X,Y,Z)^T$. For nonnegative scalars $a,b$ and spectra $P_1,P_2$ for which the integrals exist,
\[
\boxed{\mathcal C[aP_1+bP_2]=a\mathcal C[P_1]+b\mathcal C[P_2].}
\]
**Proof.** Linearity follows componentwise from linearity of integration. $\square$

### Corollary 6.2 — Metamerism and non-uniqueness

If $P_1\ne P_2$ but $\mathcal C[P_1]=\mathcal C[P_2]$, the two spectra are metamers for the specified observer and conditions. Thus three tristimulus values do not uniquely determine an arbitrary spectral distribution. This is a null-space/inverse-problem issue, not a failure of the colourimetric model.

The colour of a heated filament is related to its temperature-dependent spectrum. The colour of a soap film is mainly related to wavelength-dependent interference. The colour of an LED is related to semiconductor emission and its spectrum. These mechanisms must not be conflated.

## 7. Gold-leaf electroscope and photoelectric history

A gold-leaf electroscope consists of a conducting terminal and stem connected to thin leaves. Charge of the same sign on the leaves causes electrostatic repulsion. The angle of separation is a qualitative indicator of charge and geometry; it is not directly proportional to charge without calibration and a mechanical/electrostatic model.

### Theorem 7.1 — Charge decay in an isolated electroscope

Model the electroscope as a conductor of constant capacitance $C$, charge $Q$ and potential $V$, with $Q=CV$. If a photoelectric current $I_{ph}$ leaves the conductor, with positive sign defined outward, then
\[
\boxed{\dot Q=-I_{ph},\qquad \dot V=-I_{ph}/C.}
\]
**Proof.** Charge conservation gives $\dot Q=-I_{ph}$. Differentiate $Q=CV$ with constant $C$. $\square$

This is a lumped approximation. Leakage, humidity, corona, stray capacitance and changing leaf geometry can affect real measurements.

### Historical sequence

- Heinrich Hertz (1887): ultraviolet illumination affected electrical discharge experiments.
- Wilhelm Hallwachs (1888): studied light-induced discharge of charged bodies.
- Philipp Lenard (1902): investigated photoelectric emission and electron properties.
- Albert Einstein (1905): proposed the light-quantum explanation.
- Robert Millikan (1916): measured the linear relation between stopping potential and frequency.

The electroscope experiment and a vacuum photocell are related but not identical. The former detects net charge loss; the latter allows controlled measurement of photocurrent and stopping potential.

## 8. Photoelectric effect

### 8.1 Experimental arrangement and empirical laws

A vacuum photocell has an illuminated cathode and a collecting anode. Electrons emitted from the cathode may be collected, producing photocurrent. A reverse potential can stop even the fastest photoelectrons.

The key observations in the one-photon regime are:
1. A material-dependent threshold frequency exists.
2. The maximum photoelectron kinetic energy depends linearly on frequency.
3. At fixed frequency above threshold, photocurrent generally increases with optical intensity in the unsaturated regime.
4. There is no measurable macroscopic accumulation delay under ordinary experimental conditions.

### Theorem 8.1 — Einstein photoelectric equation

For one-photon emission from a surface with work function $\phi$, the maximum kinetic energy is
\[
\boxed{K_{max}=h\nu-\phi.}
\]
Emission in this model requires $h\nu\geq\phi$.

**Proof.** Energy conservation for the most energetic emitted electron gives photon energy $h\nu$ equal to the work required to escape plus the remaining kinetic energy. $\square$

The threshold frequency and threshold wavelength are
\[
\nu_0=\frac{\phi}{h},\qquad
\lambda_0=\frac{hc}{\phi}.
\]
For a retarding stopping potential $V_s$,
\[
\boxed{eV_s=K_{max}=h\nu-\phi,}
\]
so $V_s=(h/e)\nu-\phi/e$. The slope of a stopping-potential versus frequency graph is $h/e$.

### Theorem 8.2 — Photon-flux current in the linear regime

For monochromatic incident optical power $P_{opt}$ at frequency $\nu$, and external quantum efficiency $\eta$ (collected electrons per incident photon, in a specified operating regime),
\[
\boxed{I_{ph}=e\eta\frac{P_{opt}}{h\nu}.}
\]
**Proof.** Incident photon rate is $P_{opt}/(h\nu)$. Multiplying by $\eta$ gives collected-electron rate; multiplying by elementary charge $e$ gives current. $\square$

The formula assumes a linear, unsaturated regime and a well-defined collection efficiency. It does not imply that changing intensity changes $K_{max}$; at fixed frequency, intensity primarily changes photon flux.

### Numerical illustration

For a hypothetical surface with $\phi=2.2\,eV$,
\[
\lambda_0\simeq\frac{1239.84\,eV\,nm}{2.2\,eV}=563.6\,nm.
\]
A 650 nm photon has approximately 1.91 eV and is below threshold in the one-photon model; a 530 nm photon has approximately 2.34 eV and a 400 nm photon approximately 3.10 eV. This is an illustrative work function, not a claim about a particular untreated metal surface.

### Distinctions

- **External photoelectric effect:** electrons escape the material.
- **Photoconductivity:** illumination changes a material's conductivity.
- **Photovoltaic effect:** illumination produces an electromotive response in a device, commonly a semiconductor junction.
- **Photoemission detector:** a photocathode emits electrons that are collected, possibly multiplied.

Multiphoton photoemission and other nonlinear regimes can occur at high intensities; the simple one-photon threshold description is not universal across all regimes.

## 9. Soap bubbles: thin-film interference and surface energy

A soap bubble is a thin liquid film bounded by two air–liquid interfaces. Its iridescent colours arise mainly from interference between light reflected at the outer and inner interfaces. The film thickness varies over the bubble and changes over time as liquid drains and evaporates.

### 9.1 Thin-film phase

Let the film refractive index be $n$, thickness $d$, and vacuum wavelength $\lambda_0$. For normal incidence from air onto a film with refractive index greater than air, reflection at the first interface undergoes a phase reversal of $\pi$, while reflection at the film-to-air interface does not (in the ordinary lossless case).

The propagation phase difference is $4\pi nd/\lambda_0$, so the total relative phase is
\[
\Delta\varphi=\frac{4\pi nd}{\lambda_0}+\pi.
\]

### Theorem 9.1 — Reflected-light interference conditions

Under the preceding normal-incidence, two-beam, low-absorption approximation, constructive interference in reflected light occurs when
\[
\boxed{2nd=(m+\tfrac12)\lambda_0,\quad m=0,1,2,\ldots}
\]
and destructive interference occurs when
\[
\boxed{2nd=m\lambda_0,\quad m=0,1,2,\ldots}
\]
with the zero-thickness limit treated separately.

**Proof.** Constructive reflection requires $\Delta\varphi=2\pi q$. Substituting the phase expression gives $2nd=(q-1/2)\lambda_0$, which is the stated condition after relabelling the integer. Destructive reflection requires $\Delta\varphi=(2q+1)\pi$, giving $2nd=q\lambda_0$. $\square$

For oblique incidence, replace $nd$ by $nd\cos\theta_t$ in the propagation term, where $\theta_t$ is the angle inside the film. For quantitative spectra, use Fresnel amplitudes and a transfer-matrix calculation rather than only the two-ray approximation.

### Theorem 9.2 — Thickness controls reflected spectral selection

For fixed $n$ and interference order $m$, the constructive-reflection wavelength is
\[
\lambda_0=\frac{2nd}{m+1/2}.
\]
Thus a spatially varying film thickness $d(x)$ changes the wavelengths preferentially reinforced at each position. The observed colour also depends on illumination spectrum, angle, polarization, spectral reflectance and the observer's colour response.

### 9.2 Young–Laplace pressure of a soap bubble

For a thin spherical soap bubble with surface tension $\gamma$ and radius $R$, the two interfaces give
\[
\boxed{\Delta p=\frac{4\gamma}{R}.}
\]

### Theorem 9.3 — Pressure jump for a thin spherical bubble

Assume a quasi-static spherical bubble, uniform surface tension, negligible film thickness relative to $R$, and equal surface tension on both interfaces. Its surface energy is $E_s=2\gamma A=8\pi\gamma R^2$ and volume is $V=4\pi R^3/3$. A virtual change in radius gives
\[
dE_s=16\pi\gamma R\,dR,\qquad dV=4\pi R^2\,dR.
\]
At equilibrium, $\Delta p\,dV=dE_s$, hence $\Delta p=4\gamma/R$. $\square$

For a single liquid–gas interface the familiar spherical Laplace pressure is $2\gamma/R$. The factor of two for a soap bubble comes from its two interfaces.

### 9.3 Surface-area minimization

For fixed enclosed volume, the isoperimetric inequality
\[
A^3\geq36\pi V^2
\]
has equality for a sphere. Since the thin-film surface energy is approximately $2\gamma A$, a free bubble tends toward a spherical shape when gravity, airflow, contact constraints and thickness-dependent effects are negligible. This is an equilibrium idealization, not a claim that every observed bubble is perfectly spherical.

## 10. Unified energy-conversion picture

The experiments can be placed in a single sequence, while retaining their distinct physical mechanisms:
\[
\text{mechanical work}
\xrightarrow{\text{generator}}
\text{electrical energy}
\xrightarrow{\text{resistive/semiconductor device}}
\text{heat and/or light}
\xrightarrow{\text{absorption}}
\text{electronic excitation or photoemission}.
\]
A soap film acts differently: it does not generally create the incident light, but spectrally redistributes reflected light through interference.

A complete system energy balance must include mechanical work, electrical work, stored field energy, internal energy, radiative energy, emitted-electron energy and all losses. No single one of the preceding formulae alone describes the entire chain.

## 11. DEC/FEEC and Q6: a carefully delimited research programme

Let the cubical cochain complex of the Q6 2-skeleton be
\[
C^0\xrightarrow{D_0}C^1\xrightarrow{D_1}C^2,
\]
with $D_0\in\mathbb Z^{192\times64}$ and $D_1\in\mathbb Z^{240\times192}$, under a fixed orientation convention.

### Theorem 11.1 — Discrete nilpotency

For a genuine oriented cubical incidence complex,
\[
\boxed{D_1D_0=0.}
\]
**Proof.** The oriented boundary of the boundary of each square is zero: every vertex contribution appears twice with opposite signs. Transposition gives the corresponding coboundary identity. $\square$

This is the discrete counterpart of $\nabla\times\nabla f=0$. It is a topological identity; it does not by itself define a complete Maxwell solver.

### Theorem 11.2 — Nonnegative discrete ohmic dissipation

Let $e\in\mathbb R^{192}$ be an edge-field vector and let $G$ be a symmetric positive-definite conductance/Hodge-weight matrix. Set $j=Ge$. Then
\[
\boxed{P_h=e^Tj=e^TGe>0\quad\text{for }e\ne0.}
\]
**Proof.** This is the definition of positive definiteness. $\square$

### Open research tasks

1. Specify primal/dual complexes, discrete Hodge stars and boundary conditions for the intended Maxwell model.
2. Derive a discrete Poynting balance compatible with the selected time integrator.
3. Establish stability and convergence relative to a continuum problem.
4. Model the electroscope's geometry-dependent capacitance and mechanical leaf response.
5. Couple optical absorption/emission to charge transport without confusing external photoemission with semiconductor photovoltaic response.
6. For soap films, couple a variable-thickness optical transfer-matrix model to a surface evolution model.
7. Test whether the Q6 discretization offers a demonstrable advantage over standard cubical DEC/FEEC discretizations.

No novel physical prediction is claimed in this draft. The discrete theorems above are structural properties or elementary positivity results; convergence, quantitative accuracy and experimental advantage remain open until proved and tested.

## 12. References

### Historical and foundational sources

- H. Hertz, “Ueber einen Einfluss des ultravioletten Lichtes auf die electrische Entladung,” *Annalen der Physik* 267 (1887), 983–1000. DOI: [10.1002/andp.18872670827](https://doi.org/10.1002/andp.18872670827).
- W. Hallwachs, “Ueber den Einfluss des Lichtes auf electrostatisch geladene Körper,” *Annalen der Physik* 269 (1888), 301–312. DOI: [10.1002/andp.18882690206](https://doi.org/10.1002/andp.18882690206).
- P. Lenard, “Ueber die lichtelektrische Wirkung,” *Annalen der Physik* 313 (1902), 149–198. DOI: [10.1002/andp.19023130510](https://doi.org/10.1002/andp.19023130510).
- M. Planck, “Ueber eine Verbesserung der Wienschen Spectralgleichung,” *Verhandlungen der Deutschen Physikalischen Gesellschaft* 2 (1900), 202–204. This is the 1900 communication; the expanded 1901 treatment is “Ueber das Gesetz der Energieverteilung im Normalspectrum,” *Annalen der Physik* 4 (1901), 553–563, DOI: [10.1002/andp.19013090310](https://doi.org/10.1002/andp.19013090310).
- A. Einstein, “Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt,” *Annalen der Physik* 322 (1905), 132–148. DOI: [10.1002/andp.19053220607](https://doi.org/10.1002/andp.19053220607).
- R. A. Millikan, “A Direct Photoelectric Determination of Planck's h,” *Physical Review* 7 (1916), 355–388. DOI: [10.1103/PhysRev.7.355](https://doi.org/10.1103/PhysRev.7.355).
- J. W. Strutt (Lord Rayleigh), “Remarks upon the Law of Complete Radiation,” *Philosophical Magazine* 49 (1900), 539–540. DOI: [10.1080/14786440009463878](https://doi.org/10.1080/14786440009463878).
- J. H. Jeans, “On the Laws of Radiation,” *Proceedings of the Royal Society A* 76 (1905), 545–552.
- I. Newton, *Opticks* (1704).
- J. C. Maxwell, “Experiments on Colour, as Perceived by the Eye, with Remarks on Colour-Blindness,” *Transactions of the Royal Society of Edinburgh* (1855).

### Modern theory and standards

- CIE, *Colorimetry*, 4th edition, CIE 015:2018. DOI: [10.25039/TR.015.2018](https://doi.org/10.25039/TR.015.2018). Official record: https://www.cie.co.at/publications/colorimetry-4th-edition.
- M. Born and E. Wolf, *Principles of Optics*, Cambridge University Press.
- J. D. Jackson, *Classical Electrodynamics*, 3rd edition, Wiley.
- L. D. Landau and E. M. Lifshitz, *Electrodynamics of Continuous Media*, 2nd edition, Pergamon.
- P.-G. de Gennes, F. Brochard-Wyart and D. Quéré, *Capillarity and Wetting Phenomena*, Springer (2004).
- P. G. Drazin and W. H. Reid, *Hydrodynamic Stability*, Cambridge University Press.
- D. Desbrun, A. N. Hirani, M. Leok and J. E. Marsden, “Discrete Exterior Calculus,” arXiv:math/0508341.
- D. N. Arnold, R. S. Falk and R. Winther, “Finite Element Exterior Calculus: from Hodge Theory to Numerical Stability,” *Bulletin of the AMS* 47 (2010), 281–354.

## 13. Editorial and verification checklist

- [x] Verify publisher/official bibliographic metadata and DOI for Hertz, Hallwachs, Lenard, Einstein, Millikan, Rayleigh and CIE 015:2018.
- [ ] Verify the remaining book and historical references and add archival links where available.
- [ ] Add primary-source scans or stable archival links for Hertz, Hallwachs, Lenard, Einstein and Millikan.
- [ ] Add a diagram of the electroscope and a separate diagram of the vacuum photocell.
- [ ] Numerically reproduce Planck and Rayleigh–Jeans spectra over a documented temperature range.
- [ ] Reproduce a CIE tristimulus example using published standard-observer data.
- [ ] Reproduce thin-film reflectance using Fresnel/transfer-matrix equations and compare with the simplified interference conditions.
- [ ] Keep all Q6 numerical claims tied to exact source files, scripts, hashes and tests.
- [ ] Do not mark the manuscript as peer-reviewed or the proposed Q6 extensions as physically validated.
