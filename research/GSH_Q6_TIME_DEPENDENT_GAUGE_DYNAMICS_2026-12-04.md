# GSH-03 — Time-dependent gauge dynamics on cubical Q6

**Status:** finite spatial lattice with continuous time; exact infinitesimal gauge invariance and finite transverse normal-mode problem. This is not a Lorentzian continuum theory and does not establish a luminiferous medium.

## 1. Why the electric sector is necessary

The earlier Q6 Maxwell energy was purely magnetic:
[
U_B(A,sigma)=rac12(D_1A)^Toperatorname{diag}(Z(sigma))(D_1A).
]
It has no time derivative for the edge potential (A), so by itself it cannot describe electromagnetic propagation.

Introduce a vertex-valued temporal potential (arphiin C^0(Q_6)) and continuous time. Keep (A(t)in C^1(Q_6)). With the existing incidence maps (D_0:C^0	o C^1) and (D_1:C^1	o C^2), define:
[
E=dot A-D_0arphi,qquad B=D_1A.
]
Here (E) is an edge cochain and (B) is a square-face cochain.

## 2. Time-dependent lattice gauge symmetry

For a time-dependent vertex gauge parameter (lambda(t)), use:
[
A'=A+D_0lambda,qquad
arphi'=arphi+dotlambda.
]
Then:
[
E'=dot A+D_0dotlambda-D_0(arphi+dotlambda)=E,
]
and, using the exact cubical identity (D_1D_0=0),
[
B'=D_1A+D_1D_0lambda=B.
]
Thus both field strengths are invariant, not merely the magnetic energy.

## 3. Coupled Lagrangian

Let (sigmain C^0(Q_6)) denote the independent geometric substrate scalar. Use the already declared scalar stiffness (K_0=D_0^TD_0), mass (M_0=I_{64}), face interpolation (P_2), and positive constitutive ansatz:
[
Z_f(sigma)=exp(g(P_2sigma)_f).
]
Let (W_1=operatorname{diag}(w_e)) be a positive diagonal electric edge metric. The baseline implementation takes (w_e=1); alternative values are inputs and are not fitted to a desired speed.

The finite continuous-time Lagrangian is:
[
oxed{
L=rac12dotsigma^TM_0dotsigma
-rac12sigma^TK_0sigma
+rac12E^TW_1E
-rac12B^Toperatorname{diag}(Z(sigma))B.
}
]
The temporal potential (arphi) has no independent kinetic term: it is a Lagrange multiplier enforcing Gauss' law. The exponential constitutive law and unit masses are modelling conventions, not derived material properties.

## 4. Euler–Lagrange equations and Gauss law

In source-free temporal gauge (arphi=0), the equations implemented are:
[
M_0ddotsigma+
K_0sigma+
rac g2P_2^Tleft[Z(sigma)odot B^{odot2}ight]=0,
]
[
W_1ddot A+
D_1^Toperatorname{diag}(Z(sigma))D_1A=0.
]
For a nonzero temporal potential, the second equation is expressed in terms of (E), with (dot E) replacing (ddot A).

Variation with respect to (arphi) gives the source-free Gauss constraint:
[
oxed{D_0^TW_1E=0.}
]
With vertex charge density (ho), the convention in the code is (D_0^TW_1E=ho). The Gauss constraint removes the 63 exact/gauge directions and leaves a 129-dimensional transverse electric sector for the unit electric metric.

## 5. Finite normal modes — and the limit of what they say

At a fixed substrate configuration (sigma), define:
[
K_A(sigma)=D_1^Toperatorname{diag}(Z(sigma))D_1.
]
The physical linear modes satisfy the generalized eigenproblem:
[
K_A(sigma)a=omega^2W_1a,qquad D_0^TW_1a=0.
]
The implementation computes an orthonormal basis (Q) of (ker(D_0^TW_1)) and solves the reduced symmetric generalized eigenproblem. For (W_1=I) and constant (sigma=0), the physical subspace has dimension 129 and the finite eigenvalues are nonnegative, with no zero mode on the coexact sector.

**Important:** Q6 as currently implemented is a finite hypercube graph, not a periodic Bravais lattice. It has no translation group, Brillouin zone, or canonical wave vector (mathbf k). Therefore a dispersion relation (omega^2=c^2|mathbf k|^2) cannot honestly be claimed or extracted from this graph alone. The result here is a finite normal-mode spectrum, not a measured or derived universal light speed.

## 6. Verification

`tests/test_q6_gsh_dynamics.py` checks:
1. time-dependent gauge invariance of (E) and (B);
2. invariance of the full Lagrangian;
3. the Gauss constraint on projected transverse electric fields;
4. the 129-dimensional transverse normal-mode problem and positivity;
5. finite source-free accelerations;
6. a deterministic audit combining these checks.

The model remains continuous in time and discrete in space. Compact (U(1)) link variables, large-gauge sectors, charge quantisation, and a fully quantum Hamiltonian are not implemented here.

## 7. What is required before a dispersion test

A meaningful (omega(mathbf k)) comparison requires a family of spatial complexes with an actual translation structure or a controlled periodic approximant, compatible (D_0,D_1), physically justified primal/dual Hodge weights, and mesh-spacing-dependent scaling. The next stage must:
- define periodic cubical (N^d) complexes (or a rigorously specified Q6-derived periodic refinement);
- construct primal/dual electric and magnetic Hodge stars from the same metric;
- verify exact gauge symmetry and Gauss propagation at every refinement;
- calculate the lowest transverse bands and their small-(k) asymptotics;
- test isotropy and quantify lattice artefacts instead of assuming them away;
- compare multiple directions and refinement levels before fitting any effective (c).

Only if the low-(k) slope converges to a direction-independent limit can an effective wave speed be reported. Lorentz symmetry would still require an independent argument, and experimental constraints on preferred-frame effects would remain necessary.

**Epistemic classification:** the finite-time gauge construction and its algebraic invariance follow from the cochain identity. The selected Hodge weights and scalar constitutive response are model assumptions. The continuum dispersion, Lorentzian limit, photon quantisation, and physical-substrate interpretation remain open.
