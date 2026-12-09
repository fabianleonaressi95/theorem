# Davenport–Heilbronn / De Aquino bridge: independent audit

**Status:** exact arithmetic phase identity encoded in a reproducible audit; De Aquino relation transcribed and dimensionally structured; common physical derivation of the fine-structure constant remains **OPEN**.

## 1. Scope and epistemic separation

Three questions are kept separate:
1. Is the quartic-character phase identity exact? Yes, as an algebraic identity.
2. Does De Aquino's manuscript propose a gravitational/electromagnetic coupling relation? Yes.
3. Is there a derived map/operator connecting that phase to De Aquino's coupling and the two-sphere/Q6 construction? Not established.

## 2. Davenport–Heilbronn phase

For the primitive odd quartic character modulo 5,
\[
\chi(1)=1,\quad \chi(2)=i,\quad \chi(3)=-i,\quad \chi(4)=-1.
\]
Its Gauss sum is
\[
\tau(\chi)=-\frac{\sqrt{10-2\sqrt5}}2
+i\frac{\sqrt{10+2\sqrt5}}2.
\]
The normalized root number is
\[
W=\frac{\tau(\chi)}{i\sqrt5},\qquad |W|=1.
\]
Writing
\[
W=\frac{1+i\kappa}{1-i\kappa}
\]
gives
\[
\kappa=\frac{\sqrt{10-2\sqrt5}-2}{\sqrt5-1}
=\sqrt{1+\varphi^2}-\varphi,
\quad \varphi=\frac{1+\sqrt5}{2}.
\]
It satisfies
\[
x^4+2x^3-6x^2-2x+1=0.
\]
The script checks the two radical forms, polynomial residual, unit modulus, and Cayley reconstruction. These checks do not derive alpha.

The Davenport–Heilbronn function is a linear combination of the L-functions associated with chi and its conjugate, with coefficients determined by the functional-equation phase (subject to the root-number convention). This analytic construction does not itself identify kappa with the electromagnetic coupling.

## 3. De Aquino relation and convention audit

In *Mathematical Foundations of the Relativistic Theory of Quantum Gravity*, equations (121)–(123) propose
\[
\left(\frac{M_{i(sp)}}{m_{i(sp)}}\right)^2
\frac{G}{c^5\hbar}(\eta n_r k_B T)^2=\psi,
\]
and identify
\[
\psi=\frac{e^2}{4\pi\varepsilon_0\hbar c}.
\]
Under the standard convention this is
\[
\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c},
\qquad \alpha^{-1}\simeq137.036,
\]
not alpha inverse. The manuscript's reciprocal terminology therefore needs this correction.

The combination is dimensionless: G E^2/(c^5 hbar) has no physical units when E is energy. Dimensional consistency is necessary but does not validate the superparticle model. The relation depends on the superparticle mass ratio, absorption factor, multiplicity and temperature. The subsequent numerical estimate is approximately 1/100, not a precision derivation of CODATA alpha.

**Audit verdict:** a model-specific gravitational/electromagnetic identification is present in the source; it is not an independently established derivation of alpha. No parameter is fitted here to force agreement.

## 4. Candidate common structure: open problem

A legitimate bridge requires an explicitly defined object and derivation of its action on all sectors:
- arithmetic phase: unitary scalar W or Cayley coordinate kappa;
- geometric closure: two-sphere overlap/phase-closure map and its angular measure;
- discrete geometry: C6 eigenspace projectors and a symmetry-equivariant map into Q6 cochains;
- gravitational/electromagnetic sector: De Aquino's dimensionless coupling expression.

A research target is an explicitly defined intertwining diagram
\[
\mathcal H_{DH}\xrightarrow{\mathcal I}
\mathcal H_{geom}\xrightarrow{\mathcal J}
\mathcal H_{Q_6}\xrightarrow{\mathcal K}\mathbb R_{coupling}.
\]
This specifies the missing proof; it does not claim the maps exist. Substituting phi or kappa into De Aquino's equation is not a derivation.

Falsifiable milestones:
1. Define domains, codomains, inner products and symmetries of the phase-to-geometry map.
2. Derive, rather than choose, the angular measure in the sphere closure.
3. Construct a nontrivial equivariant intertwiner from C6 eigenspaces to Q6 cochains. The diagonal-edge-weight proposal is degenerate and cannot serve.
4. Derive De Aquino's dimensionless factor from the same operator/action without inserting alpha as a target.
5. Test stability under admissible discretization changes and recover the electromagnetic coupling as a limit or invariant.
6. If a step fails, retain the strands as separate mathematical results.

## 5. H2+ as a prospective test

H2+ is retained as a possible electromagnetic/molecular-response test only. This audit has not recovered a verified formula linking its response to kappa, W, or De Aquino's parameter. It is not evidence for the bridge. A future test must specify Hamiltonian, observable, approximation regime and a parameter-free prediction before comparison with data.

## 6. Reproducibility

Run:
    python -m audits.davenport_heilbronn_de_aquino_bridge
    python -m unittest discover -s tests -p 'test_davenport_heilbronn_de_aquino_bridge.py' -v

The script uses only the Python standard library. It audits arithmetic identities and does not numerically validate De Aquino's superparticle parameters.

## References

- E. Bombieri and A. Ghosh, *Around the Davenport–Heilbronn function* (2011).
- F. De Aquino, *Mathematical Foundations of the Relativistic Theory of Quantum Gravity*, arXiv:physics/0212033, especially equations (121)–(124).
- NIST/CODATA, fine-structure constant definition and recommended value.
