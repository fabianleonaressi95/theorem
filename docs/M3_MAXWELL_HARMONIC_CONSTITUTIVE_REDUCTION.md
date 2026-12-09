# Maxwell constitutive reduction of the M3 harmonic triplet

## Question

Can the three cohomological modes acquire a Maxwell restoring operator when
the unit edge kinetic metric is replaced by a discrete Hodge constitutive law?

## Exact finite-complex construction

Write (D_0=B_1^T) and (D_1=B_2^T), with
[
mathcal H^1=ker B_1capker D_1.
]
Let (Hinmathbb Q^{256	imes3}) be the exact harmonic basis. Define a
positive edge constitutive tensor and a positive face constitutive tensor
by
[
C_1(alpha)=I+alpha W_{mathcal O},qquad C_2=I,qquad alphageq0,
]
where (W_{mathcal O}) is the indicator of the first nonzero
(D_4	imes)Anti-Twin edge orbit. The orbit indicator is invariant under
the finite symmetry group and positive semidefinite.

In temporal gauge, the discrete Maxwell Lagrangian is
[
L_M[a]=rac12dot a^T C_1dot a
-rac12(D_1a)^T C_2(D_1a).
]
On the harmonic sector (a=Hq), the reduced kinetic Hodge matrix is
[
M_alpha=H^TC_1H=M_0+alpha Q_{mathcal O}.
]
It is positive definite for (alphageq0).

## Exact obstruction: no magnetic restoring force on (H^1)

By the definition of the harmonic space, (D_1H=0). Therefore
[
oxed{H^TD_1^TC_2D_1H=0_{3	imes3}.}
]
The reduced action and equation of motion are consequently
[
L_M[Hq]=rac12dot q^TM_alphadot q,qquad
oxed{M_alphaddot q=0.}
]
All three modes have zero restoring frequency in this pure Maxwell
cohomological restriction. This is not a failure of the exact topology:
it is the expected distinction between harmonic cohomology (flat/global
zero modes) and local modes with nonzero field strength. It rules out
interpreting the three (H^1) basis vectors as three finite-frequency
Maxwell polarizations without additional degrees of freedom or couplings.

## Cartan extension: deliberately left open

A genuine discrete Cartan sector needs more than incidence matrices. At
minimum it requires:
- an internal-vector-valued coframe (e^I) on oriented edges;
- an independent (mathfrak{so}(3)) or (mathfrak{so}(1,3))-valued
  connection (omega^I{}_J);
- a specified oriented discrete cup/wedge product;
- a face torsion map (T^I=D_1e^I+(omegawedge e)^I);
- a connection curvature map (R=D_1omega+omegawedgeomega).

The present Q6 orbit-complex construction supplies incidence coboundaries,
but does not select a cup/wedge product or an internal gauge representation.
Choosing either silently would make the claimed Cartan operator arbitrary.
Thus the Maxwell part is exact; the Cartan part remains an explicit open
construction problem.

## Refinement and continuum limit

No refinement/convergence claim is made. A single finite complex is not a
refinement family. The next valid test requires nested complexes
(K_h), cochain transfer maps, uniformly controlled constitutive tensors,
and convergence of the low-lying spectrum (or resolvent) of the associated
Hodge/Dirac operators. These data are not presently available in this audit.

## Epistemic status

**Exact:** harmonic closure, positive edge Hodge metric for (alphageq0),
vanishing Maxwell magnetic stiffness on (H^1), and the reduced zero-mode
equation.

**Open:** discrete Cartan product, independent connection dynamics,
torsion/curvature coupling, compatible refinement family, and continuum
propagation.

This result prevents a false positive: it identifies exactly what Maxwell
theory does to the three harmonic modes before PSU–Anti-Twin or Cartan
couplings are added.
