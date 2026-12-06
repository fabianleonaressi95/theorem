# Six-dimensional C3-equivariant electric/dual extension

## 1. State space

To retain cyclic phase symmetry while allowing more than two spectral levels, enlarge the phase vector to two coupled three-component channels,

\[
\mathcal H=\mathbb R^3_{E}\oplus\mathbb R^3_{H}
\simeq\mathbb R^3_{\mathrm{phase}}\otimes\mathbb R^2_{\mathrm{channel}}.
\]

The two channels may be interpreted as electric/magnetic or primal/dual variables only after a physical Maxwell constitutive model specifies their units and coupling. At this stage they are an abstract two-channel representation.

The C3 action is

\[
\mathcal U=S\otimes I_2,
\]

where S cyclically permutes the three phases.

## 2. Isotypic decomposition

The phase projectors are

\[
P_0=\frac13J,\qquad P_b=I_3-P_0.
\]

They split the six-dimensional space into a two-dimensional common-mode isotypic component and a four-dimensional balanced isotypic component:

\[
\mathcal H=(P_0\mathbb R^3)\otimes\mathbb R^2
\oplus(P_b\mathbb R^3)\otimes\mathbb R^2.
\]

Every C3-equivariant self-adjoint operator of the special channel-diagonal form

\[
\mathcal L=P_0\otimes A_0+P_b\otimes A_b,
\]

with real symmetric 2×2 channel matrices A0 and Ab, is self-adjoint and commutes with U.

## 3. Explicit spectral-level realization

For example, choose

\[
A_0=\begin{pmatrix}0&0\\0&4\end{pmatrix},
\qquad
A_b=\begin{pmatrix}4&0\\0&6\end{pmatrix}.
\]

Then

\[
\mathcal L_6=P_0\otimes A_0+P_b\otimes A_b
\]

has spectrum

\[
\boxed{\operatorname{spec}(\mathcal L_6)=\{0^{(1)},4^{(3)},6^{(2)}\}.}
\]

The superscripts denote multiplicities. The three numerical levels {0,4,6} are now compatible with C3 symmetry because the balanced levels occur in two-dimensional real irreducible copies. The common sector contributes one zero and one 4.

This is an existence construction, not a Maxwell derivation: the matrices A0 and Ab were selected to demonstrate the representation-theoretic possibility. A physical derivation must calculate them from the Maxwell action, constitutive tensors, boundary conditions, and energy inner product. Their entries cannot be fitted to the desired spectrum and then described as predicted.

## 4. Why this is the correct next test

The 3×3 no-go theorem says a single reciprocal C3 phase channel cannot have three distinct eigenvalues. The six-dimensional construction shows the minimal natural enlargement in which the electric/dual multiplicity can carry more spectral structure without breaking phase symmetry.

The next physical calculation is to derive the 2×2 channel matrices from a specified two-channel Maxwell system. In a discrete setting this requires:
- a phase incidence/curl operator;
- electric and magnetic constitutive/Hodge matrices;
- a declared orientation and duality convention;
- boundary conditions and gauge constraints;
- a positive energy inner product (or a justified indefinite form if using Lorentzian variables).

Only after these are fixed can one test whether the resulting channel matrices have spectral levels 0,4,6 and whether their eigenprojectors match the reduced RGS projectors.

## 5. Relation to the soccer-ball and spin lift

The uniform soccer-ball curvature defect is 12 degrees per vertex, with total 4π. The C3 spin lift obeys q^3=-1, q^6=1. Both are compatible with the phase permutation symmetry and therefore preserve the balanced doublet; neither supplies A0 or Ab.

The soccer-ball geometry may enter the physical construction through discrete metric/Hodge weights or a connection/holonomy on edges and faces. Such a coupling must be computed from the actual polyhedral geometry; a scalar factor of √3 or 12 degrees cannot be substituted for a constitutive derivation.

## Status

- Exact: C3 representation decomposition, self-adjoint six-dimensional operator construction, spectrum and multiplicities.
- Not claimed: derivation from Maxwell equations, physical identification of the second channel, or prediction of the RGS coefficients.
